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
    formatted = f"[{timestamp}] [SKILLS] {message}"
    print(formatted)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(formatted + "\n")
    except Exception:
        pass

# List of high-demand skills to add for 4 YOE Java Full Stack Developer
NEW_SKILLS_TO_ADD = [
    "React.js",
    "Kafka",
    "Redis",
    "Docker",
    "PostgreSQL",
    "Hibernate",
    "Spring Security",
    "Git",
    "AWS",
    "JUnit"
]

def update_key_skills():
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
        log("Launching browser session to update Key Skills...")
        service = Service()
        if os.name == "nt":
            service.creation_flags = 0x08000000
        driver = webdriver.Chrome(service=service, options=options)
        wait = WebDriverWait(driver, 20)

        log("Navigating to profile...")
        driver.get("https://www.naukri.com/mnjuser/profile")
        time.sleep(5)

        # Locate Key skills edit icon
        edit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Edit Key skills']")))
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", edit_btn)
        time.sleep(1)
        driver.execute_script("arguments[0].click();", edit_btn)
        log("Opened Key skills modal.")
        time.sleep(3)

        # Get existing skills
        chip_elements = driver.find_elements(By.XPATH, "//div[contains(@class,'chip') or contains(@class,'styles_chip')] | //span[contains(@class,'chip')] | //div[contains(@class,'tag')]")
        existing_skills = set()
        for chip in chip_elements:
            t = chip.text.strip().lower()
            if t:
                existing_skills.add(t)

        log(f"Found {len(existing_skills)} existing skills on profile.")

        # Input field for adding skills
        inp = wait.until(EC.visibility_of_element_located((By.ID, "FIELD_PROFILE_KEY_SKILLS")))

        added_skills = []
        for skill in NEW_SKILLS_TO_ADD:
            # Check if skill or similar is already present
            if any(skill.lower() in s or s in skill.lower() for s in existing_skills):
                log(f"Skill '{skill}' already present on profile. Skipping.")
                continue

            try:
                log(f"Adding skill: '{skill}'...")
                inp.clear()
                driver.execute_script("arguments[0].value = '';", inp)
                time.sleep(0.5)

                inp.send_keys(skill)
                time.sleep(2)

                # Wait for suggestions dropdown
                sug_items = driver.find_elements(By.XPATH, "//li[contains(@class,'sugTouple')]//div[contains(@class,'Sbtn')] | //li[contains(@class,'sugTouple')] | //div[contains(@class,'sugItem')]")

                clicked = False
                if sug_items:
                    for item in sug_items:
                        item_text = item.text.strip().lower()
                        # Prefer close match
                        if skill.lower() in item_text or item_text in skill.lower():
                            driver.execute_script("arguments[0].click();", item)
                            clicked = True
                            break
                    if not clicked and sug_items:
                        # Click first suggestion
                        driver.execute_script("arguments[0].click();", sug_items[0])
                        clicked = True

                if not clicked:
                    # Try pressing Enter
                    inp.send_keys(Keys.ENTER)
                    time.sleep(1)

                added_skills.append(skill)
                existing_skills.add(skill.lower())
                log(f"[+] Successfully selected skill: '{skill}'")
                time.sleep(1)

            except Exception as e:
                log(f"Could not add skill '{skill}': {e}")
                try:
                    inp.clear()
                except Exception:
                    pass

        # Locate Save button in the modal
        save_btn = None
        save_selectors = [
            "//button[@aria-label='Save']",
            "//button[contains(@class,'ButtonWithLoader') and contains(.,'Save')]",
            "//button[normalize-space()='Save']",
            "//button[@type='submit' and contains(.,'Save')]"
        ]

        for sel in save_selectors:
            try:
                elems = driver.find_elements(By.XPATH, sel)
                for b in elems:
                    if b.is_displayed():
                        save_btn = b
                        break
                if save_btn:
                    break
            except Exception:
                continue

        if not save_btn:
            log("ERROR: Could not locate Save button in Key Skills modal.")
            return False

        log("Clicking 'Save' button to save all new Key Skills...")
        driver.execute_script("arguments[0].click();", save_btn)
        time.sleep(4)

        log("=" * 60)
        log(f"SUCCESS: Key skills updated! Added {len(added_skills)} new skills: {', '.join(added_skills)}")
        log("=" * 60)
        return True

    except Exception as e:
        log(f"Error updating key skills: {e}")
        return False
    finally:
        if driver:
            try:
                driver.quit()
                log("Browser session closed.")
            except Exception:
                pass

if __name__ == "__main__":
    success = update_key_skills()
    sys.exit(0 if success else 1)
