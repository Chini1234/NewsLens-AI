
import sqlite3
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# --------------------------------
# 1. PROJECT PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "news.db"

MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

MODEL_PATH = MODEL_DIR / "news_classifier.pkl"


# --------------------------------
# 2. LOAD DATA FROM SQLITE
# --------------------------------

print("Loading news data...")

connection = sqlite3.connect(DB_PATH)

df = pd.read_sql_query(
    "SELECT title, description, category FROM articles",
    connection
)

connection.close()

print("Total articles:", len(df))


# --------------------------------
# 3. DATA PREPROCESSING
# --------------------------------

df = df.dropna(subset=["category"])

df["title"] = df["title"].fillna("")

df["description"] = df["description"].fillna("")

df["text"] = (
    df["title"] + " " + df["description"]
).str.strip()

df = df[df["text"] != ""]

print("\nCategory distribution:")

print(df["category"].value_counts())


# --------------------------------
# 4. PREPARE FEATURES AND LABELS
# --------------------------------

X = df["text"]

y = df["category"]


# --------------------------------
# 5. TRAIN-TEST SPLIT
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining articles:", len(X_train))

print("Testing articles:", len(X_test))


# --------------------------------
# 6. BUILD ML PIPELINE
# --------------------------------

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            stop_words="english",
            max_features=5000,
            ngram_range=(1, 2)
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )
    )
])


# --------------------------------
# 7. TRAIN MODEL
# --------------------------------

print("\nTraining news classification model...")

model.fit(X_train, y_train)

print("Training completed!")


# --------------------------------
# 8. EVALUATE MODEL
# --------------------------------

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nMODEL ACCURACY:")

print(f"{accuracy * 100:.2f}%")


print("\nCLASSIFICATION REPORT:")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


print("\nCONFUSION MATRIX:")

print(
    confusion_matrix(
        y_test,
        predictions,
        labels=model.classes_
    )
)


# --------------------------------
# 9. SAVE TRAINED MODEL
# --------------------------------

joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")

print("Model location:", MODEL_PATH)


# --------------------------------
# 10. TEST WITH A NEW ARTICLE
# --------------------------------

sample_news = """
Scientists develop a new artificial intelligence
system to help doctors detect diseases using medical images.
"""

predicted_category = model.predict([sample_news])[0]

print("\nNEW ARTICLE TEST:")

print("Article:", sample_news)

print("Predicted category:", predicted_category)
