
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path


# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="NewsLens AI",
    page_icon="📰",
    layout="wide"
)


# --------------------------------
# 2. DATABASE CONNECTION
# --------------------------------

DB_PATH = Path(__file__).parent / "data" / "news.db"


def load_news():

    connection = sqlite3.connect(DB_PATH)

    query = """
        SELECT *
        FROM articles
        ORDER BY id DESC
    """

    df = pd.read_sql_query(query, connection)

    connection.close()

    return df


# --------------------------------
# 3. LOAD NEWS
# --------------------------------

df = load_news()


# --------------------------------
# 4. SIDEBAR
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

st.sidebar.caption("Powered by Python, SQLite and Streamlit")


# --------------------------------
# 5. MAIN HEADER
# --------------------------------

st.title("📰 NewsLens AI")

st.subheader("Your world. One intelligent feed.")

st.write(
    "Explore news collected from multiple categories "
    "and discover important stories in one place."
)

st.divider()


# --------------------------------
# 6. DASHBOARD METRICS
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
# 7. SEARCH NEWS
# --------------------------------

st.subheader("🔍 Search News")

search_query = st.text_input(
    "Search by headline or description",
    placeholder="Example: artificial intelligence, healthcare..."
)


# --------------------------------
# 8. FILTER NEWS
# --------------------------------

filtered_df = df.copy()


if selected_category != "All":

    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]


if search_query:

    mask = (
        filtered_df["title"].fillna("").str.contains(
            search_query, case=False
        )
        |
        filtered_df["description"].fillna("").str.contains(
            search_query, case=False
        )
    )

    filtered_df = filtered_df[mask]


# --------------------------------
# 9. NEWS ANALYTICS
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
# 10. DISPLAY NEWS ARTICLES
# --------------------------------

st.divider()

st.subheader("🗞️ Latest News")

st.write(
    f"Showing {len(filtered_df)} articles"
)

if filtered_df.empty:

    st.warning("No matching articles found.")

else:

    for _, article in filtered_df.iterrows():

        with st.container(border=True):

            st.markdown(
                f"### {article['title']}"
            )

            st.caption(
                f"{article['category']} | "
                f"{article['source']} | "
                f"{article['published']}"
            )

            description = article["description"]

            if pd.notna(description) and description:

                st.write(description)

            if pd.notna(article["link"]) and article["link"]:

                st.link_button(
                    "Read Original Article",
                    article["link"]
                )


# --------------------------------
# 11. FOOTER
# --------------------------------

st.divider()

st.caption(
    "NewsLens AI | Intelligent News Aggregation Platform"
)

st.caption(
    "News content belongs to its respective publishers. "
    "Visit original sources to read full articles."
)
