from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pandas as pd
import time

print("✅ Script started...")

# Setup Chrome Driver
service = Service('chromedriver.exe')  # must match your Chrome version
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=service, options=options)

# Open Amazon and search
url = "https://www.amazon.in/s?k=laptop+under+25000"
driver.get(url)
time.sleep(3)

titles, prices, links = [], [], []

# Loop through 3 pages
for page in range(3):
    print(f"🔄 Scraping Page {page+1}...")
    time.sleep(3)

    # Scroll to bottom to load more results
    driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.END)
    time.sleep(2)

    products = driver.find_elements(By.XPATH, '//div[@data-component-type="s-search-result"]')

    for product in products:
        try:
            title = product.find_element(By.TAG_NAME, 'h2').text
            link = product.find_element(By.TAG_NAME, 'a').get_attribute('href')

            # Handle price (whole + fractional if needed)
            whole = product.find_element(By.CLASS_NAME, 'a-price-whole').text.replace(',', '').strip()
            fraction = product.find_element(By.CLASS_NAME, 'a-price-fraction').text.strip()
            price = int(whole + fraction)

            if price <= 25000:
                titles.append(title)
                prices.append(price)
                links.append(link)
        except:
            continue

    # Try going to next page
    try:
        next_button = driver.find_element(By.CSS_SELECTOR, 'a.s-pagination-next')
        next_button.click()
    except:
        print("❌ No more pages.")
        break

driver.quit()

# Save data
df = pd.DataFrame({
    'Title': titles,
    'Price (INR)': prices,
    'Link': links,
    'Website': 'Amazon',
    'Condition': 'New'
})

df.to_csv("amazon_laptops_under_25000.csv", index=False)
print(f"✅ Scraped {len(df)} laptops and saved to CSV!")

