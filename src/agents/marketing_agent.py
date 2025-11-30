from google.adk.agents import LlmAgent
from google.adk.models import Gemini
# from utils.mock_model import MockModel
from google.adk.tools import FunctionTool as tool
from modules.marketing import generate_marketing_campaign

# Initialize model
model = Gemini(model="models/gemini-2.5-flash")

@tool
def generate_campaign_tool(profile: str, goal: str, audience: str) -> list:
    """Generates marketing campaign variants."""
    return generate_marketing_campaign(profile, goal, audience)

marketing_agent = LlmAgent(
    name="MarketingAgent",
    model=model,
    tools=[generate_campaign_tool]
)
