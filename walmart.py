from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time
from datetime import date
import random

# Setup driver without headless mode

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)

# Working Walmart laptop category
url = "https://www.walmart.com/browse/electronics/laptops/3944_3951_1089430"
driver.get(url)
time.sleep(5)  # Wait for JS to load

# Scroll to load more items
for _ in range(3):
    driver.execute_script("window.scrollBy(0, 2000);")
    time.sleep(2)

# Try finding products
products = driver.find_elements(By.CSS_SELECTOR, "div[data-type='items'] div[data-item-id]")

print(f"✅ Found {len(products)} products.")

titles, prices = [], []

for product in products:
    try:
        title = product.find_element(By.CSS_SELECTOR, "a span").text
    except:
        title = "N/A"
    try:
        price = product.find_element(By.CSS_SELECTOR, "span.price-main span.visuallyhidden").text
    except:
        price = "N/A"
    
    titles.append(title)
    prices.append(price)

driver.quit()

# Create dataframe
df = pd.DataFrame({
    "Product": titles,
    "Price": prices,
    "Date": date.today(),
    "StoreID": random.choices([101, 102, 103], k=len(titles)),
    "Category": "Laptop",
    "IsHoliday": "No",
    "Sales": [random.randint(10, 80) for _ in range(len(titles))]
})

df.to_csv("walmart_scraped_sales.csv", index=False)
print(df.head())
