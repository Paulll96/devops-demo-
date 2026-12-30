
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Chrome settings
options = webdriver.ChromeOptions()
options.add_argument("--autoplay-policy=no-user-gesture-required")

# Start browser
driver = webdriver.Chrome(options=options)
driver.maximize_window()

# Open Rick Roll video at chorus
driver.get("https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=43s")

# Wait for video loading
time.sleep(5)

# Get video element
video = driver.find_element(By.TAG_NAME, "video")

# Jump to chorus
driver.execute_script("""
    arguments[0].currentTime = 43;
    arguments[0].muted = false;
    arguments[0].play();
""", video)

# Play chorus for 30 seconds
time.sleep(30)

# Close browser
driver.quit()
