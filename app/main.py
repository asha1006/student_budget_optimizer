import streamlit as st
import pandas as pd
from budget_predictor import predict_next_month_expense
from visualizer import plot_expenses, plot_category_breakdown
from strategies import get_savings_suggestions

DATA_PATH = "data/budget_data.csv"

st.set_page_config(page_title="Smart Budget Optimizer", layout="wide")
st.title("📊 Smart Budget Optimizer for Students")

df = pd.read_csv(DATA_PATH)

st.subheader("📅 Budget Data")
st.dataframe(df.tail(10))  # Show last 10 records

st.subheader("🔮 Predicted Next Month's Expense")
predicted_expense = predict_next_month_expense(DATA_PATH)
st.metric("Estimated Total Expense", f"₹ {predicted_expense}")

st.subheader("📈 Expense Trends")
st.plotly_chart(plot_expenses(DATA_PATH), use_container_width=True)

st.subheader("📊 Latest Month Category Breakdown")
st.plotly_chart(plot_category_breakdown(DATA_PATH), use_container_width=True)

st.subheader("💡 Smart Savings Suggestions")
suggestions = get_savings_suggestions(df)
for tip in suggestions:
    st.info(tip)
