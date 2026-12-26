import os
import sys
import csv
import json
import time
import random
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")
LOG_FILE = os.path.join(BASE_DIR, "updater.log")
APPLIED_CSV = os.path.join(BASE_DIR, "applied_jobs.csv")
PROFILE_DIR = os.path.join(BASE_DIR, "chrome_profile")
RESUMES_DIR = os.path.join(BASE_DIR, "resumes")

ROLE_RESUMES = {
    "fullstack": os.path.join(RESUMES_DIR, "Manikanta_Datti_Java_FullStack_Resume.pdf"),
    "backend": os.path.join(RESUMES_DIR, "Manikanta_Datti_Java_Backend_Resume.pdf")
}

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
        "auto_apply_on_schedule": False,
        "role_based_resume_swap": True,
        "excluded_companies": ["fluentgrid", "fluent grid"]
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

def is_excluded_company(text, config):
    """Return True if text (company name, URL, or title) matches an excluded employer."""
    if not text:
        return False
    normalized = text.lower().replace(" ", "")
    raw = text.lower()
    for comp in config.get("excluded_companies", ["fluentgrid", "fluent grid"]):
        c = comp.strip().lower()
        if c and (c in raw or c.replace(" ", "") in normalized):
            return True
    return False

def is_relevant_job_title(title):
    """Only apply to Java / Spring / Full Stack / Backend / SDE roles; skip unrelated stacks."""
    t = (title or "").lower()
    unrelated = (
        "python", "php", ".net", "dotnet", "rpa", "trainer", "data engineering",
        "salesforce", "sap ", "android", "ios ", "ruby", "golang", "c++",
        "grafana", "mendix", "appian", "one identity", "devops", "support", "qa ", "tester"
    )
    if any(u in t for u in unrelated) and not any(k in t for k in ("java", "spring")):
        return False
    relevant = (
        "java", "spring", "full stack", "fullstack", "full-stack", "microservices",
        "backend", "back end", "back-end", "software engineer", "software developer",
        "application developer", "sde", "api developer", "angular", "react"
    )
    return any(r in t for r in relevant)

def collect_job_urls(driver, config, already_applied):
    target_urls = []
    seen = set(already_applied)

    # 1. First collect from Recommended Jobs (Naukri's algorithm matches user profile) 
    try:
        log("Checking Naukri Recommended Jobs for suitable roles...")
        try:
            driver.get("https://www.naukri.com/mnjuser/recommendedjobs")
        except Exception as nav_err:
            log(f"Recommended jobs load notice (continuing with rendered DOM): {nav_err}")
        time.sleep(6)

        links = driver.find_elements(By.TAG_NAME, "a")
        for a in links:
            try:
                href = a.get_attribute("href") or ""
                if "job-listings" in href:
                    clean_url = href.split("?")[0]
                    if clean_url not in seen:
                        title = a.text.strip() or "Recommended Job"
                        if is_excluded_company(href, config) or is_excluded_company(title, config):
                            log(f"Skipping excluded company URL in recommendations: {href}")
                            seen.add(clean_url)
                            continue
                        if not is_relevant_job_title(title):
                            seen.add(clean_url)
                            continue
                        target_urls.append((title, href))
                        seen.add(clean_url)
            except Exception:
                continue
        log(f"Found {len(target_urls)} fresh jobs from Recommended Jobs.")
    except Exception as e:
        log(f"Error collecting recommended jobs: {e}")

    # 2. Collect from search keywords across pages 1-2 (prioritizing recent jobs)
    keywords = config.get("job_search_keywords", ["Java Full Stack Developer"])
    exp = config.get("experience_years", 4)

    for kw in keywords:
        if len(target_urls) >= config.get("max_jobs_per_run", 5) * 6:
            break
        slug = kw.lower().replace(" ", "-")
        for page_no in (1, 2):
            if len(target_urls) >= config.get("max_jobs_per_run", 5) * 6:
                break
            try:
                page_suffix = f"-{page_no}" if page_no > 1 else ""
                search_url = f"https://www.naukri.com/{slug}-jobs{page_suffix}?k={kw.replace(' ', '%20')}&experience={exp}&jobAge=7"
                log(f"Searching: '{kw}' (page {page_no}, {exp} yrs exp)...")
                try:
                    driver.get(search_url)
                except Exception:
                    pass
                time.sleep(5)

                links = driver.find_elements(By.TAG_NAME, "a")
                count_kw = 0
                for a in links:
                    try:
                        href = a.get_attribute("href") or ""
                        if "job-listings" in href and a.text.strip():
                            clean_url = href.split("?")[0]
                            if clean_url not in seen:
                                title_txt = a.text.strip()
                                if is_excluded_company(href, config) or is_excluded_company(title_txt, config):
                                    log(f"Skipping excluded company URL in search: {href}")
                                    seen.add(clean_url)
                                    continue
                                target_urls.append((title_txt, href))
                                seen.add(clean_url)
                                count_kw += 1
                    except Exception:
                        continue
                log(f"Found {count_kw} new jobs for '{kw}' (page {page_no}).")
            except Exception as e:
                log(f"Error searching for '{kw}' page {page_no}: {e}")

    return target_urls

