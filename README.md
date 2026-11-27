# 🚀 Naukri Profile Auto-Updater (Every 3 Hours)

Automate updating your **Naukri.com** profile **every 3 hours** to keep your profile marked as **"Recently Active"** / **"Updated Just Now"**.

When recruiters search for candidates on Naukri, profiles updated most recently get top ranking and maximum visibility. This script safely touches your **Resume Headline** (by toggling a trailing period `.`), signaling Naukri's algorithm that your profile was updated.

---

## 📁 Location
Your files are located at:
`C:\Users\USER\Pictures\DUMMY_JSP\naukri_updater`

---

## ⚡ Quick Start Guide (3 Simple Steps)

### Step 1: One-Time Login Setup
Double-click:
👉 **`1_SETUP_LOGIN.bat`**
*(or run `py login_setup.py` in terminal)*

1. A dedicated Chrome window will open.
2. Log in to your Naukri account normally (enter email, password, and OTP/CAPTCHA if prompted).
3. Once you see your profile/dashboard, return to the terminal and press **Enter**.
4. Your login session is permanently saved in the local `chrome_profile` folder. **You will not need to enter your password or OTP again.**

---

### Step 2: Test Single Update
Double-click:
👉 **`2_TEST_UPDATE.bat`**
*(or run `py update_profile.py` in terminal)*

- The script will open your profile, locate the Resume Headline, toggle the ending character, click **Save**, and close.
- Check the output in terminal or inspect `updater.log` to confirm the update succeeded.

---

### Step 3: Choose Your Hourly Automation Method

You have two choices to run every 1 hour:

#### 🔹 Method A: Windows Background Scheduled Task (Recommended)
Double-click:
👉 **`4_ENABLE_WINDOWS_TASK.bat`**

- Automatically registers a Windows Scheduled Task (`NaukriHourlyUpdater`).
- Runs **silently in the background every 1 hour** via `run_silent.vbs`.
- No command prompt windows will pop up or interrupt you.
- To disable it at any time, simply double-click **`5_DISABLE_WINDOWS_TASK.bat`**.

#### 🔹 Method B: Live Console Window with Countdown
Double-click:
👉 **`3_START_HOURLY_LOOP.bat`**
*(or run `py run_hourly.py`)*

- Runs an immediate update and shows a live countdown timer until the next hour.
- Press `Ctrl + C` at any time to stop.

---

## 🎯 Auto Job Application (Suitable Roles)

The bot automatically searches and applies for jobs matching your skills (**Java Full Stack Developer**, **Java Developer**, **Spring Boot Developer**, 4 years exp).

* **On-Demand Auto-Apply**: Double-click 👉 **`6_AUTO_APPLY_JOBS.bat`**
* **Scheduled Auto-Apply**: Enabled automatically in `config.json` (`"auto_apply_on_schedule": true`), so every 8 hours along with your profile update, it safely applies to fresh matching jobs!
* **Application Tracker**: All applied jobs are recorded in:
  📄 [`applied_jobs.csv`](file:///C:/Users/USER/Pictures/DUMMY_JSP/naukri_updater/applied_jobs.csv) *(open in Excel or Notepad anytime)*.
  It tracks: Date, Job Title, Company Name, URL, and Status.
  Duplicate applications are automatically prevented!

---

## ⚡ Update Key Skills Automatically
Double-click 👉 **`7_UPDATE_SKILLS.bat`** to automatically add high-demand skills (Kafka, Docker, Spring Security, Hibernate, etc.) to your profile!

---

## 💰 Update Expected Salary / LPA
Double-click 👉 **`8_UPDATE_SALARY.bat`** to update your preferred expected salary in your Career Profile (currently set to **12 Lakhs / ₹12,00,000**)!

---

## ⚙️ Configuration (`config.json`)

You can edit `config.json` with Notepad to customize behavior:

```json
{
  "interval_minutes": 60,
  "active_hours_only": false,
  "active_hours_start": 9,
  "active_hours_end": 21,
  "headless": false
}
```

* **`interval_minutes`**: Interval between updates (default: `60` minutes).
* **`active_hours_only`**: Set to `true` if you only want updates during daytime (e.g. 9 AM to 9 PM). Set to `false` for 24/7.
* **`active_hours_start`**: Start hour in 24-hr format (e.g., `9` = 9:00 AM).
* **`active_hours_end`**: End hour in 24-hr format (e.g., `21` = 9:00 PM).
* **`headless`**: Set to `true` if you want Chrome to run completely headless (Note: standard visible mode is safer to avoid bot detection).

---

## 📄 Logs & Verification

All update events are recorded in:
`C:\Users\USER\Pictures\DUMMY_JSP\naukri_updater\updater.log`

Example log entry:
```
[2026-11-23 17:50:02] Launching browser session...
[2026-11-23 17:50:06] Navigating to Naukri Profile...
[2026-11-23 17:50:10] Locating Resume headline section...
[2026-11-23 17:50:11] Clicked edit button.
[2026-11-23 17:50:12] Current headline ending: 'ears.'
[2026-11-23 17:50:12] New headline ending:     'ears'
[2026-11-23 17:50:13] Clicked 'Save' button.
[2026-11-23 17:50:16] SUCCESS: Naukri resume headline updated successfully! Profile marked fresh.
[2026-11-23 17:50:17] Browser session closed.
```
