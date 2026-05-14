import pandas as pd
import os
from datetime import datetime

DATA_FILE = "food_waste_data.csv"
STUDENT_DATA_FILE = "student_attendance.csv"
FEEDBACK_FILE = "student_feedback.csv"
MONTHLY_FEEDBACK_FILE = "monthly_feedback.csv"

def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    else:
        return pd.DataFrame(columns=["Date", "Meal_Type", "Food_Item", "Consumption", "Waste_Level", "Wasted_Items", "Notes"])

def save_data(date, meal_type, food_item, consumption, waste_level, wasted_items, notes):
    df = load_data()
    new_data = pd.DataFrame([{
        "Date": date,
        "Meal_Type": meal_type,
        "Food_Item": food_item,
        "Consumption": consumption,
        "Waste_Level": waste_level,
        "Wasted_Items": wasted_items,
        "Notes": notes
    }])
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)
    return True

def load_student_data():
    if os.path.exists(STUDENT_DATA_FILE):
        return pd.read_csv(STUDENT_DATA_FILE)
    else:
        return pd.DataFrame(columns=["Date", "Meal_Type", "Total_Students", "Present_Students"])

def save_student_data(date, meal_type, total_students, present_students):
    df = load_student_data()
    # Check if entry already exists to update it, or just append. Let's append for log history, but maybe replace acts better for corrections.
    # For simplicity, let's just append new entries.
    new_data = pd.DataFrame([{
        "Date": date,
        "Meal_Type": meal_type,
        "Total_Students": total_students,
        "Present_Students": present_students
    }])
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(STUDENT_DATA_FILE, index=False)
    return True

def load_feedback_data():
    if os.path.exists(FEEDBACK_FILE):
        return pd.read_csv(FEEDBACK_FILE)
    else:
        return pd.DataFrame(columns=["Date", "Student_Year", "Mobile_Number", "Favorite_Food", "Suggestions"])

def save_feedback_data(date, student_year, mobile_number, favorite_food, suggestions):
    df = load_feedback_data()
    new_data = pd.DataFrame([{
        "Date": date,
        "Student_Year": student_year,
        "Mobile_Number": mobile_number,
        "Favorite_Food": favorite_food,
        "Suggestions": suggestions
    }])
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(FEEDBACK_FILE, index=False)
    return True

def load_monthly_feedback_data():
    if os.path.exists(MONTHLY_FEEDBACK_FILE):
        return pd.read_csv(MONTHLY_FEEDBACK_FILE)
    else:
        return pd.DataFrame(columns=["Date", "Phone", "Rating", "Comment"])

def save_monthly_feedback(date, phone, rating, comment):
    df = load_monthly_feedback_data()
    new_data = pd.DataFrame([{
        "Date": date,
        "Phone": phone,
        "Rating": rating,
        "Comment": comment
    }])
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(MONTHLY_FEEDBACK_FILE, index=False)
    return True

def get_insights():
    df = load_data()
    if df.empty:
        return None, None
    
    # Simple insights
    most_consumed = df[df['Consumption'] == 'High']['Food_Item'].mode()
    most_wasted = df[df['Waste_Level'] == 'High']['Wasted_Items'].mode() # Looking at specific items if possible OR just food item
    
    # If Wasted_Items is used for specific breakdown, great. If not, maybe use Food_Item where waste is high.
    # Let's fallback to Food_Item for broad analysis if Wasted_Items implies details.
    
    high_waste_foods = df[df['Waste_Level'] == 'High']['Food_Item'].value_counts()
    
    return most_consumed, high_waste_foods

def get_all_food_names():
    df = load_data()
    if df.empty:
        return []
    return df['Food_Item'].unique().tolist()

def get_food_stats(food_name):
    df = load_data()
    if df.empty:
        return None
    
    food_df = df[df['Food_Item'].str.lower() == food_name.lower()]
    
    if food_df.empty:
        return None
    
    total_served = len(food_df)
    waste_counts = food_df['Waste_Level'].value_counts()
    high_waste = waste_counts.get('High', 0)
    medium_waste = waste_counts.get('Medium', 0)
    low_waste = waste_counts.get('Low', 0)
    none_waste = waste_counts.get('None', 0)
    
    waste_percent = ((high_waste + medium_waste) / total_served) * 100
    
    most_common_consumption = food_df['Consumption'].mode()[0] if not food_df['Consumption'].empty else "Unknown"
    
    return {
        "total_served": total_served,
        "high_waste": high_waste,
        "waste_percent": round(waste_percent, 1),
        "consumption_trend": most_common_consumption,
        "notes": food_df['Notes'].dropna().unique().tolist()
    }

def get_daily_waste_stats(df):
    """
    Aggregates waste stats by date.
    """
    if df.empty:
        return pd.DataFrame()
        
    # Create a copy to avoid SettingWithCopyWarning
    df = df.copy()
    
    # Map waste levels to numeric scores for aggregation
    waste_map = {'High': 3, 'Medium': 2, 'Low': 1, 'None': 0}
    df['Waste_Score'] = df['Waste_Level'].map(waste_map)
    
    stats = df.groupby('Date').agg({
        'Waste_Score': 'sum',
        'Food_Item': 'count' # Count of items served that day
    }).reset_index()
    
    return stats

def load_student_registry(registry_file='student_registry.csv'):
    """Load student registry CSV and return a DataFrame with key fields."""
    if os.path.exists(registry_file):
        df = pd.read_csv(registry_file, dtype=str)
        # Normalize column names
        expected_cols = ['Student_ID', 'Name', 'Mobile_Number']
        for col in expected_cols:
            if col not in df.columns:
                df[col] = ''
        return df[['Student_ID', 'Name', 'Mobile_Number']]
    else:
        return pd.DataFrame(columns=['Student_ID', 'Name', 'Mobile_Number'])
