import argparse
import sys
from .llm.client import LLMClient
from .tools.system import ReadTool, WriteTool, BashTool
from .agent import Agent

def main():
    """
    Entry point for the Vibe Analyst CLI.
    This structure is designed to be decoupled, allowing for future integrations
    such as a VS Code extension or other IDE plugins.
    """
    parser = argparse.ArgumentParser(description="Vibe Analyst: Combining static analysis with vibe coding.")
    parser.add_argument("-p", "--prompt", required=True, help="The prompt to send to the assistant")
    args = parser.parse_args()

    try:
        # Initialize components
        llm_client = LLMClient()
        tools = [ReadTool(), WriteTool(), BashTool()]
        agent = Agent(llm_client, tools)

        # Run agent loop
        agent.run(args.prompt)
    except KeyboardInterrupt:
        print("\nExiting...", file=sys.stderr)
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
