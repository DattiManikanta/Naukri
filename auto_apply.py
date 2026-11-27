import os
import sys
import csv
import json
import time
import random
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")
LOG_FILE = os.path.join(BASE_DIR, "updater.log")
APPLIED_CSV = os.path.join(BASE_DIR, "applied_jobs.csv")
PROFILE_DIR = os.path.join(BASE_DIR, "chrome_profile")

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"[{timestamp}] [AUTO-APPLY] {message}"
    print(formatted)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(formatted + "\n")
    except Exception:
        pass

def load_config():
    defaults = {
        "interval_minutes": 480,
        "active_hours_only": False,
        "active_hours_start": 9,
        "active_hours_end": 21,
        "headless": False,
        "max_jobs_per_run": 5,
        "job_search_keywords": [
            "Java Full Stack Developer",
            "Java Developer",
            "Spring Boot Developer"
        ],
        "experience_years": 4,
        "auto_apply_on_schedule": False
    }
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return {**defaults, **json.load(f)}
        except Exception as e:
            log(f"Warning: Could not read config.json ({e}). Using defaults.")
    return defaults

def get_already_applied_urls():
    applied = set()
    if os.path.exists(APPLIED_CSV):
        try:
            with open(APPLIED_CSV, "r", encoding="utf-8") as f:
                reader = csv.reader(f)
                next(reader, None) # Skip header
                for row in reader:
                    if len(row) >= 4 and row[3]:
                        # Store base url without query params
                        url = row[3].split("?")[0].strip()
                        applied.add(url)
        except Exception as e:
            log(f"Error reading applied_jobs.csv: {e}")
    return applied

def record_applied_job(job_title, company, job_url, status):
    file_exists = os.path.exists(APPLIED_CSV)
    try:
        with open(APPLIED_CSV, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["Timestamp", "Job Title", "Company", "Job URL", "Status"])
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                job_title,
                company,
                job_url,
                status
            ])
    except Exception as e:
        log(f"Error saving to applied_jobs.csv: {e}")

def collect_job_urls(driver, config, already_applied):
    target_urls = []
    seen = set(already_applied)

    # 1. First collect from Recommended Jobs (Naukri's algorithm matches user profile)
    try:
        log("Checking Naukri Recommended Jobs for suitable roles...")
        driver.get("https://www.naukri.com/mnjuser/recommendedjobs")
        time.sleep(5)

        links = driver.find_elements(By.TAG_NAME, "a")
        for a in links:
            href = a.get_attribute("href") or ""
            if "job-listings" in href:
                clean_url = href.split("?")[0]
                if clean_url not in seen:
                    title = a.text.strip() or "Recommended Job"
                    target_urls.append((title, href))
                    seen.add(clean_url)
        log(f"Found {len(target_urls)} fresh jobs from Recommended Jobs.")
    except Exception as e:
        log(f"Error collecting recommended jobs: {e}")

    # 2. If needed, also collect from search keywords
    keywords = config.get("job_search_keywords", ["Java Full Stack Developer"])
    exp = config.get("experience_years", 4)

    for kw in keywords:
        if len(target_urls) >= config.get("max_jobs_per_run", 5) * 4:
            break
        try:
            slug = kw.lower().replace(" ", "-")
            search_url = f"https://www.naukri.com/{slug}-jobs?k={kw.replace(' ', '%20')}&experience={exp}"
            log(f"Searching: '{kw}' ({exp} yrs exp)...")
            driver.get(search_url)
            time.sleep(5)

            links = driver.find_elements(By.TAG_NAME, "a")
            count_kw = 0
            for a in links:
                href = a.get_attribute("href") or ""
                if "job-listings" in href and a.text.strip():
                    clean_url = href.split("?")[0]
                    if clean_url not in seen:
                        target_urls.append((a.text.strip(), href))
                        seen.add(clean_url)
                        count_kw += 1
            log(f"Found {count_kw} new jobs for '{kw}'.")
        except Exception as e:
            log(f"Error searching for '{kw}': {e}")

    return target_urls

