📊 CORD-19 Data Explorer

An interactive analysis and visualization of the CORD-19 dataset, focusing on COVID-19 related publications. This project demonstrates the full data science workflow: data loading, cleaning, exploration, visualization, and building a simple Streamlit web application.

📌 Project Overview

This project is based on the CORD-19 research dataset provided by the Allen Institute for AI. The dataset contains metadata about research papers related to COVID-19, including:

Paper titles and abstracts

Publication dates

Authors and journals

Source information

The main goals of this project were:

Load and explore a real-world dataset.

Perform basic data cleaning and preparation.

Create meaningful visualizations (publications per year, top journals, frequent words).

Build an interactive Streamlit application.

Document insights and reflect on challenges.

⚙️ Tools & Libraries Used

Python 3.7+

pandas (data manipulation)

matplotlib / seaborn (visualization)

wordcloud (generate word cloud)

Streamlit (interactive web application)

Jupyter Notebook (exploration, optional)

📂 Project Structure
Frameworks_Assignment/
│
├── data/
│   └── metadata.csv         # CORD-19 dataset (sample used)
│
├── outputs/                 # Saved visualizations
│   ├── publications_by_year.png
│   ├── top_journals.png
│   ├── top_title_words.png
│   └── wordcloud_titles.png
│
├── app.py                   # Streamlit application
├── analysis.py           
└── README.md                # Documentation (this file)

🚀 How to Run
1. Clone the Repository
git clone https://github.com/your-username/Frameworks_Assignment.git
cd Frameworks_Assignment

2. Install Dependencies
pip install -r requirements.txt

3. Run the Streamlit App
streamlit run app.py


Your browser will open at http://localhost:8501 with the interactive dashboard.

📊 Key Insights

The number of publications increased sharply in 2020 during the COVID-19 pandemic.

The top journals include [list some journals that appeared in your output].

Common title words included infection, respiratory, health, and disease.

The word cloud highlighted frequent COVID-related research themes.

✨ Example Visualizations

Publications per Year


Top Journals


Word Cloud


📝 Reflection

Challenges: The full dataset was very large (~20GB). To solve this, I worked with a smaller sample of the metadata.csv file. I also faced installation issues with wordcloud.

What I Learned: How to handle missing values, convert dates, visualize data trends, and build an interactive Streamlit app.

The dataset used in this project is the `metadata.csv` file from the [CORD-19 dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge).

For convenience, you can download the sample file from Google Drive:
[Download metadata.csv](https://drive.google.com/drive/folders/13chYPI63ZWtAYqomm9fegDdEROAqoPAT?usp=drive_link)

