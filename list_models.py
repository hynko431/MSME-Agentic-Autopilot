from google import genai
import os

# Set API Key
os.environ["GOOGLE_API_KEY"] = "AIzaSyCvg6DkP3rVSF7VYmI3MQjXsZ8_GrKijHE"

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

print("Listing models...")
try:
    for m in client.models.list():
        if "gemini" in m.name:
            print(f"Name: {m.name}")
except Exception as e:
    print(f"Error listing models: {e}")
