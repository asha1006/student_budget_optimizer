import pandas as pd
from sklearn.linear_model import LinearRegression

def predict_next_month_expense(data_path):
    df = pd.read_csv(data_path)
    df['TotalExpense'] = df[['Rent', 'Food', 'Transport', 'Entertainment', 'Others']].sum(axis=1)
    df['MonthIndex'] = range(len(df))

    model = LinearRegression()
    model.fit(df[['MonthIndex']], df['TotalExpense'])

    next_month_index = df['MonthIndex'].iloc[-1] + 1
    prediction = model.predict([[next_month_index]])
    
    return round(prediction[0], 2)
