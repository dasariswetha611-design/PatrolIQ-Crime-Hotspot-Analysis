# PatrolIQ: Crime Hotspot Analysis Using Unsupervised Machine Learning

## Project Overview

PatrolIQ is a machine learning and data analytics project that analyzes crime incidents in Chicago to identify crime hotspots and uncover spatial and temporal crime patterns.

The project applies data preprocessing, exploratory data analysis (EDA), clustering algorithms, dimensionality reduction techniques, and experiment tracking to support data-driven decision-making for public safety operations.

---

## Objectives

* Analyze historical crime data from Chicago.
* Identify crime hotspots using clustering algorithms.
* Compare the performance of multiple clustering techniques.
* Visualize crime patterns using dimensionality reduction methods.
* Track machine learning experiments using MLflow.
* Build a foundation for an interactive crime analytics dashboard.

---

## Dataset

### Source

Chicago Crime Dataset (Public Safety Data Portal)

### Note

The original dataset contains approximately 500,000 crime records and exceeds GitHub's recommended file size limits.

For this reason, the full raw dataset is **not included in this repository**.

Users can download the dataset directly from the Chicago Open Data Portal and place it in the project directory before running the notebook.

---

## Technologies Used

* Python
* Jupyter Notebook
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* MLflow
* Streamlit

---

## Project Workflow

### Data Collection

Crime data was collected from publicly available Chicago crime records.

### Data Cleaning

* Removed duplicates
* Handled missing values
* Converted date fields
* Filtered invalid geographic coordinates

### Feature Engineering

Created additional features including:

* Hour
* Day of Week
* Month
* Crime Severity Score

### Exploratory Data Analysis

The project explores:

* Crime frequency by category
* Monthly crime trends
* Hourly crime distributions
* Arrest statistics
* Geographic crime patterns

### Clustering Algorithms

#### KMeans

* Silhouette Score: 0.395
* Davies-Bouldin Index: 0.841

#### DBSCAN

* Silhouette Score: 0.377
* Davies-Bouldin Index: 0.397

#### Hierarchical Clustering

* Silhouette Score: 0.332
* Davies-Bouldin Index: 0.866

### Clustering Comparison

| Algorithm    | Silhouette Score | Davies-Bouldin Index |
| ------------ | ---------------- | -------------------- |
| KMeans       | 0.395            | 0.841                |
| DBSCAN       | 0.377            | 0.397                |
| Hierarchical | 0.332            | 0.866                |

---

## Dimensionality Reduction

### PCA

Results:

* PC1 Explained Variance: 44.45%
* PC2 Explained Variance: 11.49%
* Total Variance Explained: 55.95%

### t-SNE

t-SNE was used to visualize high-dimensional crime data in two dimensions and reveal hidden data structures.

---

## MLflow Experiment Tracking

MLflow was used to track:

* Model parameters
* Clustering metrics
* Experiment comparisons

Tracked Experiments:

* KMeans
* DBSCAN
* Hierarchical Clustering

---

## Key Findings

* Theft was the most common crime category.
* Crime incidents showed strong temporal patterns.
* Geographic analysis revealed distinct crime hotspots.
* KMeans achieved the best overall cluster separation.
* DBSCAN produced the most compact clusters and effectively identified dense hotspot regions.
* PCA retained 55.95% of dataset variance using two principal components.

---

## Project Structure

```text
PatrolIQ/
│
├── PatrolIQ.ipynb
├── README.md
├── app.py
├── requirements.txt
│
├── data/
│   └── chicago_crime_sample.csv
│
└── screenshots/
```

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Jupyter Notebook

```bash
jupyter notebook
```

### Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

## Future Improvements

* Real-time crime monitoring
* Interactive GIS mapping
* Crime prediction models
* Cloud deployment
* Advanced dashboard analytics

---

## Conclusion

This project demonstrates how unsupervised machine learning techniques can be used to identify crime hotspots, uncover hidden patterns, and support data-driven public safety strategies.
