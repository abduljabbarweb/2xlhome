from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# Setup headless Chrome browser
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
driver = webdriver.Chrome(options=options)

# URL for Cushions category (only one page)
url = "https://2xlhome.com/ae-en/accessory/soft-furnishing/cushions"

all_links = []

driver.get(url)
time.sleep(3)  # Wait for page to load

# Find all product link anchors
product_links = driver.find_elements(By.CSS_SELECTOR, "li.product-item a.product-item-link")

for link in product_links:
    href = link.get_attribute("href")
    if href:
        all_links.append(href)

# Remove duplicates
all_links = list(dict.fromkeys(all_links))

# Output results
print(f"✅ Total product links found: {len(all_links)}\n")
for link in all_links:
    print(link)

driver.quit()
