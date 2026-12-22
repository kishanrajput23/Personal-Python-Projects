# YouTube Trending Video Analysis 📈

A Jupyter notebook that analyses YouTube's trending videos in the US: which categories trend most, how views, likes and comments relate, which words appear most in titles, and more.

**Notebook:** [`youtube_trending_videos_analysis.ipynb`](youtube_trending_videos_analysis.ipynb). GitHub shows the notebook with all its charts, so you can browse the results without running anything.

## 📌 What you'll learn
- Data cleaning and exploration with **pandas** and **numpy**
- Charts with **matplotlib** and **seaborn** (histograms, bar charts, correlation heatmaps)
- Word clouds with **wordcloud**
- Reading a JSON file to map category IDs to names

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `pandas`, `numpy`, `matplotlib`, `seaborn`, `wordcloud` and Jupyter `notebook`)

## 📌 Dataset
The data isn't included in this repository. Download the **Trending YouTube Video Statistics** dataset from [Kaggle](https://www.kaggle.com/datasets/datasnaek/youtube-new). The notebook uses two files from it:
- `USvideos.csv`
- `US_category_id.json`

The notebook was made on Kaggle and reads them from `../input/`. Put the two files in a folder named `input` **next to** this project folder, or change the paths in the notebook's first cells (e.g. to `"USvideos.csv"` if they're in the same folder).

## 📌 How to run
```bash
cd "YouTube Trending Video Analysis"
pip install -r requirements.txt
jupyter notebook youtube_trending_videos_analysis.ipynb
```
Run the cells from top to bottom.

## 📌 Ideas to extend
- Compare trending videos across countries (the dataset includes several)
- Predict views from likes and comments with a simple regression model
