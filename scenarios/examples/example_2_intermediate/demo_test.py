#!/usr/bin/env python3
"""
Quick demo of the Task Manager Agent's key features.
"""

import asyncio
from agentbeats.utils.agents import send_message_to_agent

AGENT_URL = "http://localhost:8002"

async def demo():
    """Demo the task manager's key features."""

    print("🎯 Task Manager Agent Demo")
    print("=" * 60)

    tests = [
        "Create a high priority task to deploy the new feature",
        "Create a medium priority task to write unit tests",
        "Show me all my tasks",
        "Mark task 1 as completed",
        "Show me my task statistics",
    ]

    for i, query in enumerate(tests, 1):
        print(f"\n[{i}/{len(tests)}] {query}")
        try:
            response = await send_message_to_agent(AGENT_URL, query, timeout=60.0)
            print(f"✅ {response}\n")
            await asyncio.sleep(2)  # Longer delay
        except Exception as e:
            print(f"❌ Error: {e}\n")

    print("=" * 60)
    print("Demo complete!")

if __name__ == "__main__":
    asyncio.run(demo())
