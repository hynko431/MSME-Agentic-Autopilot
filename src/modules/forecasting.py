from typing import List, Dict, Any
from datetime import datetime, timedelta

def forecast_cashflow(transactions: List[Dict[str, Any]], horizon_weeks: int = 4) -> Dict[str, Any]:
    """
    Generates a cashflow forecast based on historical transactions.
    MVP: Uses simple weekly average of net cashflow.
    
    Args:
        transactions: List of transaction dictionaries.
        horizon_weeks: Number of weeks to forecast.
        
    Returns:
        Dictionary containing forecast time series and confidence intervals.
    """
    # 1. Aggregate weekly net cashflow
    # For MVP, let's just calculate average weekly income and expense
    total_income = 0
    total_expense = 0
    weeks_count = 1 # Avoid division by zero, assume at least 1 week of data if empty
    
    if not transactions:
        return {
            "dates": [],
            "amounts": [],
            "lower_CI": [],
            "upper_CI": [],
            "confidence_score": 0.0,
            "explanation": "No transaction history available."
        }

    # Sort by date
    sorted_tx = sorted(transactions, key=lambda x: x['date'])
    start_date = datetime.strptime(sorted_tx[0]['date'], "%Y-%m-%d")
    end_date = datetime.strptime(sorted_tx[-1]['date'], "%Y-%m-%d")
    days_diff = (end_date - start_date).days
    weeks_count = max(1, days_diff / 7)

    for tx in transactions:
        if tx['type'] == 'income':
            total_income += tx['amount']
        else:
            total_expense += tx['amount']

    avg_weekly_net = (total_income - total_expense) / weeks_count
    
    # Calculate variance/std dev for CI (simplified)
    # ... (omitted for MVP simplicity, using fixed % for CI)
    
    forecast_dates = []
    forecast_amounts = []
    lower_ci = []
    upper_ci = []
    
    current_date = end_date
    current_balance = 0 # In a real app, we'd need the actual current balance. 
                        # For MVP, we project *change* or assume 0 start.
                        # Let's assume 0 for "projected change"
    
    for i in range(horizon_weeks):
        current_date += timedelta(weeks=1)
        forecast_dates.append(current_date.strftime("%Y-%m-%d"))
        
        # Linear projection
        projected_amount = avg_weekly_net * (i + 1)
        forecast_amounts.append(projected_amount)
        
        # Simple 20% uncertainty for MVP
        uncertainty = abs(projected_amount) * 0.2
        lower_ci.append(projected_amount - uncertainty)
        upper_ci.append(projected_amount + uncertainty)

    return {
        "dates": forecast_dates,
        "amounts": forecast_amounts,
        "lower_CI": lower_ci,
        "upper_CI": upper_ci,
        "confidence_score": 0.7, # Moderate confidence for simple average
        "explanation": f"Based on average weekly net cashflow of ${avg_weekly_net:.2f} over the last {weeks_count:.1f} weeks."
    }