def choose_resume_for_role(job_title):
    """Select (and generate if needed) the exact role-tailored resume PDF for a job title."""
    try:
        from generate_resumes import generate_role_tailored_resume
        return generate_role_tailored_resume(job_title)
    except Exception:
        t = (job_title or "").lower()
        fullstack_hints = ("full stack", "fullstack", "full-stack", "angular", "react", "frontend", "front-end", "ui ")
        if any(h in t for h in fullstack_hints):
            return "fullstack", ROLE_RESUMES["fullstack"]
        return "backend", ROLE_RESUMES["backend"]

def detect_current_resume_type(driver):
    """Inspect Naukri profile to see which role resume is currently uploaded."""
    try:
        driver.get("https://www.naukri.com/mnjuser/profile")
        time.sleep(4)
        attach_divs = driver.find_elements(By.XPATH, "//div[contains(@class,'attachCV') or contains(@id,'attachCV')]")
        text = " ".join(d.text for d in attach_divs)
        if "Java_Angular_Resume" in text:
            log("Active Naukri resume detected: Angular Full Stack Resume")
            return "angular_fullstack"
        if "Java_React_Resume" in text:
            log("Active Naukri resume detected: React Full Stack Resume")
            return "react_fullstack"
        if "Java_FullStack_Resume" in text:
            log("Active Naukri resume detected: Full Stack Resume")
            return "fullstack"
        if "Software_Engineer_Resume" in text:
            log("Active Naukri resume detected: Software Engineer Resume")
            return "sde"
        if "Java_Backend_Resume" in text:
            log("Active Naukri resume detected: Backend Resume")
            return "backend"
        log("Active Naukri resume is not a role-matched PDF yet; will swap on first apply.")
    except Exception as e:
        log(f"Could not detect active resume type: {e}")
    return None

def upload_resume_on_naukri(driver, resume_path):
    """Upload the specified PDF file to Naukri profile via #attachCV."""
    if not os.path.exists(resume_path):
        log(f"WARNING: Resume file not found at {resume_path}")
        return False
    try:
        filename = os.path.basename(resume_path)
        log(f"Uploading role-matched resume: {filename}...")
        driver.get("https://www.naukri.com/mnjuser/profile")
        wait = WebDriverWait(driver, 20)
        file_input = wait.until(EC.presence_of_element_located((By.ID, "attachCV")))
        file_input.send_keys(os.path.abspath(resume_path))
        time.sleep(5)

        attach_divs = driver.find_elements(By.XPATH, "//div[contains(@class,'attachCV') or contains(@id,'attachCV')]")
        text = " ".join(d.text for d in attach_divs)
        if filename in text:
            log(f"[+] Successfully switched Naukri resume to: {filename}")
            return True
        log(f"Resume upload submitted ({filename}); continuing.")
        return True
    except Exception as e:
        log(f"ERROR uploading resume {resume_path}: {e}")
        return False

def find_apply_button(driver):
    """Locate the visible Apply or Company Site button on a Naukri job page."""
    apply_selectors = [
        "//button[@id='apply-button']",
        "//button[@id='company-site-button']",
        "//button[contains(@class,'apply-button')]",
        "//button[contains(@class,'applyBtn')]",
        "//button[normalize-space()='Apply']"
    ]
    for sel in apply_selectors:
        try:
            for el in driver.find_elements(By.XPATH, sel):
                if el.is_displayed():
                    return el
        except Exception:
            continue
    return None

def pick_answer_for_question(question_text, answers):
    """Map a Naukri screening question to the candidate's real answer."""
    q = (question_text or "").lower()
    if "expected" in q and any(w in q for w in ("ctc", "salary", "package", "compensation")):
        if "inr" in q or "rupee" in q or "annum" in q and "lpa" not in q and "lac" not in q and "lakh" not in q:
            return str(int(float(answers.get("expected_ctc_lpa", "12")) * 100000))
        return answers.get("expected_ctc_lpa", "12")
    if "current" in q and any(w in q for w in ("ctc", "salary", "package", "compensation")):
        if "inr" in q or "rupee" in q or "annum" in q and "lpa" not in q and "lac" not in q and "lakh" not in q:
            return str(int(float(answers.get("current_ctc_lpa", "7")) * 100000))
        return answers.get("current_ctc_lpa", "7")
    if "notice" in q or "how soon" in q or "joining" in q:
        return answers.get("notice_period_days", "30")
    if any(w in q for w in ("experience", "years", "yrs", "how many")):
        return answers.get("relevant_experience_years", "4")
    if any(w in q for w in ("location", "city", "residing", "based")):
        return answers.get("current_location", "Visakhapatnam")
    if "email" in q:
        return answers.get("email", "dattimanikanta22@gmail.com")
    if any(w in q for w in ("phone", "mobile", "contact number")):
        return answers.get("phone", "8555924573")
    if "name" in q:
        return answers.get("full_name", "Datti Manikanta")
    return "Yes"

