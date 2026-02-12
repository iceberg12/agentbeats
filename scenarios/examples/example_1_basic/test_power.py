#!/usr/bin/env python3
"""Test the new power function"""

import asyncio
from agentbeats.utils.agents import send_message_to_agent

async def main():
    queries = [
        "What is 2 to the power of 10?",
        "Add 5 to the resutl"
    ]

    for query in queries:
        print(f"\n📤 {query}")
        response = await send_message_to_agent("http://localhost:8001", query, timeout=30.0)
        print(f"✅ {response}")

if __name__ == "__main__":
    asyncio.run(main())
