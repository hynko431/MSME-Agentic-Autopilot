from google.adk.agents import LlmAgent
from google.adk.models import Gemini
# from utils.mock_model import MockModel
from tools.adk_wrappers import ingest_transactions_tool, persist_data_tool

# Initialize model
model = Gemini(model="models/gemini-2.5-flash")

from google.adk.tools import FunctionTool as tool
from modules.forecasting import forecast_cashflow

from typing import List, Dict, Any

@tool
def forecast_cashflow_tool(transactions: List[Dict[str, Any]], horizon_weeks: int = 4) -> Dict[str, Any]:
    """Generates a cashflow forecast.
    
    Args:
        transactions: List of transaction dictionaries.
        horizon_weeks: Number of weeks to forecast.
        
    Returns:
        Dictionary containing the forecast.
    """
    return forecast_cashflow(transactions, horizon_weeks)

forecasting_agent = LlmAgent(
    name="ForecastingAgent",
    model=model,
    tools=[ingest_transactions_tool, persist_data_tool, forecast_cashflow_tool]
)
