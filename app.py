import sqlite3
from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import streamlit as st


# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="NewsLens AI",
    page_icon="📰",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "news.db"
MODEL_PATH = BASE_DIR / "models" / "news_classifier.pkl"


# --------------------------------
# 2. DATABASE CONNECTION
# --------------------------------

@st.cache_data
def load_news():
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"News database not found: {DB_PATH}"
        )

    with sqlite3.connect(DB_PATH) as connection:
        df = pd.read_sql_query(
            "SELECT * FROM articles ORDER BY id DESC",
            connection
        )

    return df


# --------------------------------
# 3. AI MODEL LOADING
# --------------------------------

@st.cache_resource
def load_classifier():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Classifier model not found: {MODEL_PATH}"
        )

    return joblib.load(MODEL_PATH)


def classify_news(article_text):
    model = load_classifier()

    probabilities = model.predict_proba([article_text])[0]

    results = sorted(
        zip(model.classes_, probabilities),
        key=lambda x: x[1],
        reverse=True
    )

    return results


@st.cache_resource
def load_summarization_model():
    from transformers import pipeline

    return pipeline(
        "summarization",
        model="sshleifer/distilbart-cnn-12-6"
    )


def summarize_news(article_text):
    if not article_text or not article_text.strip():
        return "No article description available."

    summarizer = load_summarization_model()

    result = summarizer(
        article_text,
        max_length=100,
        min_length=10,
        do_sample=False,
        truncation=True
    )

    return result[0]["summary_text"]


# --------------------------------
# 4. LOAD NEWS
# --------------------------------

try:
    df = load_news()
except Exception as error:
    st.error(f"Could not load news database: {error}")
    st.stop()

if df.empty:
    st.warning("No news articles are available.")
    st.stop()


# --------------------------------
# 5. SIDEBAR
# --------------------------------

st.sidebar.title("📰 NewsLens AI")
st.sidebar.write("Your intelligent news platform")
st.sidebar.divider()

st.sidebar.subheader("News Categories")

categories = ["All"] + sorted(
    df["category"].dropna().unique().tolist()
)

selected_category = st.sidebar.selectbox(
    "Select category",
    categories
)

st.sidebar.divider()

st.sidebar.caption(
    "Powered by Python, SQLite, Streamlit and Hugging Face"
)


# --------------------------------
# 6. MAIN HEADER
# --------------------------------

st.title("📰 NewsLens AI")
st.subheader("Your world. One intelligent feed.")

st.write(
    "Explore news collected from multiple categories "
    "and discover important stories in one place."
)

st.divider()


# --------------------------------
# 7. DASHBOARD METRICS
# --------------------------------

total_articles = len(df)
total_categories = df["category"].nunique()
total_sources = df["source"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Articles", total_articles)
col2.metric("News Categories", total_categories)
col3.metric("News Sources", total_sources)

st.divider()


# --------------------------------
# 8. SEARCH NEWS
# --------------------------------

st.subheader("🔍 Search News")

search_query = st.text_input(
    "Search by headline or description",
    placeholder="Example: artificial intelligence, healthcare..."
)


# --------------------------------
# 9. FILTER NEWS
# --------------------------------

filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]

if search_query:
    mask = (
        filtered_df["title"].fillna("").str.contains(
            search_query,
            case=False,
            regex=False
        )
        |
        filtered_df["description"].fillna("").str.contains(
            search_query,
            case=False,
            regex=False
        )
    )

    filtered_df = filtered_df[mask]


# --------------------------------
# 10. AI NEWS CLASSIFIER
# --------------------------------

st.divider()
st.subheader("🤖 AI News Classifier")

st.write(
    "Enter a news article and let our machine learning "
    "model predict its category."
)

article_input = st.text_area(
    "Paste your news article here:",
    placeholder="Enter news headline and description...",
    height=150
)

if st.button("Predict News Category"):

    if article_input.strip():

        with st.spinner("Analyzing news article..."):

            try:
                results = classify_news(article_input)

                predicted_category = results[0][0]

                st.success(
                    f"Predicted Category: {predicted_category}"
                )

                st.write("### Category Probabilities")

                for category, probability in results:
                    st.progress(
                        float(probability),
                        text=f"{category}: {probability:.2%}"
                    )

            except Exception as error:
                st.error(f"Prediction failed: {error}")

    else:
        st.warning("Please enter some news text.")


# --------------------------------
# 11. NEWS ANALYTICS
# --------------------------------

st.divider()
st.subheader("📊 News Analytics")

chart1, chart2 = st.columns(2)

with chart1:
    category_counts = (
        df["category"]
        .value_counts()
        .reset_index()
    )

    category_counts.columns = ["Category", "Articles"]

    fig1 = px.bar(
        category_counts,
        x="Category",
        y="Articles",
        title="Articles by Category",
        color="Category"
    )

    st.plotly_chart(fig1, use_container_width=True)

with chart2:
    source_counts = (
        df["source"]
        .value_counts()
        .reset_index()
    )

    source_counts.columns = ["Source", "Articles"]

    fig2 = px.pie(
        source_counts,
        names="Source",
        values="Articles",
        title="News Source Distribution"
    )

    st.plotly_chart(fig2, use_container_width=True)


# --------------------------------
# 12. DISPLAY NEWS ARTICLES
# --------------------------------

st.divider()
st.subheader("🗞️ Latest News")

st.write(f"Showing {len(filtered_df)} articles")

if filtered_df.empty:
    st.warning("No matching articles found.")

else:
    for _, article in filtered_df.iterrows():

        with st.container(border=True):

            st.markdown(f"### {article['title']}")

            published = article.get("published", "")
            category = article.get("category", "")
            source = article.get("source", "")

            st.caption(
                f"{category} | {source} | {published}"
            )

            description = article.get("description", "")

            if pd.notna(description) and description:
                st.write(description)

            if st.button(
                "✨ Summarize with AI",
                key=f"summarize_{article['id']}"
            ):

                article_text = (
                    str(article["title"]) + ". " +
                    (
                        str(description)
                        if pd.notna(description)
                        else ""
                    )
                )

                with st.spinner(
                    "AI is reading and summarizing this news..."
                ):

                    try:
                        summary = summarize_news(article_text)

                        st.success("AI Summary")
                        st.write(summary)

                        st.caption(
                            "Generated using DistilBART. "
                            "Summary is based on available RSS content."
                        )

                    except Exception as error:
                        st.error(
                            f"Could not generate summary: {error}"
                        )

            link = article.get("link", "")

            if pd.notna(link) and link:
                st.link_button(
                    "Read Original Article",
                    link
                )


# --------------------------------
# 13. FOOTER
# --------------------------------

st.divider()

st.caption(
    "NewsLens AI | Intelligent News Aggregation Platform"
)

st.caption(
    "News content belongs to its respective publishers. "
    "Visit original sources to read full articles."
)