def pick_radio_option(radios, question_text, answers):
    """Select the best matching radio option for a screening question."""
    q = (question_text or "").lower()
    options = []
    for r in radios:
        if not r.is_displayed() and not r.get_attribute("id"):
            continue
        label = (r.get_attribute("id") or r.get_attribute("value") or "").strip()
        if not label:
            try:
                label = r.find_element(By.XPATH, "./following-sibling::label | ./..").text.strip()
            except Exception:
                pass
        options.append((r, label))

    if not options:
        return None

    # Negative screening questions (e.g. backlog / bond / restriction) -> prefer No
    if any(neg in q for neg in ("backlog", "gap", "criminal", "terminated")):
        for r, lbl in options:
            if "no" == lbl.lower():
                return r, lbl

    # Notice period options
    if "notice" in q or "join" in q:
        for pref in ("30", "1 month", "15", "immediate", "serving"):
            for r, lbl in options:
                if pref in lbl.lower():
                    return r, lbl

    # Experience options
    if "experience" in q or "years" in q:
        for pref in ("4", "3", "3-5", "2-5", "4+"):
            for r, lbl in options:
                if pref in lbl.lower():
                    return r, lbl

    # Yes/No or general positive confirmation -> prefer Yes
    for r, lbl in options:
        if "yes" in lbl.lower():
            return r, lbl

    return options[0]

def handle_screening_chatbot(driver, config):
    """Answer multi-step Naukri screening chatbot questions and submit."""
    answers = config.get("candidate_answers", {})

    # Check if there's an immediate skip/confirm button first
    for sel in [
        "//button[contains(text(),'Apply without chat') or contains(text(),'Skip and apply')]",
        "//button[contains(text(),'Confirm')]"
    ]:
        try:
            for btn in driver.find_elements(By.XPATH, sel):
                if btn.is_displayed():
                    driver.execute_script("arguments[0].click();", btn)
                    time.sleep(2)
                    return True
        except Exception:
            pass

    prev_question = None
    for step in range(1, 11):
        drawers = driver.find_elements(
            By.XPATH,
            "//div[contains(@class,'chatbot_Drawer')] | //div[contains(@class,'drawer') and (.//input[contains(@class,'ssrc__radio')] or .//div[contains(@id,'InputBox')])]"
        )
        active_drawer = next((d for d in drawers if d.is_displayed()), None)
        if not active_drawer:
            break

        drawer_text = active_drawer.text.strip()
        low_text = drawer_text.lower()
        if "successfully applied" in low_text or "thank you for applying" in low_text:
            log("Chatbot confirmed application submitted.")
            return True

        # Extract latest bot question (prefer botMsg/question elements, fallback to last non-button line)
        bot_msgs = active_drawer.find_elements(
            By.XPATH,
            ".//div[contains(@class,'botMsg') or contains(@class,'botItem') or contains(@class,'question')]//span | .//div[contains(@class,'botMsg') or contains(@class,'botItem')]"
        )
        bot_texts = [m.text.strip() for m in bot_msgs if m.text.strip()]
        if bot_texts:
            question_text = bot_texts[-1]
        else:
            lines = [ln.strip() for ln in drawer_text.split("\n") if ln.strip() and ln.strip().lower() not in ("save", "submit", "send", "yes", "no") and len(ln.strip()) > 3]
            question_text = lines[-1] if lines else drawer_text

        if question_text == prev_question and step > 2:
            log("Chatbot question unchanged after submit; exiting chatbot loop.")
            break
        prev_question = question_text
        log(f"Chatbot Q{step}: '{question_text[:100]}'")

        # 1. Try radio options (ssrc__radio)
        radios = active_drawer.find_elements(By.XPATH, ".//input[@type='radio']")
        if radios:
            chosen = pick_radio_option(radios, question_text, answers)
            if chosen:
                radio_el, lbl = chosen
                driver.execute_script("arguments[0].click();", radio_el)
                log(f"  -> Selected radio: '{lbl}'")
                time.sleep(0.8)
        else:
            # 2. Try contenteditable div.textArea or text input with REAL keystrokes
            ans = pick_answer_for_question(question_text, answers)
            text_boxes = active_drawer.find_elements(
                By.XPATH,
                ".//div[contains(@id,'InputBox') and @contenteditable='true'] | .//div[contains(@class,'textArea') and @contenteditable='true'] | .//div[contains(@id,'InputBox')] | .//input[@type='text' or @type='number'] | .//textarea"
            )
            filled = False
            for tb in text_boxes:
                if tb.is_displayed():
                    if tb.tag_name.lower() == "div":
                        ActionChains(driver).move_to_element(tb).click().pause(0.2).send_keys(ans).perform()
                    else:
                        tb.click()
                        time.sleep(0.2)
                        tb.clear()
                        tb.send_keys(ans)
                    log(f"  -> Typed answer: '{ans}'")
                    filled = True
                    time.sleep(0.8)
                    break
            if not filled:
                # 3. Try checkbox
                cbs = active_drawer.find_elements(By.XPATH, ".//input[@type='checkbox']")
                if cbs:
                    driver.execute_script("arguments[0].click();", cbs[0])
                    time.sleep(0.5)

        # Click Save / Submit / Send inside drawer
        clicked_save = False
        for save_sel in [
            ".//div[contains(@class,'sendMsg') and not(contains(@class,'container'))]",
            ".//div[contains(@class,'sendMsgbtn_container')]//div[contains(@class,'sendMsg')]",
            ".//button[contains(.,'Save') or contains(.,'Submit') or contains(.,'Send') or contains(.,'Next')]",
            "//button[normalize-space()='Save' or normalize-space()='Submit']"
        ]:
            try:
                for btn in active_drawer.find_elements(By.XPATH, save_sel):
                    if btn.is_displayed():
                        try:
                            btn.click()
                        except Exception:
                            driver.execute_script("arguments[0].click();", btn)
                        clicked_save = True
                        break
                if clicked_save:
                    break
            except Exception:
                continue

        if not clicked_save:
            break
        time.sleep(2.5)

    return True

