import streamlit as st
import pandas as pd

st.set_page_config(page_title="News Sentiment Dashboard", layout="wide")
st.title(" Real-Time News Sentiment Dashboard")

# Load predictions CSV
df = pd.read_csv(r"C:\Users\gayat\OneDrive\Documents\BigData\predictions_live.csv")

# Metrics
st.metric("Total Headlines", len(df))
st.metric("Positive", (df["Sentiment"]=="Positive").sum())
st.metric("Negative", (df["Sentiment"]=="Negative").sum())

# Latest Headlines
st.subheader("Latest Headlines")
st.dataframe(df[["text","Sentiment","probability"]])

# Sentiment Distribution chart
st.subheader("Sentiment Distribution")
st.bar_chart(df["Sentiment"].value_counts())
