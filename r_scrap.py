from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import pandas as pd
import time

print("✅ Starting Reliance Digital Scraper...")

# Set up Chrome
service = Service("chromedriver.exe")
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=service, options=options)

# Open the laptops page under 25000
url = "https://www.reliancedigital.in/collection/laptops?internal_source=navigation&page_no=1&page_size=12&page_type=number&sort_on=price_asc&q=laptop%20under%2025000"
driver.get(url)
time.sleep(5)

# Scroll to load all content
for i in range(3):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

titles, prices, links = [], [], []

# ✅ Find product containers using reliable class
products = driver.find_elements(By.CSS_SELECTOR, "product-card-details")

print("🔍 Products found:", len(products))

for product in products:
    try:
        title_elem = product.find_element(By.CSS_SELECTOR, "p.TextWeb__Text-sc-1cyx778-0.bRWEnv")
        price_elem = product.find_element(By.CSS_SELECTOR, "span.TextWeb__Text-sc-1cyx778-0.jzvkjm")
        link_elem = product.find_element(By.TAG_NAME, "a")

        title = title_elem.text.strip()
        price_text = price_elem.text.strip().replace("₹", "").replace(",", "")
        price = int(price_text)

        link = link_elem.get_attribute("href")
        full_link = "https://www.reliancedigital.in" + link if link.startswith("/") else link

        if price <= 25000:
            titles.append(title)
            prices.append(price)
            links.append(full_link)
    except Exception as e:
        continue

driver.quit()

df = pd.DataFrame({
    "Title": titles,
    "Price (INR)": prices,
    "Link": links,
    "Website": "Reliance Digital",
    "Condition": "New"
})

df.to_csv("reliance_laptops_under_25000.csv", index=False)
print(f"✅ Scraped {len(df)} laptops from Reliance Digital.")
