from google.adk.tools import FunctionTool
import inspect

def my_func(): pass
t = FunctionTool(my_func)

print("FunctionTool instance attributes:")
print(dir(t))
