import sys
import os
import json
import argparse

# Ensure src is in path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from orchestrator.agent import AgentOrchestrator

def main():
    parser = argparse.ArgumentParser(description="MSME Autopilot - Small Business Brain")
    parser.add_argument("--transactions", default="data/sample_transactions.csv", help="Path to transactions CSV")
    parser.add_argument("--pos", default="data/sample_data.csv", help="Path to POS data source")
    parser.add_argument("--output", default="output.json", help="Path to save output JSON")
    
    args = parser.parse_args()
    
    print("Initializing MSME Autopilot...")
    agent = AgentOrchestrator()
    
    try:
        result = agent.run_pipeline(args.transactions, args.pos)
        
        # Save to file
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
            
        print(f"\nSuccess! Output saved to {args.output}")
        print("\n--- Advisor Recommendations ---")
        for action in result['advisor_actions']:
            print(f"- [{action['score']}] {action['action']} (Confidence: {action['confidence']})")
            
    except Exception as e:
        print(f"Error running pipeline: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
