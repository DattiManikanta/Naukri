import os
import sys
import json
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")
LOG_FILE = os.path.join(BASE_DIR, "updater.log")
PROFILE_DIR = os.path.join(BASE_DIR, "chrome_profile")

# High-value rotational skills that fit neatly within character limits
ROTATION_SKILLS = ["Docker", "Redis", "Hibernate", "CI/CD", "JUnit"]

# Salary tiers to rotate across cycles (centered around 8-9 LPA for high call conversion)
SALARY_TIERS = [
    ("800000", "₹8,00,000 (8.0 LPA)"),
    ("850000", "₹8,50,000 (8.5 LPA)"),
    ("900000", "₹9,00,000 (9.0 LPA)")
]

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"[{timestamp}] {message}"
    print(formatted)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(formatted + "\n")
    except Exception:
        pass

def load_config():
    defaults = {
        "interval_minutes": 180,
        "active_hours_only": False,
        "active_hours_start": 9,
        "active_hours_end": 21,
        "headless": False,
        "max_jobs_per_run": 5,
        "auto_apply_on_schedule": True
    }
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return {**defaults, **json.load(f)}
        except Exception as e:
            log(f"Warning: Could not read config.json ({e}). Using defaults.")
    return defaults

def is_within_active_hours(config):
    if not config.get("active_hours_only", False):
        return True
    current_hour = datetime.now().hour
    start_hour = config.get("active_hours_start", 9)
    end_hour = config.get("active_hours_end", 21)
    return start_hour <= current_hour < end_hour

def update_resume_headline(driver, wait):
    """Step 1: Bump Resume Headline by toggling trailing dot to mark profile fresh."""
    log("--- Step 1: Updating Resume Headline ---")
    edit_selectors = [
        "//span[@aria-label='Edit Resume headline']",
        "//span[contains(@class,'styles_edit-icon') and @aria-label='Edit Resume headline']",
        "//div[contains(@class,'widgetHead')]//span[normalize-space()='Resume headline']/following-sibling::span",
        "//span[normalize-space()='Resume headline']/ancestor::div[contains(@class,'widgetHead')]//span[contains(@class,'edit')]"
    ]
    edit_button = None
    for xpath in edit_selectors:
        try:
            elems = driver.find_elements(By.XPATH, xpath)
            for elem in elems:
                if elem.is_displayed():
                    edit_button = elem
                    break
            if edit_button:
                break
        except Exception:
            continue

    if not edit_button:
        log("Locating headline edit icon via fallback...")
        all_spans = driver.find_elements(By.XPATH, "//span[contains(@class,'edit') or contains(@aria-label,'Edit')]")
        for span in all_spans:
            aria = span.get_attribute("aria-label") or ""
            if "headline" in aria.lower():
                edit_button = span
                break

    if not edit_button:
        log("WARNING: Could not locate 'Resume headline' edit button. Skipping headline step.")
        return False

    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", edit_button)
    time.sleep(1)
    driver.execute_script("arguments[0].click();", edit_button)
    log("Opened headline modal.")

    try:
        textarea = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "#FIELD_GPT_TEXTAREA_EDIT, textarea.textAreaField__control, #resumeHeadlineTxt")
        ))
    except Exception:
        textarea = None

    if not textarea:
        log("WARNING: Headline textarea modal did not open. Skipping headline step.")
        return False

    current_headline = (textarea.get_attribute("value") or "").strip()
    if not current_headline:
        new_headline = "Java Full Stack Developer | 4 Years Experience | Spring Boot, Microservices, Angular, React, Kafka"
    elif current_headline.endswith("."):
        new_headline = current_headline[:-1].rstrip()
    else:
        new_headline = current_headline + "."

    log(f"Toggling headline timestamp: ending '{current_headline[-6:]}' -> '{new_headline[-6:]}'")
    driver.execute_script(
        """
        arguments[0].value = arguments[1];
        arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
        arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
        """,
        textarea,
        new_headline
    )
    time.sleep(1)

    save_selectors = [
        "//button[@aria-label='Save']",
        "//button[contains(@class,'btn-dark-ot') and contains(.,'Save')]",
        "//button[contains(@class,'ButtonWithLoader') and contains(.,'Save')]"
    ]
    save_button = None
    for xpath in save_selectors:
        try:
            elems = driver.find_elements(By.XPATH, xpath)
            for elem in elems:
                if elem.is_displayed():
                    save_button = elem
                    break
            if save_button:
                break
        except Exception:
            continue

    if save_button:
        driver.execute_script("arguments[0].click();", save_button)
        log("Headline saved successfully.")
        time.sleep(3)
        return True
    else:
        log("WARNING: Could not find headline Save button.")
        return False

