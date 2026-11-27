import os
import sys
import json
import time
from datetime import datetime, timedelta
from update_profile import update_naukri_headline, load_config, log

def format_seconds(seconds):
    mins, secs = divmod(int(seconds), 60)
    hours, mins = divmod(mins, 60)
    if hours > 0:
        return f"{hours}h {mins}m {secs}s"
    return f"{mins}m {secs}s"

def main():
    print("=" * 65)
    print("        NAUKRI AUTOMATIC HOURLY PROFILE UPDATER")
    print("=" * 65)
    print("This runner will periodically update your Naukri profile")
    print("to keep it marked as 'Recently Active' for recruiters.")
    print("Press Ctrl+C at any time to stop.")
    print("=" * 65)

    while True:
        config = load_config()
        interval_minutes = config.get("interval_minutes", 60)
        interval_seconds = max(interval_minutes * 60, 300) # Minimum 5 minutes for safety

        print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Triggering profile update...")
        try:
            success = update_naukri_headline()
            if success:
                print("[+] Update succeeded.")
            else:
                print("[-] Update failed or skipped. Check updater.log for details.")
        except Exception as e:
            print(f"[!] Error during update run: {e}")

        next_run = datetime.now() + timedelta(seconds=interval_seconds)
        print(f"[+] Next update scheduled at: {next_run.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"[+] Waiting for {interval_minutes} minutes...\n")

        # Sleep loop with countdown
        start_sleep = time.time()
        while time.time() - start_sleep < interval_seconds:
            remaining = interval_seconds - (time.time() - start_sleep)
            sys.stdout.write(f"\rNext update in: {format_seconds(remaining)} | Press Ctrl+C to stop   ")
            sys.stdout.flush()
            time.sleep(1)
        sys.stdout.write("\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[INFO] Hourly updater stopped by user.")
        sys.exit(0)
