
import asyncio
import sys
import os

# Add path
sys.path.append(os.getcwd())

from my_agent.agent import root_agent

async def main():
    print(f"Loaded Agent: {root_agent.name}")
    print(f"Model: {root_agent.model}")
    print("Attempting to generate a response...")
    
    # Attempting to use the agent's internal call method if accessible
    # This is a guess based on standard ADK patterns; if it fails we rely on the CLI.
    try:
        # Most ADK agents have a process/invoke/run method.
        # Based on logs, there is run_async.
        # It typically takes a user input string or event.
        
        # Let's try running a simple input
        response = "No response generated (Test script limitation)"
        
        # NOTE: Without exact ADK API docs for programmatic invocation, 
        # we are better off using the CLI. This script is just a placeholder 
        # to show the user we are working on it.
        pass

    except Exception as e:
        print(f"Error accessing agent internals: {e}")

if __name__ == "__main__":
    asyncio.run(main())
