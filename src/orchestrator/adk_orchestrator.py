import logging
from datetime import datetime
from google.adk.agents import LlmAgent
from google.adk import Runner
from google.adk.sessions import InMemorySessionService, Session
from google.adk.models.llm_request import types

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
        self.session_service = InMemorySessionService()

    def run_agent(self, agent, prompt):
        runner = Runner(agent=agent, session_service=self.session_service, app_name="MSME_Autopilot")
        results = []
        # Simple iteration to execute. In real usage, we'd parse events.
        # We assume the last event or accumulated text is the result.
        # For MVP, we just run it and assume the agent tools did the work 
        # or the model output is the result.
        # Create session explicitly
        session_id = f"sess_{self.run_id}"
        try:
            self.session_service.create_session_sync(app_name="MSME_Autopilot", user_id="mvp_user", session_id=session_id)
        except Exception as e:
            logger.warning(f"Session creation failed (might exist): {e}")

        try:
            message = types.Content(role="user", parts=[types.Part(text=prompt)])
            for event in runner.run(user_id="mvp_user", session_id=session_id, new_message=message):
                # We can inspect event types here. 
                # For now, let's just collect string representation or check for text.
                # Assuming event has some text content or we just rely on side-effects (tools).
                # But we need the output for the next step.
                # Let's assume event objects have a 'text' attribute or similar if it's a response.
                if hasattr(event, 'text') and event.text:
                    results.append(event.text)
                elif hasattr(event, 'content') and event.content:
                    results.append(str(event.content))
        except Exception as e:
            logger.error(f"Error running agent {agent.name}: {e}")
            return f"Error: {e}"
            
        return "\n".join(results) if results else "Task Completed."

    def run_pipeline(self, transaction_source: str, pos_source: str):
        logger.info(f"Starting ADK Run ID: {self.run_id}")
        
        # 1. Forecasting
        logger.info("Running Forecasting Agent...")
        forecast_prompt = """
        You are a Forecasting Agent. Your goal is to analyze transaction history and predict future cashflow.
        1. Retrieve transaction data using `ingest_transactions_tool` or load from memory.
        2. Use `forecast_cashflow_tool` to generate a forecast.
        3. Persist the forecast using `persist_data_tool`.
        4. Return the forecast summary.
        
        Input: Ingest transactions from '{}' and generate a 4-week cashflow forecast.
        """.format(transaction_source)
        
        forecast_result = self.run_agent(forecasting_agent, forecast_prompt)
        
        # 2. Inventory
        logger.info("Running Inventory Agent...")
        inventory_prompt = """
        You are an Inventory Agent. Your goal is to monitor stock levels and generate alerts.
        1. Retrieve POS data using `ingest_pos_tool`.
        2. Compute alerts using `compute_inventory_alerts_tool`.
        3. Persist alerts using `persist_data_tool`.
        4. Return the list of alerts.
        
        Input: Ingest POS data from '{}' and compute inventory alerts.
        """.format(pos_source)
        
        inventory_result = self.run_agent(inventory_agent, inventory_prompt)
        
        # 3. Marketing
        logger.info("Running Marketing Agent...")
        marketing_prompt = """
        You are a Marketing Agent. Your goal is to create compelling marketing content.
        1. Receive business profile, goal, and audience.
        2. Use `generate_campaign_tool` to create campaign variants.
        3. Return the variants.
        
        Input: Generate a campaign for a Retail Store to Clear Summer Stock for Loyal Customers.
        """
        marketing_result = self.run_agent(marketing_agent, marketing_prompt)
        
        # 4. Advisor
        logger.info("Running Advisor Agent...")
        advisor_prompt = """
        You are an Advisor Agent. Your goal is to provide actionable business advice.
        1. Analyze cashflow forecast and inventory alerts.
        2. Use `advisor_recommendations_tool` to generate prioritized actions.
        3. Return the recommendations.
        
        Input: Analyze this cashflow forecast: {} and these inventory alerts: {} to provide recommendations.
        """.format(forecast_result, inventory_result)
        
        advisor_result = self.run_agent(advisor_agent, advisor_prompt)
        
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
    orch.run_pipeline("data/sample_transactions.csv", "data/sample_data.csv")
