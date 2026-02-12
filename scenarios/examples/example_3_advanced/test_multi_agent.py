#!/usr/bin/env python3
"""
Test script for the advanced multi-agent system.
Tests Agent-to-Agent (A2A) communication.
"""

import asyncio
import sys
import warnings
import httpx
from a2a.client import A2AClient, A2ACardResolver
from a2a.types import MessageSendParams, SendStreamingMessageRequest, Message, Part, TextPart, Role
from uuid import uuid4

# Suppress the deprecation warning for A2AClient
warnings.filterwarnings('ignore', category=DeprecationWarning)

RESEARCHER_URL = "http://localhost:8003"
WRITER_URL = "http://localhost:8004"
ORCHESTRATOR_URL = "http://localhost:8005"

async def send_message(url: str, message: str) -> str:
    """Send message with extended timeout."""
    httpx_client = httpx.AsyncClient(
        timeout=httpx.Timeout(connect=10.0, read=180.0, write=10.0, pool=10.0)
    )

    try:
        resolver = A2ACardResolver(httpx_client=httpx_client, base_url=url)
        card = await resolver.get_agent_card()
        if not card:
            return "ERROR: Could not get agent card"

        client = A2AClient(httpx_client=httpx_client, agent_card=card)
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
        return f"ERROR: {type(e).__name__}"
    finally:
        await httpx_client.aclose()

async def check_agents_online():
    """Check if all agents are running."""
    print("🔍 Checking agent status...")

    agents = [
        ("Research Agent", RESEARCHER_URL),
        ("Writer Agent", WRITER_URL),
        ("Orchestrator Agent", ORCHESTRATOR_URL)
    ]

    all_online = True
    for name, url in agents:
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{url}/.well-known/agent-card.json")
                if response.status_code == 200:
                    print(f"  ✅ {name} is online")
                else:
                    print(f"  ❌ {name} returned status {response.status_code}")
                    all_online = False
        except:
            print(f"  ❌ {name} is offline")
            all_online = False

    return all_online

async def test_individual_agents():
    """Test each agent individually."""
    print("\n" + "=" * 70)
    print("Testing Individual Agents")
    print("=" * 70)

    # Test Research Agent
    print("\n📋 Testing Research Agent")
    print("📤 Query: Research Python programming")
    response = await send_message(RESEARCHER_URL, "Research information about Python programming")
    if not response.startswith("ERROR"):
        print(f"✅ Success (response: {len(response)} chars)")
    else:
        print(f"❌ {response}")

    await asyncio.sleep(2)

    # Test Writer Agent
    print("\n📋 Testing Writer Agent")
    print("📤 Query: Write a short article about Python")
    response = await send_message(WRITER_URL, "Write a short article about Python programming")
    if not response.startswith("ERROR"):
        print(f"✅ Success (response: {len(response)} chars)")
    else:
        print(f"❌ {response}")

async def test_orchestration():
    """Test the orchestrator's multi-agent coordination."""
    print("\n" + "=" * 70)
    print("Testing Multi-Agent Orchestration (A2A Communication)")
    print("=" * 70)

    topic = "Python programming"

    print(f"\n📋 Create research article about: {topic}")
    print(f"📤 Sending to Orchestrator...")
    print("   (Orchestrator will call Research Agent → Writer Agent)")

    response = await send_message(ORCHESTRATOR_URL, f"Create a research article about {topic}")

    if not response.startswith("ERROR"):
        # Truncate long response
        if len(response) > 500:
            print(f"✅ Success! Article created ({len(response)} chars)")
            print(f"\n📄 Preview:\n{response[:500]}...\n")
        else:
            print(f"✅ Success!\n{response}")
    else:
        print(f"❌ {response}")

async def main():
    """Main test function."""
    print("🧪 Testing Advanced Multi-Agent System")
    print("=" * 70)

    # Check if agents are online
    if not await check_agents_online():
        print("\n❌ Not all agents are online!")
        print("   Please make sure all three agents are running:")
        print("   - Terminal 1: python researcher_agent.py")
        print("   - Terminal 2: python writer_agent.py")
        print("   - Terminal 3: python orchestrator_agent.py")
        sys.exit(1)

    # Test individual agents
    await test_individual_agents()

    # Test orchestration (A2A communication)
    await test_orchestration()

    print("\n" + "=" * 70)
    print("✅ All tests completed!")
    print("\n💡 What was demonstrated:")
    print("   • Three independent agents running")
    print("   • Agent-to-Agent (A2A) communication")
    print("   • Orchestrator coordinating Research + Writer agents")
    print("   • Multi-agent workflow automation")
    print("=" * 70)

if __name__ == "__main__":
    asyncio.run(main())
