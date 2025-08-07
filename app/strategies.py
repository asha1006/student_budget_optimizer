def get_savings_suggestions(df):
    suggestions = []
    avg_entertainment = df['Entertainment'].mean()
    latest_entertainment = df['Entertainment'].iloc[-1]
    if latest_entertainment > avg_entertainment:
        suggestions.append("🎮 Try reducing entertainment expenses this month.")

    avg_food = df['Food'].mean()
    if df['Food'].iloc[-1] > avg_food:
        suggestions.append("🍽️ Consider cooking at home to save on food bills.")

    total_income = df['Income'].iloc[-1]
    total_expense = df[['Rent', 'Food', 'Transport', 'Entertainment', 'Others']].iloc[-1].sum()
    savings = total_income - total_expense

    if savings < 2000:
        suggestions.append("💰 Aim to save at least ₹2000 per month.")

    if not suggestions:
        suggestions.append("✅ You're managing your budget well. Keep it up!")
    
    return suggestions 


