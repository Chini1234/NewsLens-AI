
# NewsLens AI
## 🚀 Live Demo

Try NewsLens AI here: [Launch NewsLens AI](https://newslens-ai-chinmayee.streamlit.app/)
### Your world. One intelligent feed.

NewsLens AI is a Python-based news aggregation dashboard that collects news from RSS feeds, stores articles in an SQLite database, and presents them through an interactive Streamlit web application.

## Features

- Automated news collection using RSS feeds
- News categorization
- Duplicate article removal
- SQLite database storage
- Interactive Streamlit dashboard
- News search and category filtering
- Interactive analytics and visualizations

## Tech Stack

- Python
- Pandas
- SQLite
- Streamlit
- Plotly
- Feedparser
- BeautifulSoup

## Project Structure

NewsLens-AI/
├── app.py
├── src/
│   ├── news_collector.py
│   └── database.py
├── data/
├── models/
├── notebooks/
├── assets/
└── README.md

## Installation

Clone the repository:

```bash
git clone https://github.com/Chini1234/NewsLens-AI.git
cd NewsLens-AI
```

Create and activate the environment:

```bash
conda create -n newslens python=3.11 -y
conda activate newslens
```

Install dependencies:

```bash
pip install pandas numpy requests feedparser beautifulsoup4 streamlit plotly scikit-learn
```

Run the news collector:

```bash
python src/news_collector.py
```

Launch the dashboard:

```bash
streamlit run app.py
```

## Current Status

- [x] RSS news collection
- [x] SQLite database integration
- [x] Streamlit dashboard
- [ ] AI-powered news summarization
- [ ] Machine learning-based topic classification
- [ ] Sentiment analysis
- [ ] Semantic search
- [ ] Trending topic detection

## Author

Your Name
Chinmayee Priyadarshini
