#!/usr/bin/env python3
"""
Quick focused test for Task Manager Agent.
Tests core features without overwhelming the response generation.
"""

import asyncio
from agentbeats.utils.agents import send_message_to_agent

AGENT_URL = "http://localhost:8002"

async def quick_test():
    """Quick test of core task manager features."""

    print("🚀 Quick Task Manager Test")
    print("=" * 60)

    tests = [
        # Create 2 tasks
        ("Create task 1", "Create a high priority task to deploy the app"),
        ("Create task 2", "Add a low priority task to write tests"),

        # Update one task
        ("Update task", "Mark task 1 as completed"),

        # Get statistics (simpler than listing all)
        ("Statistics", "Give me task statistics"),
    ]

    for name, query in tests:
        print(f"\n📋 {name}")
        print(f"📤 {query}")
        try:
            response = await send_message_to_agent(AGENT_URL, query, timeout=60.0)
            print(f"✅ {response[:200]}..." if len(response) > 200 else f"✅ {response}")
            await asyncio.sleep(2)
        except Exception as e:
            print(f"❌ Error: {e}")

    print("\n" + "=" * 60)
    print("✅ Test complete!")

if __name__ == "__main__":
    asyncio.run(quick_test())
