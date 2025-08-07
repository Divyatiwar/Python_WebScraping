from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time
from datetime import datetime
import os

# ✅ ChromeDriver path (v137)
driver_path = "chromedriver.exe"

# ✅ Chrome options
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.7151.122 Safari/537.36")

# ✅ Setup driver
service = Service(driver_path)
driver = webdriver.Chrome(service=service, options=options)

# ✅ Load Flipkart mobile search page
driver.get("https://www.flipkart.com/search?q=mobiles")
time.sleep(5)

# ✅ Close popup if present
try:
    driver.find_element(By.XPATH, "//button[text()='✕']").click()
except:
    pass

# ✅ Scroll to load more products
for _ in range(5):
    driver.execute_script("window.scrollBy(0, 2000)")
    time.sleep(2)

# ✅ Extract product elements
products = driver.find_elements(By.XPATH, "//div[contains(@class,'_1AtVbE') and .//div[contains(@class,'_4rR01T')]]")
print(f"✅ Found {len(products)} products.")

# ✅ Extract product info
titles, prices, ratings = [], [], []

for p in products:
    try:
        title = p.find_element(By.CLASS_NAME, "_4rR01T").text
    except:
        title = "N/A"

    try:
        price = p.find_element(By.CLASS_NAME, "_30jeq3").text.replace("₹", "").replace(",", "")
        price = int(price)
    except:
        price = None

    try:
        rating = p.find_element(By.CLASS_NAME, "_3LWZlK").text
        rating = float(rating)
    except:
        rating = None

    titles.append(title)
    prices.append(price)
    ratings.append(rating)

driver.quit()

# ✅ Build DataFrame
df = pd.DataFrame({
    "Date": datetime.now().date(),
    "Title": titles,
    "Price": prices,
    "Rating": ratings
})
df["Brand"] = df["Title"].apply(lambda x: x.split()[0] if isinstance(x, str) else "Unknown")

# ✅ Save as CSV
os.makedirs("data", exist_ok=True)
df.to_csv("data/mobile_prices.csv", index=False)

print("📄 Sample Scraped Data:")
print(df.head())
