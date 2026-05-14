import pandas as pd
import random
from datetime import datetime, timedelta
import os

# Constants
MEAL_TYPES = ["Breakfast", "Lunch", "Dinner", "Snacks"]
FOOD_ITEMS = {
    "Breakfast": ["Idli", "Dosa", "Pongal", "Upma", "Bread Omelette"],
    "Lunch": ["Rice & Sambar", "Curd Rice", "Lemon Rice", "Vegetable Biryani", "Full Meals"],
    "Dinner": ["Chapati", "Dosa", "Fried Rice", "Parotta", "Noodles"],
    "Snacks": ["Bajji", "Samosa", "Tea/Coffee", "Biscuits"]
}
CONSUMPTION_LEVELS = ["Low", "Medium", "High"]
WASTE_LEVELS = ["None", "Low", "Medium", "High"]

def generate_data(num_days=365, entries_per_day=3):
    data = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=num_days)
    
    current_date = start_date
    while current_date <= end_date:
        # Generate 3-4 meals for the day
        daily_meals = random.sample(MEAL_TYPES, k=random.randint(2, 4))
        
        for meal in daily_meals:
            food = random.choice(FOOD_ITEMS[meal])
            
            # Simple correlation: widely liked foods might have higher consumption
            if food in ["Vegetable Biryani", "Parotta", "Dosa"]:
                consumption = random.choices(CONSUMPTION_LEVELS, weights=[10, 40, 50])[0]
                waste = random.choices(WASTE_LEVELS, weights=[50, 30, 15, 5])[0]
            elif food in ["Upma", "Lemon Rice"]:
                consumption = random.choices(CONSUMPTION_LEVELS, weights=[40, 40, 20])[0]
                waste = random.choices(WASTE_LEVELS, weights=[10, 30, 40, 20])[0]
            else:
                consumption = random.choice(CONSUMPTION_LEVELS)
                waste = random.choices(WASTE_LEVELS, weights=[30, 40, 20, 10])[0]
            
            wasted_item = ""
            if waste in ["Medium", "High"]:
                wasted_item = food # mostly the main item itself
            
            # Notes
            notes = ""
            if waste == "High":
                notes = random.choice(["Too spicy", "Overcooked", "Students didn't like it", "Too much quantity prepared"])
            
            data.append({
                "Date": current_date.strftime("%Y-%m-%d"),
                "Meal_Type": meal,
                "Food_Item": food,
                "Consumption": consumption,
                "Waste_Level": waste,
                "Wasted_Items": wasted_item,
                "Notes": notes
            })
        
        current_date += timedelta(days=1)
        
    return pd.DataFrame(data)

def save_to_csv(df):
    file_path = "food_waste_data.csv"
    # Overwrite or append? Let's overwrite for clean sample data
    df.to_csv(file_path, index=False)
    print(f"[SUCCESS] Generated {len(df)} sample entries and saved to {file_path}")

if __name__ == "__main__":
    df = generate_data()
    save_to_csv(df)
