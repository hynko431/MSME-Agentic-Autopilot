import csv
import json
from datetime import datetime
from typing import List, Dict, Any

def ingest_transactions(source: str) -> List[Dict[str, Any]]:
    """
    Ingests transactions from a CSV file or API source (simulated).
    Normalizes data into a standard list of transaction objects.
    
    Args:
        source: Path to CSV file or API endpoint string.
        
    Returns:
        List of normalized transaction dictionaries.
    """
    transactions = []
    try:
        # Simulate API or read CSV
        if source.endswith('.csv'):
            with open(source, mode='r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    # Normalize fields
                    normalized_tx = {
                        "id": row.get("Transaction ID", row.get("id")),
                        "date": row.get("Date", row.get("date")),
                        "description": row.get("Description", row.get("description")),
                        "amount": float(row.get("Amount", row.get("amount", 0))),
                        "category": row.get("Category", row.get("category", "Uncategorized")),
                        "type": row.get("Type", row.get("type", "expense")) # income or expense
                    }
                    transactions.append(normalized_tx)
        else:
            # Placeholder for API integration
            print(f"Simulating API ingestion from {source}")
            pass
            
    except Exception as e:
        print(f"Error ingesting transactions: {e}")
        return []

    return transactions

def ingest_pos(source: str) -> Dict[str, Any]:
    """
    Ingests POS data (sales history and inventory snapshot).
    
    Args:
        source: Path to CSV file or API endpoint.
        
    Returns:
        Dictionary containing 'sales_history' and 'inventory_snapshot'.
    """
    sales_history = []
    inventory_snapshot = []
    
    try:
        if source.endswith('.csv'):
            # Assuming source is a directory or we have specific files for sales/inventory
            # For MVP simplicity, let's assume source is a prefix or we handle single file for now
            # or we expect two files: source_sales.csv and source_inventory.csv
            
            sales_file = source.replace('.csv', '_sales.csv')
            inventory_file = source.replace('.csv', '_inventory.csv')
            
            # Read Sales
            try:
                with open(sales_file, mode='r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        sales_history.append({
                            "date": row.get("Date"),
                            "sku": row.get("SKU"),
                            "quantity": int(row.get("Quantity", 0)),
                            "price": float(row.get("Price", 0))
                        })
            except FileNotFoundError:
                print(f"Sales file not found: {sales_file}")

            # Read Inventory
            try:
                with open(inventory_file, mode='r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        inventory_snapshot.append({
                            "sku": row.get("SKU"),
                            "name": row.get("Name"),
                            "current_stock": int(row.get("Current Stock", 0)),
                            "reorder_point": int(row.get("Reorder Point", 0)),
                            "cost": float(row.get("Cost", 0))
                        })
            except FileNotFoundError:
                print(f"Inventory file not found: {inventory_file}")
                
        else:
            print(f"Simulating POS API ingestion from {source}")

    except Exception as e:
        print(f"Error ingesting POS data: {e}")
        return {"sales_history": [], "inventory_snapshot": []}

    return {
        "sales_history": sales_history,
        "inventory_snapshot": inventory_snapshot
    }