def rotate_key_skills(driver, wait):
    """Step 2: Add and remove rotational skills to refresh profile search ranking."""
    log("--- Step 2: Rotating Key Skills (Add & Remove) ---")
    try:
        try:
            quick_link = driver.find_element(By.XPATH, "//span[normalize-space()='Key skills']")
            driver.execute_script("arguments[0].click();", quick_link)
            time.sleep(1.5)
        except Exception:
            driver.execute_script("window.scrollBy(0, 450);")
            time.sleep(1.5)

        edit_skills = wait.until(EC.presence_of_element_located((By.XPATH, "//span[@aria-label='Edit Key skills']")))
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'instant', block: 'center'});", edit_skills)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", edit_skills)
        time.sleep(3)

        removables = driver.find_elements(By.XPATH, "//i[contains(@aria-label, 'Remove')]")
        existing_skills = [r.get_attribute("aria-label").replace("Remove ", "").strip() for r in removables]
        log(f"Profile currently has {len(existing_skills)} key skills.")

        # Identify which rotation skill is currently present
        present_rotations = [s for s in ROTATION_SKILLS if any(s.lower() == e.lower() for e in existing_skills)]
        log(f"Existing rotational skills found: {present_rotations}")

        to_remove = None
        to_add = None

        if present_rotations:
            to_remove = present_rotations[0]
            idx = ROTATION_SKILLS.index(to_remove)
            candidates = ROTATION_SKILLS[idx + 1:] + ROTATION_SKILLS[:idx + 1]
            to_add = next((c for c in candidates if not any(c.lower() == e.lower() for e in existing_skills)), None)
        else:
            to_add = ROTATION_SKILLS[0]

        # Remove previous rotation skill to free up characters (case-insensitive match)
        if to_remove:
            log(f"Removing rotational skill: '{to_remove}'...")
            remove_btn = next(
                (r for r in removables if r.get_attribute("aria-label").replace("Remove ", "").strip().lower() == to_remove.lower()),
                None
            )
            if remove_btn:
                driver.execute_script("arguments[0].click();", remove_btn)
                time.sleep(2)

        # Add new rotation skill
        if to_add:
            log(f"Adding new rotational skill: '{to_add}'...")
            inp = wait.until(EC.visibility_of_element_located((By.ID, "FIELD_PROFILE_KEY_SKILLS")))
            inp.click()
            inp.send_keys(to_add)
            time.sleep(2)

            sug_items = driver.find_elements(By.XPATH, "//li[contains(@class,'sugTouple')]//div[contains(@class,'Sbtn')]")
            clicked = False
            for item in sug_items:
                if to_add.lower() in item.text.lower():
                    driver.execute_script("arguments[0].click();", item)
                    clicked = True
                    break
            if not clicked and sug_items:
                driver.execute_script("arguments[0].click();", sug_items[0])
                clicked = True

            time.sleep(2)
            log(f"[+] Rotational skill selected: '{to_add}'")

        # Save Key Skills
        save_btn = driver.find_element(
            By.XPATH,
            "//div[contains(@class,'drawer')]//button[@aria-label='Save'] | //form//button[@aria-label='Save'] | //button[@aria-label='Save']"
        )
        driver.execute_script("arguments[0].click();", save_btn)
        time.sleep(4)
        log(f"Key skills saved successfully! (Rotated: removed '{to_remove}' -> added '{to_add}')")
        return True

    except Exception as e:
        log(f"WARNING: Error rotating key skills: {e}")
        return False

