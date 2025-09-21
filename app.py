# Part 4: Streamlit Application

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter
import re

# ==============================
# Load the data
# ==============================
@st.cache_data
def load_data(nrows=50000):
    df = pd.read_csv("data/metadata.csv", nrows=nrows)
    df['year'] = pd.to_datetime(df['publish_time'], errors='coerce').dt.year
    return df

df = load_data()

# ==============================
# App title and description
# ==============================
st.title("📊 CORD-19 Data Explorer")
st.write("An interactive exploration of COVID-19 research papers from the CORD-19 dataset.")

# ==============================
# Sidebar filters
# ==============================
st.sidebar.header("Filters")

year_range = st.sidebar.slider(
    "Select Year Range",
    int(df['year'].min()),
    int(df['year'].max()),
    (2019, int(df['year'].max()))
)

# Filter data
df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
st.write(f"Showing {len(df_filtered)} papers from {year_range[0]} to {year_range[1]}")

# ==============================
# 1. Publications by year
# ==============================
st.subheader("📅 Publications by Year")
year_counts = df_filtered['year'].value_counts().sort_index()

fig, ax = plt.subplots()
year_counts.plot(kind='bar', ax=ax, color='skyblue')
ax.set_title("Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# ==============================
# 2. Top Journals
# ==============================
st.subheader("🏛 Top Journals")
top_journals = df_filtered['journal'].fillna('Unknown').value_counts().head(10)

fig, ax = plt.subplots()
top_journals.plot(kind='barh', ax=ax, color='orange')
ax.set_title("Top 10 Journals")
ax.invert_yaxis()
st.pyplot(fig)

# ==============================
# 3. Word Cloud of Titles
# ==============================
st.subheader("☁️ Word Cloud of Paper Titles")
titles_text = " ".join(df_filtered['title'].dropna().astype(str).str.lower())

if titles_text.strip():
    wc = WordCloud(width=800, height=400, background_color="white").generate(titles_text)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
else:
    st.write("No title text available for this selection.")

# ==============================
# 4. Top Words in Titles
# ==============================
st.subheader("📝 Top Words in Titles")
words = re.findall(r'\b[a-z]{3,}\b', titles_text)
stopwords = set([
    'the','and','for','from','with','that','this','are','was','were',
    'have','has','had','not','but','use','using',
    'covid','coronavirus','sars','covid19','covid-19'
])
words = [w for w in words if w not in stopwords]
freq = Counter(words)
common_words = freq.most_common(20)
st.write("Top 20 Words in Titles:", common_words)

# ==============================
# 5. Show Sample Data
# ==============================
st.subheader("🔍 Sample Data")
st.dataframe(df_filtered[['title','authors','journal','year']].head(20))