def apply_to_job(driver, job_url, fallback_title, state=None, enable_swap=True, config=None):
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

        if is_excluded_company(company_name, config or {}) or is_excluded_company(job_url, config or {}) or is_excluded_company(job_title, config or {}):
            log(f"Skipping excluded company '{company_name}' for '{job_title}'.")
            record_applied_job(job_title, company_name, job_url, "Excluded Company (Skipped)")
            return "EXCLUDED"

        # Look for Apply button
        apply_btn = find_apply_button(driver)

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

        # Swap resume if role requires a different PDF
        used_resume = "Default"
        if enable_swap and state is not None:
            needed_type, needed_path = choose_resume_for_role(job_title)
            used_resume = needed_type
            if state.get("resume_type") != needed_type and os.path.exists(needed_path):
                if upload_resume_on_naukri(driver, needed_path):
                    state["resume_type"] = needed_type
                # Return to job page and re-locate Apply button
                driver.get(job_url)
                time.sleep(4)
                apply_btn = find_apply_button(driver)
                if not apply_btn:
                    log(f"Apply button disappeared after resume swap for '{job_title}'. Skipping.")
                    return "NO_BUTTON"

        # Click the Apply button
        log(f"Clicking Apply for: '{job_title}' at {company_name} (Resume: {used_resume})...")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", apply_btn)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", apply_btn)
        time.sleep(3)

        # Handle multi-step screening chatbot / questionnaire if present
        handle_screening_chatbot(driver, config or {})

        # Verify application status / check if daily quota expired
        time.sleep(2)
        cur_url = driver.current_url.lower()
        body_low = driver.page_source.lower()
        if "403009" in cur_url or "daily quota" in body_low or "quota has been expired" in body_low:
            log("Naukri daily application quota reached (403009). Stopping further applies for today.")
            return "QUOTA_EXPIRED"

        record_applied_job(job_title, company_name, job_url, f"Applied Successfully ({used_resume})")
        log(f"[SUCCESS] Applied successfully to: '{job_title}' at {company_name} (Resume: {used_resume})!")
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
    if config.get("silent_window", True):
        options.add_argument("--window-position=-32000,-32000")
        options.add_argument("--window-size=1280,900")
    else:
        options.add_argument("--start-maximized")

    if config.get("headless", False):
        options.add_argument("--headless=new")

    driver = None
    applied_count = 0

    try:
        log("Launching Chrome session for Job Application...")
        service = Service()
        if os.name == "nt":
            service.creation_flags = 0x08000000
        driver = webdriver.Chrome(service=service, options=options)
        driver.set_page_load_timeout(30)

        enable_swap = config.get("role_based_resume_swap", True)
        state = {"resume_type": detect_current_resume_type(driver) if enable_swap else None}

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

            result = apply_to_job(driver, url, title, state=state, enable_swap=enable_swap, config=config)
            already_applied.add(clean_url)

            if result == "QUOTA_EXPIRED":
                log("Stopping auto-apply loop because Naukri daily quota is full for today.")
                break
            elif result == "SUCCESS":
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
