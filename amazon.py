from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
import pandas as pd
from datetime import datetime

# Setup
driver_path = "chromedriver.exe"  # Chrome v137
service = Service(driver_path)

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("user-agent=Mozilla/5.0")

driver = webdriver.Chrome(service=service, options=options)

# Target Amazon category
driver.get("https://www.amazon.in/s?k=mobile+iphone")
time.sleep(4)

titles, prices, ratings, reviews = [], [], [], []

# ⏩ Scrape 15 pages (~500+ products)
for page in range(1, 30):
    print(f"🔄 Scraping Page {page}...")
    time.sleep(3)
    
    products = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")
    
    for product in products:
        try:
            title = product.find_element(By.TAG_NAME, "h2").text
        except:
            title = "N/A"
        
        try:
            price = product.find_element(By.CLASS_NAME, "a-price-whole").text.replace(",", "")
            price = int(price)
        except:
            price = None
        
        try:
            rating = product.find_element(By.XPATH, ".//span[@class='a-icon-alt']").get_attribute("innerHTML")
            rating = float(rating.split()[0])
        except:
            rating = None
        
        try:
            review = product.find_element(By.XPATH, ".//span[@class='a-size-base']").text.replace(",", "")
            reviews_count = int(review)
        except:
            reviews_count = None

        titles.append(title)
        prices.append(price)
        ratings.append(rating)
        reviews.append(reviews_count)

    # Go to next page
    try:
        next_btn = driver.find_element(By.XPATH, "//a[contains(@class,'s-pagination-next')]")
        next_btn.click()
    except:
        print("❌ No more pages.")
        break

driver.quit()

# Save to DataFrame
df = pd.DataFrame({
    "Date": datetime.today().date(),
    "Title": titles,
    "Price": prices,
    "Rating": ratings,
    "Reviews": reviews
})

df["Brand"] = df["Title"].apply(lambda x: x.split()[0] if isinstance(x, str) else "Unknown")

# Save as CSV
df.to_csv("amazon_mobiles.csv", index=False)
print(f"✅ Scraped {len(df)} products.")
print(df.head(10))
