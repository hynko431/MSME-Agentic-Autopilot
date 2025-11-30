import logging
from typing import Dict, Any
from datetime import datetime

# Import tools and modules
from tools.ingestion import ingest_transactions, ingest_pos
from memory.store import persist_data, load_data
from modules.forecasting import forecast_cashflow
from modules.inventory import compute_inventory_alerts
from modules.marketing import generate_marketing_campaign
from modules.advisor import advisor_recommendations

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class AgentOrchestrator:
    def __init__(self):
        self.run_id = datetime.now().strftime("%Y%m%d%H%M%S")
        
    def run_pipeline(self, transaction_source: str, pos_source: str) -> Dict[str, Any]:
        """
        Runs the full MSME Autopilot pipeline.
        """
        logger.info(f"Starting Run ID: {self.run_id}")
        
        # 1. Ingest Data
        logger.info("Ingesting data...")
        transactions = ingest_transactions(transaction_source)
        pos_data = ingest_pos(pos_source)
        sales_history = pos_data.get('sales_history', [])
        inventory_snapshot = pos_data.get('inventory_snapshot', [])
        
        # 2. Persist State (Memory)
        logger.info("Persisting state...")
        persist_data("latest_transactions", transactions)
        persist_data("latest_sales", sales_history)
        persist_data("latest_inventory", inventory_snapshot)
        
        # 3. Analyze & Forecast
        logger.info("Running analysis...")
        cashflow_forecast = forecast_cashflow(transactions)
        inventory_alerts = compute_inventory_alerts(sales_history, inventory_snapshot)
        
        # 4. Generate Recommendations & Content
        logger.info("Generating recommendations...")
        # Example inputs for marketing
        marketing_campaigns = generate_marketing_campaign(
            business_profile="Retail Store", 
            goal="Clear Summer Stock", 
            audience="Loyal Customers"
        )
        
        advisor_actions = advisor_recommendations(cashflow_forecast, inventory_alerts)
        
        # 5. Construct Output
        output = {
            "cashflow_forecast": cashflow_forecast,
            "inventory_alerts": inventory_alerts,
            "marketing_campaigns": marketing_campaigns,
            "advisor_actions": advisor_actions,
            "explanations": {
                "data_sources": ["Transactions CSV", "POS CSV"],
                "assumptions": "Linear growth for forecast, 7-day lead time for inventory."
            },
            "logs": {
                "timestamp": datetime.now().isoformat(),
                "run_id": self.run_id,
                "status": "SUCCESS"
            }
        }
        
        # Persist the run output
        persist_data(f"run_output_{self.run_id}", output)
        
        logger.info("Pipeline completed successfully.")
        return output

if __name__ == "__main__":
    # Simple test run
    agent = AgentOrchestrator()
    result = agent.run_pipeline("data/sample_transactions.csv", "data/sample_data.csv")
    print(result)
