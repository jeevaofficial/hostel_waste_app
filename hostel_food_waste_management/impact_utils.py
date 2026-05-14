import pandas as pd

# Constants (Impact Estimates)
# Average cost per meal in INR
COST_PER_MEAL = 40 
# kg C02 emissions per kg of food waste (approximate average)
CO2_PER_KG = 0.5 
# Average weight of a meal in kg
WEIGHT_PER_MEAL_KG = 0.4

def calculate_financial_loss(waste_level, consumption_level):
    """
    Estimates financial loss based on waste level.
    Scale: 
    - High Waste: ~30% loss
    - Medium Waste: ~15% loss
    - Low Waste: ~5% loss
    THIS IS A HEURISTIC.
    """
    if waste_level == 'High':
        return COST_PER_MEAL * 0.30
    elif waste_level == 'Medium':
        return COST_PER_MEAL * 0.15
    elif waste_level == 'Low':
        return COST_PER_MEAL * 0.05
    return 0

def calculate_meals_lost(waste_kg):
    """
    Calculates how many full meals could have been served with the wasted food.
    """
    return waste_kg / WEIGHT_PER_MEAL_KG

def calculate_co2_impact(waste_kg):
    """
    Calculates C02 footprint in kg.
    """
    return waste_kg * CO2_PER_KG

def estimate_waste_weight(waste_level, consumption_level):
    """
    Estimates the weight of wasted food in kg based on qualitative levels.
    Assuming a base preparation for ~100 people (just as a baseline unit).
    """
    base_prep_kg = 40 # 100 people * 0.4kg
    
    if waste_level == 'High':
        return base_prep_kg * 0.25 # 10kg
    elif waste_level == 'Medium':
        return base_prep_kg * 0.10 # 4kg
    elif waste_level == 'Low':
        return base_prep_kg * 0.02 # 0.8kg
    return 0

def get_smart_suggestions(df, day_of_week=None, meal_type=None, food_item=None):
    """
    Analyzes historical data to provide preparation suggestions.
    """
    if df.empty:
        return None

    # Filter data
    mask = pd.Series([True] * len(df))
    if meal_type:
        mask = mask & (df['Meal_Type'] == meal_type)
    if food_item:
        mask = mask & (df['Food_Item'].str.contains(food_item, case=False, na=False))
        
    filtered_df = df[mask]
    
    if filtered_df.empty:
        return None
        
    # Analyze waste trends
    high_waste_count = len(filtered_df[filtered_df['Waste_Level'] == 'High'])
    total_count = len(filtered_df)
    
    if total_count == 0:
        return None
        
    waste_pct = (high_waste_count / total_count) * 100
    
    suggestion = {
        'total_times_served': total_count,
        'high_waste_pct': waste_pct,
        'recommendation': ""
    }
    
    if waste_pct > 30:
        suggestion['recommendation'] = f"⚠️ High waste detected in {waste_pct:.0f}% of past records. Suggest REDUCING preparation quantity by 15-20%."
    elif waste_pct < 10 and total_count > 3:
        suggestion['recommendation'] = "✅ Minimal waste history. Standard preparation quantity is effective."
    else:
        suggestion['recommendation'] = "ℹ️ Moderate waste history. Monitor consumption closely."
        
    return suggestion
