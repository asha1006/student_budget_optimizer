import pandas as pd
import plotly.express as px

def plot_expenses(data_path):
    df = pd.read_csv(data_path)
    df['TotalExpense'] = df[['Rent', 'Food', 'Transport', 'Entertainment', 'Others']].sum(axis=1)
    fig = px.line(df, x='Month', y='TotalExpense', title='Monthly Total Expenses')
    return fig

def plot_category_breakdown(data_path):
    df = pd.read_csv(data_path)
    latest = df.iloc[-1]
    categories = ['Rent', 'Food', 'Transport', 'Entertainment', 'Others']
    values = [latest[cat] for cat in categories]
    fig = px.pie(values=values, names=categories, title='Last Month Expense Breakdown')
    return fig
