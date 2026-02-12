#!/usr/bin/env python3
"""
Writer Agent - Creates content based on research
"""

import agentbeats as ab
from typing import List
from pydantic import BaseModel, Field
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

agent = ab.BeatsAgent(
    name="Writer Agent",
    agent_host="0.0.0.0",
    agent_port=8004,
    model_type="openai",  # or "openrouter"
    model_name=os.getenv("MODEL_NAME", "gpt-4o-mini")
)

# Define structured types for strict JSON schema compliance
class ResearchData(BaseModel):
    """Structure for research findings"""
    description: str
    key_points: List[str]
    statistics: str

class ArticleResult(BaseModel):
    """Result of article writing"""
    success: bool
    topic: str
    article: str = ""
    word_count: int = 0
    error: str = ""

class SummaryResult(BaseModel):
    """Result of summary writing"""
    success: bool
    topic: str
    summary: str

class ReportResult(BaseModel):
    """Result of report formatting"""
    success: bool
    report: str

@agent.tool()
def write_article(topic: str, research_data: ResearchData) -> ArticleResult:
    """Write a structured article based on research data.

    Args:
        topic: The topic of the article
        research_data: Research findings with description, key_points, and statistics

    Returns:
        ArticleResult containing the written article
    """
    try:
        # Extract research data
        description = research_data.description
        key_points = research_data.key_points
        statistics = research_data.statistics

        # Create article structure
        article = f"""# {topic.title()}

## Introduction
{description}

## Key Points
"""
        # Add key points
        for i, point in enumerate(key_points, 1):
            article += f"{i}. {point}\n"

        # Add statistics
        article += f"\n## Statistics\n{statistics}\n"

        # Add conclusion
        article += f"""
## Conclusion
{topic.title()} represents an important area that continues to evolve and impact our world. Understanding these key aspects helps us appreciate its significance and potential.
"""

        return ArticleResult(
            success=True,
            topic=topic,
            article=article,
            word_count=len(article.split())
        )

    except Exception as e:
        return ArticleResult(
            success=False,
            topic=topic,
            error=f"Failed to write article: {str(e)}"
        )

@agent.tool()
def write_summary(topic: str, content: str, max_sentences: int = 3) -> SummaryResult:
    """Write a concise summary of content.

    Args:
        topic: The topic being summarized
        content: The content to summarize
        max_sentences: Maximum number of sentences in summary

    Returns:
        SummaryResult containing the summary
    """
    # Simple summarization (in production, use AI models)
    sentences = content.split('.')[:max_sentences]
    summary = '. '.join(s.strip() for s in sentences if s.strip()) + '.'

    return SummaryResult(
        success=True,
        topic=topic,
        summary=summary
    )

@agent.tool()
def format_report(title: str, sections: List[str]) -> ReportResult:
    """Format multiple sections into a professional report.

    Args:
        title: Report title
        sections: List of section contents

    Returns:
        ReportResult containing the formatted report
    """
    report = f"{'='*60}\n"
    report += f"{title.upper()}\n"
    report += f"{'='*60}\n\n"

    for i, section in enumerate(sections, 1):
        report += f"Section {i}:\n{section}\n\n"

    report += f"{'='*60}\n"
    report += "End of Report\n"

    return ReportResult(
        success=True,
        report=report
    )

if __name__ == "__main__":
    agent.load_agent_card("writer_card.toml")
    print("✍️  Starting Writer Agent on http://localhost:8004")
    agent.run()
