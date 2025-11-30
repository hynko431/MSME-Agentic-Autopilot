from google.adk.agents import LlmAgent
from google.adk.models import Gemini
# from utils.mock_model import MockModel
from google.adk.tools import FunctionTool as tool
from tools.adk_wrappers import ingest_pos_tool, persist_data_tool
from modules.inventory import compute_inventory_alerts
from typing import List, Dict, Any

# Initialize model
model = Gemini(model="models/gemini-2.5-flash")

@tool
def compute_inventory_alerts_tool(sales_history: List[Dict[str, Any]], inventory_snapshot: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Computes inventory alerts.
    
    Args:
        sales_history: List of sales records.
        inventory_snapshot: List of current inventory items.
        
    Returns:
        List of alert dictionaries.
    """
    return compute_inventory_alerts(sales_history, inventory_snapshot)

inventory_agent = LlmAgent(
    name="InventoryAgent",
    model=model,
    tools=[ingest_pos_tool, persist_data_tool, compute_inventory_alerts_tool]
)
