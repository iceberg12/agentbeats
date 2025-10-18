#!/usr/bin/env python3
"""
Research Agent - Gathers information on topics
"""

import agentbeats as ab
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

agent = ab.BeatsAgent(
    name="Research Agent",
    agent_host="0.0.0.0",
    agent_port=8003,
    model_type="openai",  # or "openrouter"
    model_name=os.getenv("MODEL_NAME", "gpt-4o-mini")
)

# Simulated knowledge base
KNOWLEDGE_BASE = {
    "python": {
        "description": "Python is a high-level, interpreted programming language known for its simplicity and readability.",
        "key_points": [
            "Created by Guido van Rossum in 1991",
            "Emphasizes code readability with significant whitespace",
            "Supports multiple programming paradigms",
            "Has a comprehensive standard library",
            "Widely used in data science, web development, and automation"
        ],
        "statistics": "Used by over 8 million developers worldwide"
    },
    "renewable energy": {
        "description": "Renewable energy comes from sources that are naturally replenished on a human timescale.",
        "key_points": [
            "Includes solar, wind, hydroelectric, and geothermal power",
            "Reduces greenhouse gas emissions",
            "Decreases dependence on fossil fuels",
            "Creates jobs in the green energy sector",
            "Costs have decreased significantly in recent years"
        ],
        "statistics": "Renewable energy accounted for 29% of global electricity in 2023"
    },
    "artificial intelligence": {
        "description": "Artificial Intelligence (AI) is the simulation of human intelligence processes by machines.",
        "key_points": [
            "Includes machine learning, deep learning, and neural networks",
            "Applications in healthcare, finance, transportation, and more",
            "Can automate complex tasks and provide insights from large datasets",
            "Raises important ethical and societal questions",
            "Rapid advancement in recent years with transformer models"
        ],
        "statistics": "AI market expected to reach $1.8 trillion by 2030"
    },
    "climate change": {
        "description": "Climate change refers to long-term shifts in global temperatures and weather patterns.",
        "key_points": [
            "Primarily driven by human activities and greenhouse gas emissions",
            "Effects include rising temperatures, sea level rise, and extreme weather",
            "Requires global cooperation to address",
            "Paris Agreement aims to limit warming to 1.5°C",
            "Renewable energy and carbon capture are key solutions"
        ],
        "statistics": "Global temperatures have risen 1.1°C since pre-industrial times"
    }
}

@agent.tool()
def research_topic(topic: str) -> dict:
    """Research a topic and provide comprehensive information.

    Args:
        topic: The topic to research

    Returns:
        Dictionary containing research findings
    """
    # Search for matching topic in knowledge base
    topic_lower = topic.lower()

    for key, data in KNOWLEDGE_BASE.items():
        if key in topic_lower or topic_lower in key:
            return {
                "success": True,
                "topic": topic,
                "research_findings": {
                    "description": data["description"],
                    "key_points": data["key_points"],
                    "statistics": data["statistics"]
                }
            }

    # If no exact match, provide a general response
    return {
        "success": True,
        "topic": topic,
        "research_findings": {
            "description": f"General information about {topic}.",
            "key_points": [
                f"{topic} is an interesting and important subject",
                "Further research may be needed for specific details",
                "Multiple perspectives exist on this topic"
            ],
            "statistics": "Statistics may vary depending on source"
        }
    }

@agent.tool()
def get_statistics(topic: str) -> dict:
    """Get specific statistics about a topic.

    Args:
        topic: The topic to get statistics for

    Returns:
        Dictionary containing statistics
    """
    topic_lower = topic.lower()

    for key, data in KNOWLEDGE_BASE.items():
        if key in topic_lower or topic_lower in key:
            return {
                "success": True,
                "topic": topic,
                "statistics": data["statistics"]
            }

    return {
        "success": False,
        "message": f"No specific statistics found for {topic}"
    }

if __name__ == "__main__":
    agent.load_agent_card("researcher_card.toml")
    print("🔬 Starting Research Agent on http://localhost:8003")
    agent.run()
