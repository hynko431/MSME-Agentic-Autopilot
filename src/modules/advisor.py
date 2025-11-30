from typing import List, Dict, Any

def advisor_recommendations(cashflow_forecast: Dict[str, Any], inventory_alerts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Generates prioritized business recommendations based on other modules' outputs.
    
    Args:
        cashflow_forecast: Output from forecast_cashflow.
        inventory_alerts: Output from compute_inventory_alerts.
        
    Returns:
        List of prioritized actions.
    """
    actions = []
    
    # 1. Check Cashflow Health
    # If forecast shows negative trend or low balance
    latest_forecast = cashflow_forecast.get('amounts', [])
    if latest_forecast and latest_forecast[-1] < 0:
        actions.append({
            "action": "Reduce Expenses / Boost Sales",
            "score": 0.9,
            "confidence": 0.8,
            "reason": "Projected cashflow is negative in the coming weeks.",
            "estimated_effort": "High"
        })
        
    # 2. Check Inventory Risks
    for alert in inventory_alerts:
        if alert['stockout_risk'] > 0.8:
            actions.append({
                "action": f"Reorder {alert['name']} (SKU: {alert['sku']})",
                "score": 0.95, # Higher priority
                "confidence": 0.9,
                "reason": alert['reason'],
                "estimated_effort": "Low" # Just placing an order
            })
        elif alert['stockout_risk'] > 0.5:
            actions.append({
                "action": f"Plan Reorder for {alert['name']}",
                "score": 0.6,
                "confidence": 0.7,
                "reason": "Stock is getting low.",
                "estimated_effort": "Low"
            })
            
    # 3. General Marketing Recommendation
    # If no high urgency issues, suggest growth
    if not any(a['score'] > 0.8 for a in actions):
        actions.append({
            "action": "Run a Marketing Campaign",
            "score": 0.5,
            "confidence": 0.6,
            "reason": "Business is stable. Good time to drive growth.",
            "estimated_effort": "Medium"
        })
        
    # Sort by score descending
    actions.sort(key=lambda x: x['score'], reverse=True)
    
    return actions

def simulate_scenario(base_state: Dict[str, Any], changes: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simulates a scenario (e.g., increase sales by 10%).
    MVP: Very simple multiplier.
    """
    # Placeholder for simulation logic
    return {
        "projected_revenue": "Calculated revenue...",
        "impact": "Positive"
    }
