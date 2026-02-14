from openai import OpenAI
from typing import List, Dict, Any, Optional
from ..config import config

class LLMClient:
    def __init__(self):
        config.validate()
        self.client = OpenAI(api_key=config.api_key, base_url=config.base_url)

    def create_completion(self, messages: List[Dict[str, Any]], tools: Optional[List[Dict[str, Any]]] = None):
        return self.client.chat.completions.create(
            model=config.model_name,
            messages=messages,
            tools=tools,
        )
