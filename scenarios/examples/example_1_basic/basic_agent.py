#!/usr/bin/env python3
"""
Example 1: Basic AgentBeats Agent
==================================
This is a simple calculator agent that demonstrates:
- Creating a basic agent
- Adding custom tools
- Loading an agent card
- Running the agent server
"""

import agentbeats as ab
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Create the agent instance with required parameters
agent = ab.BeatsAgent(
    name="Calculator Agent",
    agent_host="0.0.0.0",
    agent_port=8001,
    model_type="openai",  # or "openrouter"
    model_name=os.getenv("MODEL_NAME", "gpt-4o-mini")
)

@agent.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together.

    Args:
        a: First number
        b: Second number

    Returns:
        The sum of a and b
    """
    return a + b

@agent.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a.

    Args:
        a: First number
        b: Second number to subtract

    Returns:
        The difference (a - b)
    """
    return a - b

@agent.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        The product of a and b
    """
    return a * b

@agent.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b.

    Args:
        a: Numerator
        b: Denominator (cannot be zero)

    Returns:
        The quotient (a / b)
    """
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

@agent.tool()
def power(base: float, exponent: float) -> float:
    """Raise a number to a power.

    Args:
        base: The base number
        exponent: The power to raise to

    Returns:
        base raised to the power of exponent
    """
    return base ** exponent

if __name__ == "__main__":
    # Load the agent card configuration
    agent.load_agent_card("agent_card.toml")

    # Start the agent server
    print("🚀 Starting Calculator Agent on http://localhost:8001")
    print("📝 Try asking: 'What is 5 + 3?' or 'Calculate 12 * 7'")
    agent.run()
