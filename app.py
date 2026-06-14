import streamlit as st
import pandas as pd

st.title("PatrolIQ Crime Analysis Dashboard")

df = pd.read_csv("data/chicago_crime_processed.csv")

st.write("Dataset Shape:", df.shape)

st.subheader("Sample Data")
st.dataframe(df.head())

st.subheader("Top Crime Types")
st.bar_chart(df['primary_type'].value_counts().head(10))