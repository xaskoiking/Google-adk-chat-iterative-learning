import sys
import os

# Add current directory to path
sys.path.append(os.getcwd())

try:
    from my_agent.agent import root_agent
    print("SUCCESS: Agent imported successfully.")
    print(f"Agent Name: {root_agent.name}")
    print(f"Agent Model: {root_agent.model}")
except Exception as e:
    print(f"FAILURE: Could not import agent. Error: {e}")
