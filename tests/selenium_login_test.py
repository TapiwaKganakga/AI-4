# Selenium login test (Python)
# Requires: selenium, webdriver-manager (or a chromedriver in PATH)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def run_login_tests(base_url):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    results = {}
    try:
        driver.get(base_url + "/login")
        time.sleep(1)

        # Valid login (example)
        driver.find_element(By.ID, "username").send_keys("testuser")
        driver.find_element(By.ID, "password").send_keys("Correct123")
        driver.find_element(By.ID, "login").click()
        time.sleep(1)
        results['valid'] = "Dashboard" in driver.page_source or driver.current_url != base_url + "/login"

        # Invalid login
        driver.get(base_url + "/login")
        time.sleep(0.5)
        driver.find_element(By.ID, "username").clear()
        driver.find_element(By.ID, "password").clear()
        driver.find_element(By.ID, "username").send_keys("wrong")
        driver.find_element(By.ID, "password").send_keys("wrong")
        driver.find_element(By.ID, "login").click()
        time.sleep(1)
        results['invalid'] = "Invalid" in driver.page_source or "incorrect" in driver.page_source.lower()

    finally:
        driver.quit()
    return results

if __name__ == '__main__':
    # Replace with the app URL or local HTML file (file:///...)
    base_url = "https://example.com"  # change before running
    print("Running login tests against", base_url)
    print(run_login_tests(base_url))
