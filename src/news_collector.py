
import feedparser
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime
from pathlib import Path

from database import create_database, save_articles

# STEP 1: Define our news sources

NEWS_SOURCES = {
    "Technology": "https://feeds.bbci.co.uk/news/technology/rss.xml",
    "World": "https://feeds.bbci.co.uk/news/world/rss.xml",
    "Business": "https://feeds.bbci.co.uk/news/business/rss.xml",
    "Healthcare": "https://feeds.bbci.co.uk/news/health/rss.xml"
}


# STEP 2: Clean the article description

def clean_text(text):

    soup = BeautifulSoup(text, "html.parser")

    return soup.get_text(separator=" ", strip=True)


# STEP 3: Collect news from one source

def fetch_news(category, feed_url):

    print(f"\nFetching {category} news...")

    feed = feedparser.parse(feed_url)

    articles = []

    for entry in feed.entries:

        article = {
            "title": entry.get("title", "No title"),
            "description": clean_text(
                entry.get("summary", "")
            ),
            "link": entry.get("link", ""),
            "published": entry.get("published", ""),
            "category": category,
            "source": "BBC News"
        }

        articles.append(article)

    print(f"Collected {len(articles)} articles")

    return articles


# STEP 4: Collect news from all sources

def collect_all_news():

    all_articles = []

    for category, feed_url in NEWS_SOURCES.items():

        articles = fetch_news(category, feed_url)

        all_articles.extend(articles)

    return all_articles


# STEP 5: Remove duplicate articles

def remove_duplicates(articles):

    unique_articles = {}

    for article in articles:

        link = article["link"]

        if link and link not in unique_articles:

            unique_articles[link] = article

    return list(unique_articles.values())


# STEP 6: Save news into a CSV file

def save_news(articles):

    df = pd.DataFrame(articles)

    output_folder = Path("data")

    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "news.csv"

    df.to_csv(output_file, index=False, encoding="utf-8-sig")

    print(f"\nNews saved successfully: {output_file}")

    print(f"Total unique articles: {len(df)}")


# STEP 7: Main program


def main():

    print("================================")
    print("       NEWSLENS AI")
    print("    NEWS COLLECTION SYSTEM")
    print("================================")

    # 1. Collect news
    articles = collect_all_news()

    # 2. Remove duplicate articles
    articles = remove_duplicates(articles)

    # 3. Save news in CSV
    save_news(articles)

    # 4. Create SQLite database
    create_database()

    # 5. Insert articles into database
    save_articles(articles)

    print("\nNews collection completed!")


if __name__ == "__main__":
    main()
