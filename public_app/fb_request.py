import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# Chrome options
options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# STEP 1: Login manually
driver.get("https://www.facebook.com/")
print("👉 Log in to Facebook manually, then press ENTER here...")
input()

# STEP 2: Go to Friend Requests page
driver.get("https://www.facebook.com/friends/requests")
time.sleep(5)

def delete_requests():
    while True:
        delete_buttons = driver.find_elements(
            By.XPATH,
            "//div[@aria-label='Delete']"
        )

        if not delete_buttons:
            print("✅ No more friend requests found.")
            break

        for btn in delete_buttons:
            try:
                driver.execute_script("arguments[0].scrollIntoView(true);", btn)
                time.sleep(1)
                btn.click()
                time.sleep(2)  # delay to avoid detection
            except Exception as e:
                print("⚠️ Skipped one:", e)

        # Scroll to load more
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(4)

delete_requests()
print("🎉 Done! All received friend requests deleted.")
