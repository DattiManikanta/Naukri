import os
import sys
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    profile_dir = os.path.join(base_dir, "chrome_profile")
    os.makedirs(profile_dir, exist_ok=True)

    print("=" * 65)
    print("         NAUKRI ONE-TIME LOGIN SETUP")
    print("=" * 65)
    print("This will open a dedicated Chrome window.")
    print("Please log in to your Naukri account in that window.")
    print("Your session will be saved locally so you won't need to log in again.")
    print("=" * 65)

    options = Options()
    options.add_argument(f"--user-data-dir={profile_dir}")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_argument("--start-maximized")

    try:
        driver = webdriver.Chrome(options=options)
    except Exception as e:
        print(f"\n[ERROR] Could not start Chrome. Error: {e}")
        print("\nPlease ensure any Chrome window using this updater is closed before running.")
        sys.exit(1)

    try:
        print("\nOpening Naukri login page...")
        driver.get("https://www.naukri.com/nlogin/login")

        print("\n--> In the opened Chrome window, please log in to your Naukri account.")
        print("--> Complete any OTP / Verification if prompted.")
        print("--> The script will automatically detect when you are logged in (or you can press Enter).")

        # Automatically detect login or allow pressing Enter
        logged_in = False
        start_time = time.time()
        
        # Non-blocking wait loop checking current URL or cookies
        while time.time() - start_time < 300: # 5 minutes max wait
            try:
                current_url = driver.current_url.lower()
                # When logged in, Naukri redirects away from login page to mnjuser/homepage or profile
                if "mnjuser" in current_url or "mynaukri" in current_url or "homepage" in current_url:
                    logged_in = True
                    print("\n[+] Login detected automatically!")
                    break
                
                # Check for Naukri session cookies
                cookies = {c['name']: c['value'] for c in driver.get_cookies()}
                if 'naukri_session' in cookies or 'nauk_auth' in cookies or '_nk_u' in cookies:
                    logged_in = True
                    print("\n[+] Session detected automatically!")
                    break
            except Exception:
                pass
            time.sleep(2)

        if not logged_in:
            input("\n[If you are already logged in, press ENTER here to continue...]\n")

        print("Verifying session on profile page...")
        driver.get("https://www.naukri.com/mnjuser/profile")
        time.sleep(4)

        current_url = driver.current_url.lower()
        if "login" in current_url:
            print("\n[WARNING] Still redirected to login page. Login may not have completed.")
            print("Please run this script again and make sure you complete login.")
        else:
            print("\n" + "=" * 65)
            print(" [SUCCESS] Naukri session successfully established and saved!")
            print(" Profile Directory:", profile_dir)
            print(" You can now close this window and run the hourly updater.")
            print("=" * 65)
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")
    finally:
        print("\nClosing Chrome setup window...")
        driver.quit()

if __name__ == "__main__":
    main()
