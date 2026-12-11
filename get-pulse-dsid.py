#!/usr/bin/env python3
"""
Extract the DSID authentication cookie from a Pulse/Ivanti Connect Secure
login page using a real Chromium/Chrome browser (so WebAuthn/YubiKey works),
then print a ready-to-run openconnect command.

Usage:
    python3 get-pulse-dsid.py [URL]

Default URL: https://access.utk.edu
"""

import sys
import shutil
import subprocess
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, WebDriverException

DEFAULT_URL = "https://access.utk.edu"
COOKIE_NAME = "DSID"
TIMEOUT_SECONDS = 300

def find_chrome_binary():
    """Return the first usable Chromium/Chrome binary on PATH."""
    candidates = [
        "chromium",
        "chromium-browser",
        "google-chrome",
        "google-chrome-stable",
        "chrome",
    ]
    for name in candidates:
        path = shutil.which(name)
        if path:
            return path
    return None

def main():
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL

    binary = find_chrome_binary()
    if not binary:
        print("Error: Could not find Chromium or Google Chrome on PATH.")
        print("Install one of: chromium, chromium-browser, or google-chrome")
        sys.exit(1)

    print(f"Using browser: {binary}")
    print(f"Opening {url} ...")
    print("Complete the full login (including any YubiKey / Duo / MFA) in the browser window.")
    print(f"Waiting up to {TIMEOUT_SECONDS // 60} minutes for the {COOKIE_NAME} cookie...\n")

    options = Options()
    options.binary_location = binary
    # Keep the window visible and avoid some automation detection
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = None
    try:
        driver = webdriver.Chrome(options=options)
        driver.get(url)

        cookie = WebDriverWait(driver, TIMEOUT_SECONDS).until(
            lambda d: d.get_cookie(COOKIE_NAME)
        )

        value = cookie["value"]
        print("\nSuccess! DSID cookie obtained.\n")
        print("Run this command to connect:\n")
        print(f"sudo openconnect --protocol=nc -C 'DSID={value}' {url}\n")

        # Optional: if running as root, offer to launch openconnect directly
        if os.geteuid() == 0:
            answer = input("Launch openconnect now? [y/N] ").strip().lower()
            if answer in ("y", "yes"):
                cmd = [
                    "openconnect",
                    "--protocol", "nc",
                    "-C", f"DSID={value}",
                    url,
                ]
                print("Starting openconnect...")
                subprocess.run(cmd)

    except TimeoutException:
        print(f"\nTimed out waiting for the {COOKIE_NAME} cookie.")
        print("The login may have failed or the cookie name is different.")
    except WebDriverException as e:
        print(f"\nBrowser error: {e}")
        print("Make sure Chromium/Chrome is installed and can start.")
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    main()
