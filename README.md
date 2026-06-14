# PatrolIQ: Crime Hotspot Analysis Using Unsupervised Machine Learning

## Project Overview

PatrolIQ is a data analytics and machine learning project that analyzes crime incidents in Chicago to identify crime hotspots and uncover spatial and temporal crime patterns. The project applies data preprocessing, exploratory data analysis (EDA), clustering algorithms, dimensionality reduction techniques, and experiment tracking to support data-driven decision-making for law enforcement resource allocation.

---

## Objectives

* Analyze historical crime data from Chicago.
* Identify crime hotspots using clustering algorithms.
* Compare the performance of multiple clustering techniques.
* Visualize crime patterns using dimensionality reduction methods.
* Track machine learning experiments using MLflow.
* Develop a foundation for a crime analytics dashboard.

---

## Dataset

**Source:** Chicago Crime Dataset

The dataset contains approximately 500,000 crime records with information such as:

* Crime type
* Date and time
* Geographic location (latitude and longitude)
* District and ward information
* Arrest status
* Domestic incident indicator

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

### 1. Data Collection

Crime data was collected from the Chicago Public Safety Data Portal and stored locally for analysis.

### 2. Data Cleaning

Data preprocessing included:

* Handling missing values
* Removing duplicate records
* Converting date fields to datetime format
* Filtering invalid geographic coordinates

### 3. Feature Engineering

Additional features were created, including:

* Hour of occurrence
* Day of week
* Month
* Crime severity score

### 4. Exploratory Data Analysis (EDA)

Visualizations were created to explore:

* Crime distribution by type
* Monthly crime trends
* Hourly crime patterns
* Arrest statistics
* Geographic crime distributions

### 5. Clustering Analysis

Three clustering algorithms were applied:

#### KMeans

* Number of clusters: 5
* Silhouette Score: 0.395
* Davies-Bouldin Index: 0.841

#### DBSCAN

* eps = 0.15
* min_samples = 20
* Silhouette Score: 0.377
* Davies-Bouldin Index: 0.397

#### Hierarchical Clustering

* Number of clusters: 5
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

Principal Component Analysis (PCA) reduced the dataset to two dimensions.

Results:

* PC1 Variance Explained: 44.45%
* PC2 Variance Explained: 11.49%
* Total Variance Explained: 55.95%

### t-SNE

t-SNE was used to visualize crime records in a lower-dimensional space and identify hidden structure within the data.

---

## MLflow Experiment Tracking

MLflow was used to:

* Track clustering experiments
* Log model parameters
* Record evaluation metrics
* Compare clustering performance

Tracked experiments:

* KMeans
* DBSCAN
* Hierarchical Clustering

---

## Key Findings

* Theft was identified as the most common crime category.
* Crime occurrences showed strong temporal patterns.
* Geographic analysis revealed distinct crime hotspots.
* KMeans achieved the highest Silhouette Score, indicating the best cluster separation.
* DBSCAN achieved the lowest Davies-Bouldin Index, indicating highly compact clusters.
* PCA retained 55.95% of the dataset variance in two dimensions.

---

## Project Structure

```
PatrolIQ/
│
├── PatrolIQ.ipynb
├── app.py
├── chicago_crime_raw.csv
├── mlflow.db
│
├── data/
│   └── chicago_crime_processed.csv
│
└── README.md
```

---

## Future Improvements

* Real-time crime data integration
* Interactive geospatial maps
* Predictive crime forecasting models
* Enhanced Streamlit dashboard
* Deployment to cloud platforms

---

## Conclusion

This project demonstrates how unsupervised machine learning techniques can be applied to crime analytics to identify hotspots, uncover patterns, and support evidence-based decision-making for public safety operations.
