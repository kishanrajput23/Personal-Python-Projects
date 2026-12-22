# Data Visualization of PUBG Dataset 📊

A Jupyter notebook that explores a dataset of PUBG player statistics and visualises it with charts.

**Notebook:** [`Data_Visualization_of_PUBG_Dataset.ipynb`](Data_Visualization_of_PUBG_Dataset.ipynb). GitHub shows the notebook with all its charts, so you can browse the results without running anything.

## 📌 What you'll learn
- Loading a CSV file with **pandas**
- Exploring data (`head()`, `describe()`, value counts)
- Plotting with **matplotlib** and **seaborn**

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (installs `pandas`, `matplotlib`, `seaborn` and Jupyter `notebook`)

## 📌 How to run
```bash
cd "Data Visualization of PUBG Dataset"
pip install -r requirements.txt
jupyter notebook Data_Visualization_of_PUBG_Dataset.ipynb
```

## 📌 Dataset
The dataset isn't included in this repository. The notebook was made in Google Colab and loads it from:
```python
data = pd.read_csv("/content/pubg - Dr. Darshan Ingle.csv")
```
To run it yourself, download a PUBG player-statistics CSV (for example from [Kaggle](https://www.kaggle.com/search?q=pubg)), put it next to the notebook and change the path in that cell. Column names may differ between datasets.

## 📌 Ideas to extend
- Find which features are most related to winning (correlation heatmap)
- Compare solo, duo and squad matches
