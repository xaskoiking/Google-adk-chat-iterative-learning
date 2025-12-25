import google.adk.agents.llm_agent as llm_agent
import inspect

# Inspect Agent class
agent_class = llm_agent.Agent
print(f"Agent methods: {[m[0] for m in inspect.getmembers(agent_class, predicate=inspect.isfunction)]}")

# Check __init__ arguments
print(f"Agent __init__ signature: {inspect.signature(agent_class.__init__)}")
