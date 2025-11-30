import google.generativeai as genai
import os

os.environ["GOOGLE_API_KEY"] = "AIzaSyCvg6DkP3rVSF7VYmI3MQjXsZ8_GrKijHE"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

print("Listing models...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
            
    print("\nTesting generation with gemini-1.5-flash...")
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Hello")
    print(f"Response: {response.text}")
    
except Exception as e:
    print(f"Error: {e}")
