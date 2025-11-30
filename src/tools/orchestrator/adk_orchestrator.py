import logging
from datetime import datetime
from google.adk import Agent

# Import sub-agents
from agents.forecasting_agent import forecasting_agent
from agents.inventory_agent import inventory_agent
from agents.marketing_agent import marketing_agent
from agents.advisor_agent import advisor_agent

# Import tools for the orchestrator itself if needed
from tools.adk_wrappers import persist_data_tool

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ADKOrchestrator:
    def __init__(self):
        self.run_id = datetime.now().strftime("%Y%m%d%H%M%S")
        
        # Define the Master Agent that coordinates others
        # In ADK, agents can call other agents if they are exposed as tools or via orchestration logic.
        # For this MVP, we'll manually chain them in a workflow function, 
        # or define a Master Agent that has the other agents as tools.
        
        # Let's try the manual workflow approach for explicit control first, 
        # as it mimics the previous orchestrator but uses ADK agents.
        pass

    def run_pipeline(self, transaction_source: str, pos_source: str):
        logger.info(f"Starting ADK Run ID: {self.run_id}")
        
        # 1. Forecasting
        logger.info("Running Forecasting Agent...")
        # In a real ADK run, we'd pass a prompt. Here we simulate the "input" via context or direct tool usage.
        # Since our agents are defined with instructions, we "run" them.
        # Assuming agent.run(input_string) or similar.
        
        # Note: The current simple Agent definition in our files assumes we can just call them.
        # We might need to pass the specific inputs in the prompt.
        
        forecast_result = forecasting_agent.run(
            f"Ingest transactions from '{transaction_source}' and generate a 4-week cashflow forecast."
        )
        
        # 2. Inventory
        logger.info("Running Inventory Agent...")
        inventory_result = inventory_agent.run(
            f"Ingest POS data from '{pos_source}' and compute inventory alerts."
        )
        
        # 3. Marketing
        logger.info("Running Marketing Agent...")
        marketing_result = marketing_agent.run(
            "Generate a campaign for a Retail Store to Clear Summer Stock for Loyal Customers."
        )
        
        # 4. Advisor
        logger.info("Running Advisor Agent...")
        # We need to pass the outputs of previous agents. 
        # Ideally, agents share memory, but here we pass explicitly.
        advisor_result = advisor_agent.run(
            f"Analyze this cashflow forecast: {forecast_result} and these inventory alerts: {inventory_result} to provide recommendations."
        )
        
        # 5. Output
        output = {
            "run_id": self.run_id,
            "forecast": forecast_result,
            "inventory": inventory_result,
            "marketing": marketing_result,
            "advisor": advisor_result
        }
        
        persist_data_tool(f"adk_run_{self.run_id}", output)
        logger.info("ADK Pipeline completed.")
        return output

if __name__ == "__main__":
    orch = ADKOrchestrator()
    # We need dummy files or real files
    orch.run_pipeline("data/sample_transactions.csv", "data/sample_data.csv")
