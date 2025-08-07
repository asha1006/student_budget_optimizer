import pandas as pd
import random
from datetime import datetime, timedelta

def generate_student_budget_data(months=24, output_path="data/budget_data.csv"):
    start_date = datetime(2023, 1, 1)
    records = []

    for i in range(months):
        month = (start_date + timedelta(days=30 * i)).strftime("%Y-%m")
        income = random.randint(10000, 20000)
        rent = random.randint(4000, 7000)
        food = random.randint(2000, 4000)
        transport = random.randint(500, 1500)
        entertainment = random.randint(800, 2500)
        others = random.randint(300, 1000)

        records.append({
            "Month": month,
            "Income": income,
            "Rent": rent,
            "Food": food,
            "Transport": transport,
            "Entertainment": entertainment,
            "Others": others
        })

    df = pd.DataFrame(records)
    df.to_csv(output_path, index=False)
    print(f"✅ Generated dataset saved to: {output_path}")

# Run script if executed directly
if __name__ == "__main__":
    generate_student_budget_data()
