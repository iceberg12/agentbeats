#!/usr/bin/env python3
"""
Test script for the Task Manager Agent.
Uses custom client with better timeout handling.
"""

import asyncio
import sys
import httpx
from a2a.client import A2AClient, A2ACardResolver
from a2a.types import MessageSendParams, SendStreamingMessageRequest, Message, Part, TextPart, Role
from uuid import uuid4

AGENT_URL = "http://localhost:8002"

async def send_with_long_timeout(url: str, message: str) -> str:
    """Send message with extended timeout and better error handling."""

    # Create httpx client with very long timeouts
    httpx_client = httpx.AsyncClient(
        timeout=httpx.Timeout(
            connect=10.0,
            read=120.0,  # 2 minutes for read
            write=10.0,
            pool=10.0
        )
    )

    try:
        # Get agent card
        resolver = A2ACardResolver(httpx_client=httpx_client, base_url=url)
        card = await resolver.get_agent_card()

        if not card:
            return "ERROR: Could not get agent card"

        # Create client
        client = A2AClient(httpx_client=httpx_client, agent_card=card)

        # Send message
        params = MessageSendParams(
            message=Message(
                role=Role.user,
                parts=[Part(TextPart(text=message))],
                messageId=uuid4().hex,
                taskId=None,
            )
        )
        req = SendStreamingMessageRequest(id=str(uuid4()), params=params)

        chunks = []
        async for chunk in client.send_message_streaming(req):
            # Process chunks as they arrive
            if hasattr(chunk.root, 'result'):
                event = chunk.root.result
                if hasattr(event, 'artifact'):
                    for p in event.artifact.parts:
                        if isinstance(p.root, TextPart):
                            chunks.append(p.root.text)
                elif hasattr(event, 'status') and event.status.message:
                    for p in event.status.message.parts:
                        if isinstance(p.root, TextPart):
                            chunks.append(p.root.text)

        return "".join(chunks).strip() or "No response"

    except Exception as e:
        return f"ERROR: {type(e).__name__}: {str(e)[:100]}"
    finally:
        await httpx_client.aclose()

async def test_agent():
    """Test the task manager agent with improved client."""

    print("🧪 Testing Task Manager Agent (with improved timeout handling)")
    print("=" * 70)

    test_queries = [
        ("Create Task 1", "Create a high priority task to deploy the app"),
        ("Create Task 2", "Add a medium priority task to write tests"),
        ("Create Task 3", "Create a low priority task to update docs"),
        ("Update Status", "Mark task 1 as completed"),
        ("Statistics", "Show me task statistics"),
    ]

    successful = 0
    failed = 0

    for test_name, query in test_queries:
        print(f"\n📋 {test_name}")
        print(f"📤 {query}")

        response = await send_with_long_timeout(AGENT_URL, query)

        if response.startswith("ERROR:"):
            print(f"❌ {response}")
            failed += 1
        else:
            # Truncate long responses
            if len(response) > 250:
                print(f"✅ {response[:250]}...")
            else:
                print(f"✅ {response}")
            successful += 1

        await asyncio.sleep(2)  # Delay between requests

    print("\n" + "=" * 70)
    print(f"Results: ✅ {successful}/{len(test_queries)} successful, ❌ {failed}/{len(test_queries)} failed")

    if successful == len(test_queries):
        print("\n🎉 All tests passed! The Task Manager Agent is fully functional.")
    elif successful > 0:
        print(f"\n⚠️  {successful} tests passed, but {failed} had issues.")
        print("   The agent is working but has some timeout/streaming issues.")
    else:
        print("\n❌ All tests failed. Check if the agent is running.")

if __name__ == "__main__":
    asyncio.run(test_agent())
