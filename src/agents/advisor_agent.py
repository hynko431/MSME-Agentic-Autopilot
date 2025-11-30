from google.adk.agents import LlmAgent
from google.adk.models import Gemini
# from utils.mock_model import MockModel
from google.adk.tools import FunctionTool as tool
from modules.advisor import advisor_recommendations
from typing import List, Dict, Any

# Initialize model
model = Gemini(model="models/gemini-2.5-flash")

@tool
def advisor_recommendations_tool(cashflow_forecast: Dict[str, Any], inventory_alerts: List[Dict[str, Any]]) -> List[str]:
    """Generates prioritized recommendations.
    
    Args:
        cashflow_forecast: A dictionary containing cashflow forecast data.
        inventory_alerts: A list of dictionaries representing inventory alerts.
        
    Returns:
        A list of recommendation strings.
    """
    return advisor_recommendations(cashflow_forecast, inventory_alerts)

advisor_agent = LlmAgent(
    name="AdvisorAgent",
    model=model,
    tools=[advisor_recommendations_tool]
)
