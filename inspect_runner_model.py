from google.adk import Runner
from google.adk.models import BaseLlm
import inspect

print("Runner methods:")
for name, func in inspect.getmembers(Runner, predicate=inspect.isfunction):
    if not name.startswith("_"):
        print(f"- {name}")

print("\nBaseLlm methods:")
for name, func in inspect.getmembers(BaseLlm, predicate=inspect.isfunction):
    if not name.startswith("_"):
        print(f"- {name}")
