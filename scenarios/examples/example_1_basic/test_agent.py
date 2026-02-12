#!/usr/bin/env python3
"""
Comprehensive test script for the Calculator Agent.
Tests all calculator operations including the new power function.
"""

import asyncio
import sys
from agentbeats.utils.agents import send_message_to_agent

AGENT_URL = "http://localhost:8001"

async def test_agent():
    """Send test queries to the calculator agent."""

    print("🧪 Testing Calculator Agent...")
    print("=" * 60)

    # Test queries for all operations
    test_queries = [
        # Basic arithmetic
        ("Addition", "What is 5 + 3?"),
        ("Multiplication", "Calculate 12 * 7"),
        ("Division", "Divide 100 by 4"),
        ("Subtraction", "What is 50 - 18?"),

        # Power operations
        ("Power (exponential)", "What is 2 to the power of 10?"),
        ("Power (natural)", "Calculate 5 raised to the 3rd power"),
        ("Power (squared)", "What's 10 squared?"),

        # Context/memory test
        ("Context test", "Add 5 to the result"),
    ]

    try:
        for test_name, query in test_queries:
            print(f"\n📋 Test: {test_name}")
            print(f"📤 Query: {query}")

            # Send request to the agent using A2A SDK
            response = await send_message_to_agent(AGENT_URL, query, timeout=30.0)
            print(f"✅ Response: {response}")

            await asyncio.sleep(0.5)  # Small delay between requests

    except ConnectionError:
        print("\n❌ Could not connect to agent!")
        print("   Make sure the agent is running: python basic_agent.py")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

    print("\n" + "=" * 60)
    print("✅ All tests completed!")
    print("\n💡 Note: The context test shows if the agent remembers")
    print("   previous calculations in the conversation.")

if __name__ == "__main__":
    asyncio.run(test_agent())
