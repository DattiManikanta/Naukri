import os
import sys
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
LOG_FILE = os.path.join(BASE_DIR, "updater.log")
PROFILE_DIR = os.path.join(BASE_DIR, "chrome_profile")

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"[{timestamp}] [SALARY] {message}"
    print(formatted)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(formatted + "\n")
    except Exception:
        pass

def update_expected_salary(target_lpa_str="8,50,000", target_numeric="850000"):
    if not os.path.exists(PROFILE_DIR):
        log("ERROR: chrome_profile directory not found. Please log in first!")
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
    options.add_argument("--window-position=-32000,-32000")
    options.add_argument("--window-size=1280,900")

    driver = None
    try:
        log("Launching browser session to update Expected Salary / LPA...")
        service = Service()
        if os.name == "nt":
            service.creation_flags = 0x08000000
        driver = webdriver.Chrome(service=service, options=options)
        wait = WebDriverWait(driver, 20)

        log("Navigating to Naukri Profile...")
        driver.get("https://www.naukri.com/mnjuser/profile")
        time.sleep(5)

        # Click Career profile in Quick links to scroll there
        try:
            quick_link = driver.find_element(By.XPATH, "//span[normalize-space()='Career profile']")
            driver.execute_script("arguments[0].click();", quick_link)
            time.sleep(2)
        except Exception:
            pass

        # Locate and click 'Edit Career profile'
        log("Locating Career profile section...")
        edit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Edit Career profile']")))
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", edit_btn)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", edit_btn)
        log("Opened Career profile modal.")
        time.sleep(3)

        # Locate salary input
        salary_input = wait.until(EC.visibility_of_element_located((By.ID, "totalAbsCtc_id")))
        current_val = salary_input.get_attribute("value") or ""
        log(f"Current Expected Salary value: '{current_val}'")

        # Clear and update salary input
        salary_input.click()
        time.sleep(0.5)
        salary_input.send_keys(Keys.CONTROL, "a")
        salary_input.send_keys(Keys.BACKSPACE)
        time.sleep(0.5)

        for char in target_numeric:
            salary_input.send_keys(char)
            time.sleep(0.1)

        time.sleep(1)

        # Click outside to trigger formatting / blur
        try:
            driver.find_element(By.XPATH, "//div[contains(@class,'formPage_sections')]").click()
            time.sleep(1)
        except Exception:
            pass

        # Locate Save button in the Career Profile modal
        save_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//div[contains(@class,'formPage_sections')]//button[@aria-label='Save'] | //button[@aria-label='Save']")
        ))

        log("Clicking 'Save' button...")
        try:
            save_btn.click()
        except Exception:
            driver.execute_script("arguments[0].click();", save_btn)

        time.sleep(5)

        log("=" * 60)
        log(f"SUCCESS: Expected salary successfully updated to {target_lpa_str} (8.5 Lakhs) on Naukri!")
        log("=" * 60)
        return True

    except Exception as e:
        log(f"Error updating expected salary: {e}")
        return False
    finally:
        if driver:
            try:
                driver.quit()
                log("Browser session closed.")
            except Exception:
                pass

if __name__ == "__main__":
    success = update_expected_salary()
    sys.exit(0 if success else 1)
