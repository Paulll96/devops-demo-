
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# Configure Chrome
options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

try:
    # Open Wikipedia page
    url = "https://en.wikipedia.org/wiki/Alexander_the_Great"
    driver.get(url)

    # Wait for page to load
    time.sleep(3)

    # Extract article heading
    title = driver.find_element(By.ID, "firstHeading").text

    # Extract main article content
    article = driver.find_element(By.ID, "mw-content-text")
    paragraphs = article.find_elements(By.TAG_NAME, "p")

    # Collect text
    data = title + "\n\n"

    for paragraph in paragraphs:
        text = paragraph.text.strip()
        if text:
            data += text + "\n\n"

    # Create and write to a new text file
    with open("alexander_the_great.txt", "w", encoding="utf-8") as file:
        file.write(data)

    print("Data successfully scraped!")
    print("Saved in alexander_the_great.txt")

finally:
    driver.quit()
