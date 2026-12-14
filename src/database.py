
import sqlite3
from pathlib import Path


# STEP 1: Define database location

DB_PATH = Path("data/news.db")


# STEP 2: Create database and table

def create_database():

    DB_PATH.parent.mkdir(exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articles (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT NOT NULL,

            description TEXT,

            link TEXT UNIQUE,

            published TEXT,

            category TEXT,

            source TEXT

        )
    """)

    connection.commit()

    connection.close()

    print("Database created successfully!")


# STEP 3: Insert news articles into database

def save_articles(articles):

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    for article in articles:

        cursor.execute("""
            INSERT OR IGNORE INTO articles
            (title, description, link, published, category, source)

            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            article["title"],
            article["description"],
            article["link"],
            article["published"],
            article["category"],
            article["source"]
        ))

    connection.commit()

    print(f"Articles stored in database: {cursor.rowcount}")

    connection.close()


# STEP 4: Retrieve news from database

def get_articles():

    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM articles
        ORDER BY id DESC
    """)

    articles = cursor.fetchall()

    connection.close()

    return articles


# STEP 5: Display database contents

if __name__ == "__main__":

    create_database()

    articles = get_articles()

    print("\nTotal articles in database:", len(articles))

    for article in articles[:5]:

        print("\nHeadline:", article["title"])

        print("Category:", article["category"])

        print("Source:", article["source"])
