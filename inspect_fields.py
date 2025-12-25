from google.adk.agents.llm_agent import Agent
import json

# Create a sample agent to see fields
a = Agent(name="test", model="gemini-1.5-flash", instruction="hello")
print(f"Agent fields: {a.__dict__.keys()}")
print(f"Tool field content: {getattr(a, 'tools', 'None')}")
