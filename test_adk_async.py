import asyncio
import os
import sys
sys.path.append(os.path.join(os.getcwd(), 'src'))

from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.models.llm_request import types
from google.adk.agents import LlmAgent
from utils.mock_model import MockModel

# Mock Agent
model = MockModel()
agent = LlmAgent(name="TestAgent", model=model, tools=[])

async def main():
    session_service = InMemorySessionService()
    runner = Runner(agent=agent, session_service=session_service, app_name="TestApp")
    
    session_id = "test_session"
    await session_service.create_session(app_name="TestApp", user_id="test_user", session_id=session_id)
    
    message = types.Content(role="user", parts=[types.Part(text="Hello")])
    
    print("Running async...")
    async for event in runner.run_async(user_id="test_user", session_id=session_id, new_message=message):
        print(f"Event: {event}")

if __name__ == "__main__":
    asyncio.run(main())
