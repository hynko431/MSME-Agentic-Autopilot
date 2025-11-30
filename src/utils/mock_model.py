from google.adk.models import BaseLlm, LlmResponse
from google.adk.models.llm_request import types
from typing import Any, Optional

class MockModel(BaseLlm):
    def __init__(self, model: str = "mock-model"):
        super().__init__(model=model)

    def generate_content(
        self,
        request: Any,
        **kwargs
    ) -> LlmResponse:
        # Create a simple text response
        content = types.Content(
            role="model",
            parts=[types.Part(text="Mock response from MockModel. I have analyzed the data.")]
        )
        
        return LlmResponse(
            content=content,
            turn_complete=True
        )

    async def generate_content_async(
        self,
        request: Any, # LlmRequest
        **kwargs
    ) -> LlmResponse:
        # Create a simple text response
        content = types.Content(
            role="model",
            parts=[types.Part(text="Mock response from MockModel. I have analyzed the data.")]
        )
        
        return LlmResponse(
            content=content,
            turn_complete=True
        )
