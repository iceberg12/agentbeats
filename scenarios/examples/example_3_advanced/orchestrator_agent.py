#!/usr/bin/env python3
"""
Orchestrator Agent - Coordinates Research and Writer agents
This demonstrates Agent-to-Agent (A2A) communication in AgentBeats
"""

import agentbeats as ab
from typing import Dict
import os
from dotenv import load_dotenv
from agentbeats.utils.agents import send_message_to_agent

# Load environment variables from .env file
load_dotenv()

agent = ab.BeatsAgent(
    name="Orchestrator Agent",
    agent_host="0.0.0.0",
    agent_port=8005,
    model_type="openai",
    model_name=os.getenv("MODEL_NAME", "gpt-4o-mini")
)

# URLs for other agents
RESEARCHER_URL = "http://localhost:8003"
WRITER_URL = "http://localhost:8004"

@agent.tool()
async def create_research_article(topic: str) -> Dict:
    """Create a complete research article by coordinating the researcher and writer agents.

    This tool demonstrates A2A (Agent-to-Agent) communication by:
    1. Calling the Research Agent to gather information
    2. Calling the Writer Agent to create an article from the research
    3. Returning the final product

    Args:
        topic: The topic to research and write about

    Returns:
        Dictionary containing the complete article and metadata
    """
    try:
        # Step 1: Call Research Agent using proper A2A protocol
        print(f"📞 Orchestrator calling Research Agent for: {topic}")

        research_response = await send_message_to_agent(
            RESEARCHER_URL,
            f"Research information about {topic}",
            timeout=60.0
        )

        print(f"✅ Research completed: {len(research_response)} chars")

        # Step 2: Call Writer Agent with the research findings
        print(f"📞 Orchestrator calling Writer Agent")

        writer_response = await send_message_to_agent(
            WRITER_URL,
            f"Write an article about {topic}. Here is the research: {research_response}",
            timeout=60.0
        )

        print(f"✅ Article completed: {len(writer_response)} chars")

        # Step 3: Return combined results
        return {
            "success": True,
            "topic": topic,
            "research": research_response[:500] + "..." if len(research_response) > 500 else research_response,
            "article": writer_response,
            "workflow": "Orchestrator → Research Agent → Writer Agent → User"
        }

    except Exception as e:
        error_msg = f"Orchestration failed: {type(e).__name__}: {str(e)[:200]}"
        print(f"❌ {error_msg}")
        return {
            "success": False,
            "error": error_msg
        }

@agent.tool()
def get_agent_status() -> Dict:
    """Check the status of all agents in the system.

    Returns:
        Status information for all agents
    """
    import httpx

    agents_status = {}
    agents = [
        ("Research Agent", RESEARCHER_URL),
        ("Writer Agent", WRITER_URL),
        ("Orchestrator Agent", "http://localhost:8005")
    ]

    for name, url in agents:
        try:
            response = httpx.get(f"{url}/.well-known/agent-card.json", timeout=5.0)
            agents_status[name] = {
                "status": "online" if response.status_code == 200 else "error",
                "url": url
            }
        except:
            agents_status[name] = {
                "status": "offline",
                "url": url
            }

    return {
        "agents": agents_status,
        "system_status": "operational" if all(
            a["status"] == "online" for a in agents_status.values()
        ) else "degraded"
    }

if __name__ == "__main__":
    agent.load_agent_card("orchestrator_card.toml")
    print("🎭 Starting Orchestrator Agent on http://localhost:8005")
    print("📡 This agent coordinates the Research and Writer agents")
    agent.run()
