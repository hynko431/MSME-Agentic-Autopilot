import sys
import os
import argparse
import logging

# Set Google API Key
os.environ["GOOGLE_API_KEY"] = "AIzaSyCvg6DkP3rVSF7VYmI3MQjXsZ8_GrKijHE"

# Ensure src is in path
sys.path.append(os.path.join(os.getcwd(), 'src'))

import utils.adk_fix # Apply monkey patch

from orchestrator.adk_orchestrator import ADKOrchestrator

def main():
    parser = argparse.ArgumentParser(description="MSME Autopilot (ADK Version)")
    parser.add_argument("--transactions", default="data/sample_transactions.csv", help="Path to transactions CSV")
    parser.add_argument("--pos", default="data/sample_data.csv", help="Path to POS data source")
    
    args = parser.parse_args()
    
    print("Initializing MSME Autopilot (ADK Powered)...")
    orch = ADKOrchestrator()
    
    try:
        result = orch.run_pipeline(args.transactions, args.pos)
        print("\nADK Pipeline Finished Successfully.")
        print(f"Run ID: {result['run_id']}")
        # Print some results
        print("\n--- Advisor Recommendations (ADK) ---")
        # Assuming result['advisor'] is the list of recommendations
        print(result['advisor'])
            
    except Exception as e:
        print(f"Error running ADK pipeline: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
