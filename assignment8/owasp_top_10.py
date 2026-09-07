# owasp_top_10.py
# Assignment 8, Task 6: scrape the OWASP Top 10 risk titles and links,
# store them in a list of dicts, print, and write to owasp_top_10.csv.
#
# NOTE ON TARGET PAGE: the assignment names
#   https://owasp.org/www-project-top-ten/
# but OWASP has since restructured that page into a project landing page
# that no longer lists the ten risks. The current list lives on the
# version page below. This is documented in challenges.txt.

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import csv
from time import sleep

# Set up the driver in headless mode
options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920x1080")

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options,
)

top_10 = []

try:
    # Load the page that actually contains the Top 10 list
    driver.get("https://owasp.org/Top10/2025/")
    sleep(3)  # let the MkDocs page render

    # Find all anchors, then keep the ones whose href matches the risk
    # URL pattern. This is the same logic proven to work during testing.
    all_a = driver.find_elements(By.TAG_NAME, "a")
    

    seen = set()
    for link in all_a:
        href = link.get_attribute("href") or ""
        if "/Top10/2025/A" in href and "_2025-" in href:
            title = (link.get_attribute("textContent") or "").strip()
            if title and href not in seen:
                seen.add(href)
                top_10.append({"Title": title, "Link": href})

    # Print the list to verify we have the right data
    for entry in top_10:
        print(entry)
    print(f"\nTotal risks captured: {len(top_10)}")

    # Task 6: write the list to owasp_top_10.csv
    with open("owasp_top_10.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Link"])
        for entry in top_10:
            writer.writerow([entry["Title"], entry["Link"]])

except Exception as e:
    print(f"An exception occurred: {type(e).__name__} {e}")
finally:
    driver.quit()