import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3

BASE_URL = "https://quotes.toscrape.com/page/{}/"

def scrape_quotes(pages=10):
    all_data = []

    for page in range(1, pages + 1):
        print(f"Scraping page {page}")
        url = BASE_URL.format(page)
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("div", class_="quote")

        for q in quotes:
            text = q.find("span", class_="text").text.strip()
            author = q.find("small", class_="author").text.strip()
            tags = ",".join([tag.text for tag in q.find_all("a", class_="tag")])
            profile = q.find("a")["href"]
            author_profile = "https://quotes.toscrape.com" + profile

            all_data.append({
                "quote": text,
                "author": author,
                "tags": tags,
                "author_profile": author_profile
            })

    return all_data


def save_csv(data):
    df = pd.DataFrame(data)
    df.to_csv("quotes.csv", index=False)
    print("✅ Data saved to quotes.csv")


def save_sqlite(data):
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT UNIQUE,
            author TEXT,
            tags TEXT,
            author_profile TEXT
        )
    """)

    for item in data:
        try:
            cursor.execute("""
                INSERT OR IGNORE INTO quotes (quote, author, tags, author_profile)
                VALUES (?, ?, ?, ?)
            """, (
                item["quote"],
                item["author"],
                item["tags"],
                item["author_profile"]
            ))
        except Exception as e:
            print("Insert error:", e)

    conn.commit()
    conn.close()
    print("✅ Data saved to quotes.db")


if __name__ == "__main__":
    data = scrape_quotes(10)
    save_csv(data)
    save_sqlite(data)
