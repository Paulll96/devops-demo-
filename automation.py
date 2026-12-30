
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Open Chrome browser
driver = webdriver.Chrome()

# Maximize window
driver.maximize_window()

# Open Amazon India
driver.get("https://www.amazon.in")

# Wait for website to load
time.sleep(3)

# Find Amazon search box
search_box = driver.find_element(By.ID, "twotabsearchtextbox")

# Search for Samsung Fold 8
search_box.send_keys("Samsung Galaxy Z Fold 8")

# Press Enter
search_box.send_keys(Keys.ENTER)

# Wait for search results
time.sleep(5)

# Print page title
print("Page Title:", driver.title)

# Keep browser open for 10 seconds
time.sleep(10)

# Close browser
driver.quit()
