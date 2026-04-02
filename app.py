import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("💰 Smart Expense Analyzer")

# Upload file
file = st.file_uploader("Upload your expense CSV", type=["csv"])

if file:
    df = pd.read_csv(file)
else:
    df = pd.read_csv("data.csv")

# Convert Date
df['Date'] = pd.to_datetime(df['Date'])

# Show data
st.subheader("📊 Raw Data")
st.write(df)

# Total spending
total = df['Amount'].sum()
st.metric("Total Spending", f"₹{total}")

# Category-wise spending
st.subheader("📊 Spending by Category")
category = df.groupby('Category')['Amount'].sum()
st.bar_chart(category)

# Monthly trend
st.subheader("📈 Monthly Spending Trend")
df['Month'] = df['Date'].dt.to_period('M')
monthly = df.groupby('Month')['Amount'].sum()
st.line_chart(monthly)

# Highest category
top_category = category.idxmax()
st.subheader("🔝 Insights")
st.write(f"💡 You spend most on **{top_category}**")

# Average spending
avg = df['Amount'].mean()
st.write(f"💡 Average spending per transaction: ₹{avg:.2f}")

# Warning
if total > 3000:
    st.warning("⚠️ Your spending is high! Consider reducing expenses.")
    
budget = st.number_input("Set Monthly Budget", value=3000)

if total > budget:
    st.error("🚨 You exceeded your budget!")
else:
    st.success("✅ You are within budget")