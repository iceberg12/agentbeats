# Example 1: Basic Calculator Agent

This example demonstrates the simplest way to create an AgentBeats agent.

## What This Example Shows

- Creating a basic `BeatsAgent` instance
- Defining custom tools using the `@agent.tool()` decorator
- Loading an agent card configuration from a TOML file
- Running the agent server

## Files

- `agent_card.toml`: Configuration file defining the agent's identity and capabilities
- `basic_agent.py`: Python code implementing the agent with calculator tools
- `test_agent.py`: Script to test the agent by sending requests

## How to Run

1. Make sure you're in the agentbeats virtual environment:
   ```bash
   source venv/bin/activate  # From the agentbeats root directory
   ```

2. Set up your OpenAI API key (required):
   ```bash
   export OPENAI_API_KEY="your-openai-api-key-here"
   ```

3. Start the agent:
   ```bash
   cd examples/example_1_basic
   python basic_agent.py
   ```

4. In another terminal, test the agent:
   ```bash
   python test_agent.py
   ```

## What You'll Learn

- How to structure a basic agent
- How to define tools that the agent can use
- How agent cards work
- How to run and test an agent locally
