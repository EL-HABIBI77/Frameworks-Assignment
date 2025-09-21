import pandas as pd

# part 1
# Load the metadata.csv file from the data folder.
df = pd.read_csv("data/metadata.csv", nrows=50000)


# Show basic info
print("Shape of dataset:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

# Check column names
print("\nColumn names:")
print(df.columns)

# Check data types and missing values
print("\nInfo about dataset:")
print(df.info())

print("\nMissing values per column:")
print(df.isnull().sum())

# part 2
# ---- Data Cleaning ----

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract publication year
df['year'] = df['publish_time'].dt.year

# Add abstract word count
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# Drop rows where title is missing (titles are important)
df = df.dropna(subset=['title'])

print("\nAfter cleaning:")
print(df[['title', 'year', 'abstract_word_count']].head())

# part 3
# ---------- analysis only for 2019+ ----------
import os
import matplotlib.pyplot as plt
from collections import Counter
import re
from wordcloud import WordCloud

# ensure outputs exists
os.makedirs("outputs", exist_ok=True)

print("\nRows before filtering:", len(df))

# How many rows have no year (NaN)?
no_year = df['year'].isna().sum()
print("Rows with no valid year (NaN):", no_year)

# Filter to 2019 or later (COVID-era)
df_covid = df[df['year'] >= 2019].copy()
print("Rows after filtering to year >= 2019:", len(df_covid))

# If too few rows, we can consider >=2018 or include NaT after inspection, but start with 2019+
# Quick sanity prints
print("Earliest year after filter:", df_covid['year'].min(), "Latest year:", df_covid['year'].max())

# 1) Publications by year (2019+)
year_counts = df_covid['year'].value_counts().sort_index()
print("\nPublications by year (2019+):")
print(year_counts)

plt.figure(figsize=(8,4))
year_counts.plot(kind='bar')
plt.title('Publications by Year (2019+)')
plt.xlabel('Year')
plt.ylabel('Number of papers')
plt.tight_layout()
plt.savefig("outputs/publications_by_year_2019plus.png")
plt.close()

# 2) Top journals (2019+)
if 'journal' in df_covid.columns:
    top_journals = df_covid['journal'].fillna('Unknown').value_counts().nlargest(20)
    print("\nTop 10 journals (2019+):")
    print(top_journals.head(10))

    plt.figure(figsize=(10,6))
    top_journals.plot(kind='barh')
    plt.gca().invert_yaxis()
    plt.title('Top Journals (2019+)')
    plt.tight_layout()
    plt.savefig("outputs/top_journals_2019plus.png")
    plt.close()
else:
    print("\nNo 'journal' column found in dataframe.")

# 3) Top words in titles (2019+)
titles_text = " ".join(df_covid['title'].dropna().astype(str).str.lower())
words = re.findall(r'\b[a-z]{3,}\b', titles_text)
stopwords = set(['the','and','for','from','with','that','this','are','was','were','have','has','had','not','but','use','using','covid','covid19','covid-19','coronavirus','sars','2019'])
words = [w for w in words if w not in stopwords]
freq = Counter(words)
common_words = freq.most_common(30)
print("\nTop title words (2019+, top 20):")
print(common_words[:20])

if common_words:
    words_list, counts = zip(*common_words[:20])
    plt.figure(figsize=(8,6))
    plt.barh(words_list[::-1], counts[::-1])
    plt.title("Top words in titles (2019+)")
    plt.tight_layout()
    plt.savefig("outputs/top_title_words_2019plus.png")
    plt.close()

# 4) Word cloud
if titles_text.strip():
    wc = WordCloud(width=800, height=400, max_words=150).generate(titles_text)
    plt.figure(figsize=(12,6))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig("outputs/wordcloud_titles_2019plus.png")
    plt.close()
    print("\nSaved 2019+ wordcloud to outputs/wordcloud_titles_2019plus.png")
else:
    print("\nNo title text to create word cloud.")

print("\nSaved 2019+ plots to outputs/:")
print("- publications_by_year_2019plus.png")
print("- top_journals_2019plus.png")
print("- top_title_words_2019plus.png")
print("- wordcloud_titles_2019plus.png")
