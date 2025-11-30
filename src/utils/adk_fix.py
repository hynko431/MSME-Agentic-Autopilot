from google.adk.tools import FunctionTool

def function_tool_call(self, *args, **kwargs):
    return self.func(*args, **kwargs)

FunctionTool.__call__ = function_tool_call
print("Applied FunctionTool.__call__ monkey patch.")