def rotate_expected_salary(driver, wait):
    """Step 3: Increment / refresh Expected Salary in Career Profile (12L -> 12.5L -> 13L)."""
    log("--- Step 3: Refreshing Expected Salary / LPA ---")
    try:
        # Click Quick link or scroll to Career Profile
        try:
            quick_link = driver.find_element(By.XPATH, "//span[normalize-space()='Career profile']")
            driver.execute_script("arguments[0].click();", quick_link)
            time.sleep(1.5)
        except Exception:
            pass

        edit_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//span[@aria-label='Edit Career profile']")))
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'instant', block: 'center'});", edit_btn)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", edit_btn)
        time.sleep(3)

        salary_input = wait.until(EC.visibility_of_element_located((By.ID, "totalAbsCtc_id")))
        current_val = salary_input.get_attribute("value") or ""
        digits = "".join(c for c in current_val if c.isdigit())
        log(f"Current salary digits on profile: '{digits}'")

        # Cycle through 8.0L -> 8.5L -> 9.0L -> 8.0L
        if digits == "800000":
            next_num, next_label = "850000", "₹8,50,000 (8.5 LPA)"
        elif digits == "850000":
            next_num, next_label = "900000", "₹9,00,000 (9.0 LPA)"
        else:
            next_num, next_label = "800000", "₹8,00,000 (8.0 LPA)"

        log(f"Updating expected salary to: {next_label}...")
        salary_input.click()
        time.sleep(0.3)
        salary_input.send_keys(Keys.CONTROL, "a")
        salary_input.send_keys(Keys.BACKSPACE)
        time.sleep(0.5)

        for char in next_num:
            salary_input.send_keys(char)
            time.sleep(0.05)
        time.sleep(1)

        # Blur input by clicking outside
        try:
            driver.find_element(By.XPATH, "//div[contains(@class,'formPage_sections')]").click()
            time.sleep(1)
        except Exception:
            pass

        save_btn = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//div[contains(@class,'formPage_sections')]//button[@aria-label='Save'] | //button[@aria-label='Save']")
        ))
        driver.execute_script("arguments[0].click();", save_btn)
        time.sleep(4)
        log(f"Career profile salary saved successfully with {next_label}!")
        return True

    except Exception as e:
        log(f"WARNING: Error updating expected salary: {e}")
        return False

def update_naukri_profile_full():
    """Main orchestration: Headline + Skills Rotation + Salary Increment + Auto Apply."""
    config = load_config()

    if not is_within_active_hours(config):
        log("Current time is outside configured active hours. Skipping update.")
        return True

    if not os.path.exists(PROFILE_DIR):
        log("ERROR: chrome_profile directory not found. Please run 'login_setup.py' first!")
        return False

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
    try:
        log("=" * 65)
        log("STARTING SCHEDULED PROFILE UPDATE CYCLE")
        log("=" * 65)
        log("Launching Chrome browser session...")
        service = Service()
        if os.name == "nt":
            service.creation_flags = 0x08000000
        driver = webdriver.Chrome(service=service, options=options)
        wait = WebDriverWait(driver, 25)

        log("Navigating to Naukri Profile...")
        driver.get("https://www.naukri.com/mnjuser/profile")
        time.sleep(5)

        current_url = driver.current_url.lower()
        if "login" in current_url:
            log("ERROR: Session expired or not logged in. Redirected to login page.")
            log("Please run 'login_setup.py' to log in once and refresh the session.")
            return False

        # Step 1: Headline
        update_resume_headline(driver, wait)

        # Reload profile cleanly before Step 2
        driver.get("https://www.naukri.com/mnjuser/profile")
        time.sleep(4)

        # Step 2: Skills Rotation
        rotate_key_skills(driver, wait)

        # Reload profile cleanly before Step 3
        driver.get("https://www.naukri.com/mnjuser/profile")
        time.sleep(4)

        # Step 3: Salary Rotation
        rotate_expected_salary(driver, wait)

        # Close profile browser cleanly before launching auto-apply
        log("Closing profile edit session...")
        driver.quit()
        driver = None
        lock_file = os.path.join(PROFILE_DIR, "lockfile")
        for _ in range(15):
            if not os.path.exists(lock_file):
                break
            time.sleep(1)
        time.sleep(2)

        log("=" * 65)
        log("PROFILE REFRESH COMPLETE: Headline, Skills, and Salary all updated!")
        log("=" * 65)

        # Step 4: Scheduled Auto Apply
        if config.get("auto_apply_on_schedule", True):
            try:
                from auto_apply import run_auto_apply
                log("Starting scheduled auto-apply for suitable Java Full Stack roles...")
                run_auto_apply()
            except Exception as e:
                log(f"Auto-apply error during schedule: {e}")

        return True

    except Exception as e:
        log(f"ERROR during profile update cycle: {e}")
        return False
    finally:
        if driver:
            try:
                driver.quit()
                log("Browser session closed.")
            except Exception:
                pass

if __name__ == "__main__":
    success = update_naukri_profile_full()
    sys.exit(0 if success else 1)
