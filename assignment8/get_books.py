# get_books.py
# Assignment 8, Tasks 3 and 4: scrape Durham County Library (BiblioCommons)
# search results for "learning spanish" and save to CSV and JSON.

# Task 3: imports from selenium and webdriver_manager, plus pandas and json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
from time import sleep

# Task 3: set up the driver (headless so no browser window pops up)
options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920x1080")

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options,
)

# results list: one dict per book (Task 3)
results = []

try:
    # Task 3: load the search page from Task 2
    url = "https://durhamcounty.bibliocommons.com/v2/search?query=learning%20spanish&searchType=smart"
    driver.get(url)

    # The results are rendered by JavaScript, so give the page a moment to populate
    sleep(3)

    # Task 3: find all the search-result li elements, using tag + class from Task 2
    items = driver.find_elements(By.CSS_SELECTOR, "li.cp-search-result-item")
    print(f"Found {len(items)} search result items")

    # Task 3 main loop: one dict per result
    for item in items:
        # Title: the visible title text lives in span.title-content
        # (not the h3 itself, which also contains a screen-reader span)
        title = item.find_element(By.CSS_SELECTOR, "h3.cp-title span.title-content").text.strip()

        # Authors: there may be more than one a.author-link; join with ;
        author_links = item.find_elements(By.CSS_SELECTOR, "a.author-link")
        authors = "; ".join(a.text.strip() for a in author_links if a.text.strip())

        # Format and year: div.cp-format-info holds it; the visible text is
        # in span.display-info-primary (e.g. "eAudiobook, 2026").
        # Take the first format listed for this result.
        format_year = item.find_element(
            By.CSS_SELECTOR, "div.cp-format-info span.display-info-primary"
        ).text.strip()

        # Build the dict with the required keys and append to results
        book = {"Title": title, "Author": authors, "Format-Year": format_year}
        results.append(book)
        print(book)

    # Task 3: create a DataFrame from the list of dicts and print it
    df = pd.DataFrame(results)
    print(df)

    # Task 4: write the DataFrame to get_books.csv in the assignment8 folder
    df.to_csv("get_books.csv", index=False)

    # Task 4: write the results list to get_books.json in JSON format
    with open("get_books.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)

except Exception as e:
    print(f"An exception occurred: {type(e).__name__} {e}")
finally:
    driver.quit()