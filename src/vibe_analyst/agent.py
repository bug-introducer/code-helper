import json
import sys
from typing import List, Dict, Any
from .llm.client import LLMClient
from .tools.base import Tool

class Agent:
    def __init__(self, llm_client: LLMClient, tools: List[Tool]):
        self.llm_client = llm_client
        self.tools = {tool.name: tool for tool in tools}
        self.messages = []

    def get_openai_tools(self) -> List[Dict[str, Any]]:
        return [tool.to_openai_tool() for tool in self.tools.values()]

    def run(self, query: str):
        self.messages.append({"role": "user", "content": query})
        
        while True:
            try:
                response = self.llm_client.create_completion(
                    messages=self.messages,
                    tools=self.get_openai_tools()
                )
            except Exception as e:
                print(f"Error during LLM call: {e}", file=sys.stderr)
                break

            if not response.choices:
                break
                
            response_message = response.choices[0].message
            self.messages.append(response_message)
            
            if not response_message.tool_calls:
                if response_message.content:
                    print(response_message.content)
                break
                
            for tool_call in response_message.tool_calls:
                tool_name = tool_call.function.name
                tool_args = json.loads(tool_call.function.arguments)
                
                if tool_name in self.tools:
                    result = self.tools[tool_name].execute(**tool_args)
                else:
                    result = f"Error: Tool '{tool_name}' not found"
                
                self.messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                })
