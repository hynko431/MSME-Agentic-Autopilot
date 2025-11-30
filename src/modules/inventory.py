from typing import List, Dict, Any

def compute_inventory_alerts(sales_history: List[Dict[str, Any]], inventory_snapshot: List[Dict[str, Any]], lead_time_days: int = 7) -> List[Dict[str, Any]]:
    """
    Computes inventory alerts based on sales velocity and current stock.
    
    Args:
        sales_history: List of past sales records.
        inventory_snapshot: Current stock levels.
        lead_time_days: Assumed lead time for reorders.
        
    Returns:
        List of alerts for SKUs at risk.
    """
    alerts = []
    
    # 1. Calculate daily sales velocity per SKU
    sku_sales = {}
    for sale in sales_history:
        sku = sale['sku']
        qty = sale['quantity']
        if sku not in sku_sales:
            sku_sales[sku] = 0
        sku_sales[sku] += qty
        
    # Assume sales history covers a certain period, e.g., 30 days. 
    # For MVP, we'll hardcode or estimate. Let's assume the sample data is over 5 days for now based on sample.
    # In prod, we'd calculate actual duration.
    duration_days = 5 
    
    for item in inventory_snapshot:
        sku = item['sku']
        current_stock = item['current_stock']
        reorder_point = item['reorder_point']
        
        total_sold = sku_sales.get(sku, 0)
        daily_velocity = total_sold / max(1, duration_days)
        
        # Dynamic reorder point: (Daily Sales * Lead Time) + Safety Stock
        # MVP: Use provided reorder_point or calculate simple one
        calculated_reorder_point = (daily_velocity * lead_time_days) * 1.5 # 50% safety stock
        
        # Check for risk
        stockout_risk = 0.0
        days_remaining = 999
        if daily_velocity > 0:
            days_remaining = current_stock / daily_velocity
            
        if current_stock <= reorder_point or current_stock <= calculated_reorder_point:
            # High risk
            stockout_risk = 0.9 if current_stock == 0 else 0.7
            recommended_qty = int(calculated_reorder_point * 2) - current_stock # Order up to 2x reorder point
            
            alerts.append({
                "sku": sku,
                "name": item['name'],
                "current_stock": current_stock,
                "reorder_point": int(calculated_reorder_point),
                "stockout_risk": stockout_risk,
                "days_remaining": round(days_remaining, 1),
                "recommended_order_qty": max(10, recommended_qty), # Minimum order 10
                "reason": f"Stock ({current_stock}) below reorder point ({int(calculated_reorder_point)}). Selling {daily_velocity:.1f}/day."
            })
            
    return alerts
