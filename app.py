import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Data Cleaning Automation", layout="wide")

st.title("Data Cleaning & Reporting Automation Dashboard")

df = pd.read_csv("data.csv")

st.subheader("Raw Data")
st.dataframe(df)

st.subheader("Missing Values")
st.write(df.isnull().sum())

df = df.drop_duplicates()

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
df["Experience"] = df["Experience"].fillna(df["Experience"].mean())

df["Department"] = df["Department"].fillna("Unknown")

st.subheader("Cleaned Data")
st.dataframe(df)

st.subheader("Department Distribution")
fig1 = px.bar(df, x="Department", title="Employees by Department")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Salary Distribution")
fig2 = px.histogram(df, x="Salary", title="Salary Distribution")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Experience vs Salary")
fig3 = px.scatter(df, x="Experience", y="Salary", color="Department")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("Automated Summary Report")

st.write("Total Employees:", len(df))
st.write("Average Salary:", round(df["Salary"].mean(), 2))
st.write("Average Age:", round(df["Age"].mean(), 2))
st.write("Most Common Department:", df["Department"].mode()[0])