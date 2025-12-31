"""
Planning Sub-Agent

Interprets user billing queries and creates execution plans.
Domain: Billing
"""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from deepagents import SubAgent
from prompts import PLANNER_PROMPT
from tools.billing import get_all_billing_tools

# Load environment variables
load_dotenv()


def get_model(temperature: float = 0.3, max_tokens: int = 4096) -> ChatOpenAI:
    """Get the OpenAI model for the planner (lower temperature for consistency)."""
    return ChatOpenAI(
        model="gpt-4o",
        temperature=temperature,
        max_tokens=max_tokens,
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def create_planner_subagent() -> SubAgent:
    """
    Create the Planning sub-agent configuration.
    
    The planner:
    - Interprets user billing queries
    - Creates execution plans based on the rulebook
    - Has access to billing tools to execute plans
    
    Returns:
        SubAgent: Configuration dictionary for the planner
    """
    planner: SubAgent = {
        "name": "planner",
        "description": (
            "Use this agent to interpret billing queries and retrieve billing information. "
            "The planner understands user intent and can retrieve account information, "
            "billing summaries, invoices, and payment history. Use for queries like "
            "'what is my balance?', 'show invoices', 'payment history'."
        ),
        "system_prompt": PLANNER_PROMPT,
        "tools": get_all_billing_tools(),
        "model": get_model(),
    }
    
    return planner