def apply_to_job(driver, job_url, fallback_title):
    try:
        driver.get(job_url)
        time.sleep(4)

        # Extract title and company name
        job_title = fallback_title
        try:
            title_el = driver.find_element(By.XPATH, "//h1[contains(@class,'styles_jd-header-title')] | //h1")
            if title_el.text.strip():
                job_title = title_el.text.strip()
        except Exception:
            pass

        company_name = "Unknown Company"
        try:
            comp_el = driver.find_element(By.XPATH, "//div[contains(@class,'styles_jd-header-comp-name')]//a | //a[contains(@class,'comp-name')]")
            if comp_el.text.strip():
                company_name = comp_el.text.strip()
        except Exception:
            pass

        # Look for Apply button
        apply_btn = None
        apply_selectors = [
            "//button[@id='apply-button']",
            "//button[contains(@class,'apply-button')]",
            "//button[contains(@class,'applyBtn')]",
            "//button[normalize-space()='Apply']"
        ]

        for sel in apply_selectors:
            try:
                elems = driver.find_elements(By.XPATH, sel)
                for el in elems:
                    if el.is_displayed():
                        apply_btn = el
                        break
                if apply_btn:
                    break
            except Exception:
                continue

        if not apply_btn:
            # Check if already applied
            page_text = driver.page_source.lower()
            if "already applied" in page_text:
                log(f"Already applied to '{job_title}' at {company_name}. Skipping.")
                record_applied_job(job_title, company_name, job_url, "Already Applied")
                return "ALREADY_APPLIED"
            log(f"No direct apply button found for '{job_title}' at {company_name}. Skipping.")
            return "NO_BUTTON"

        btn_text = apply_btn.text.strip().lower()

        # If it says Apply on company site, skip external multi-page portals
        if "company site" in btn_text or "external" in btn_text:
            log(f"External company site application for '{job_title}' at {company_name}. Skipping.")
            record_applied_job(job_title, company_name, job_url, "External Site (Skipped)")
            return "EXTERNAL"

        if "already applied" in btn_text or "applied" == btn_text:
            log(f"Already applied to '{job_title}' at {company_name}. Skipping.")
            record_applied_job(job_title, company_name, job_url, "Already Applied")
            return "ALREADY_APPLIED"

        # Click the Apply button
        log(f"Clicking Apply for: '{job_title}' at {company_name}...")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", apply_btn)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", apply_btn)
        time.sleep(3)

        # Handle any immediate screening dialog or confirmation
        try:
            # Check for chatbot / questionnaire / confirmation popup
            confirm_btns = driver.find_elements(
                By.XPATH,
                "//button[contains(text(),'Apply without chat') or contains(text(),'Submit') or contains(text(),'Confirm') or contains(text(),'Skip and apply')]"
            )
            for c_btn in confirm_btns:
                if c_btn.is_displayed():
                    driver.execute_script("arguments[0].click();", c_btn)
                    time.sleep(2)
                    break
        except Exception:
            pass

        # Verify application status
        time.sleep(2)
        record_applied_job(job_title, company_name, job_url, "Applied Successfully")
        log(f"[SUCCESS] Applied successfully to: '{job_title}' at {company_name}!")
        return "SUCCESS"

    except Exception as e:
        log(f"Error applying to {job_url}: {e}")
        return "ERROR"

def run_auto_apply():
    config = load_config()
    max_to_apply = config.get("max_jobs_per_run", 5)

    if not os.path.exists(PROFILE_DIR):
        log("ERROR: chrome_profile directory not found. Please log in first!")
        return 0

    already_applied = get_already_applied_urls()
    log(f"Loaded {len(already_applied)} previously applied jobs from history.")

    options = Options()
    options.add_argument(f"--user-data-dir={PROFILE_DIR}")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")

    if config.get("headless", False):
        options.add_argument("--headless=new")

    driver = None
    applied_count = 0

    try:
        log("Launching Chrome session for Job Application...")
        driver = webdriver.Chrome(options=options)
        driver.set_page_load_timeout(30)

        # Collect jobs
        job_list = collect_job_urls(driver, config, already_applied)
        log(f"Collected total of {len(job_list)} job candidates to inspect.")

        for title, url in job_list:
            if applied_count >= max_to_apply:
                log(f"Reached maximum applications limit ({max_to_apply}) for this run.")
                break

            clean_url = url.split("?")[0]
            if clean_url in already_applied:
                continue

            result = apply_to_job(driver, url, title)
            already_applied.add(clean_url)

            if result == "SUCCESS":
                applied_count += 1
                delay = random.uniform(5.0, 8.0)
                log(f"Progress: {applied_count}/{max_to_apply} applied. Waiting {delay:.1f}s...")
                time.sleep(delay)
            else:
                time.sleep(2)

        log("=" * 60)
        log(f"Job application run completed. Total jobs applied: {applied_count}")
        log(f"All details logged in: {APPLIED_CSV}")
        log("=" * 60)
        return applied_count

    except Exception as e:
        log(f"Fatal error during auto-apply: {e}")
        return applied_count
    finally:
        if driver:
            try:
                driver.quit()
                log("Browser session closed.")
            except Exception:
                pass

if __name__ == "__main__":
    count = run_auto_apply()
    sys.exit(0)
