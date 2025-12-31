"""
Billing Executor Sub-Agent

Executes billing operations based on plans from the Planning agent.
Type: Executor/Action Agent
"""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from deepagents import SubAgent
from prompts import BILLING_EXECUTOR_PROMPT
from tools.billing import get_all_billing_tools

# Load environment variables
load_dotenv()


def get_model(temperature: float = 0.1, max_tokens: int = 4096) -> ChatOpenAI:
    """Get the OpenAI model for the executor (very low temperature for consistency)."""
    return ChatOpenAI(
        model="gpt-4o",
        temperature=temperature,
        max_tokens=max_tokens,
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def create_billing_executor_subagent() -> SubAgent:
    """
    Create the Billing Executor sub-agent configuration.
    
    The billing executor:
    - Executes plans received from Planning agent
    - Performs actual billing system operations
    - Retrieves and returns billing data
    - Handles errors and retries
    
    Returns:
        SubAgent: Configuration dictionary for the billing executor
    """
    billing_executor: SubAgent = {
        "name": "billing_executor",
        "description": (
            "Use this agent to execute specific billing operations. "
            "The billing executor retrieves customer accounts, billing summaries, "
            "invoice details, and payment history. Use when you need to execute "
            "a specific billing tool directly."
        ),
        "system_prompt": BILLING_EXECUTOR_PROMPT,
        "tools": get_all_billing_tools(),
        "model": get_model(),
    }
    
    return billing_executor

