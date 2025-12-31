"""
Main Agent (Super Agent) - Orchestrator

This is the main entry point that creates the orchestration agent
with all sub-agents configured.
"""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from deepagents import SubAgent, create_deep_agent
from prompts import MAIN_AGENT_PROMPT
from agents.planner import create_planner_subagent
from agents.billing_executor import create_billing_executor_subagent

# Load environment variables
load_dotenv()


def get_model(temperature: float = 0.7, max_tokens: int = 4096) -> ChatOpenAI:
    """Get the OpenAI model for the main agent."""
    return ChatOpenAI(
        model="gpt-4o",
        temperature=temperature,
        max_tokens=max_tokens,
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def create_main_agent():
    """
    Create the main billing support agent with all sub-agents.
    
    The main agent orchestrates:
    - planner: Interprets billing queries and creates execution plans
    - billing_executor: Executes billing operations
    
    Returns:
        CompiledStateGraph: The main agent ready for invocation
    """
    # Create sub-agents
    subagents: list[SubAgent] = [
        create_planner_subagent(),
        create_billing_executor_subagent(),
    ]
    
    # Create the main orchestrator agent
    agent = create_deep_agent(
        model=get_model(),
        tools=[],  # Main agent uses subagents via task tool
        system_prompt=MAIN_AGENT_PROMPT,
        subagents=subagents,
        name="billing_support_agent",
    )
    
    return agent


# =============================================================================
# EXPORT AGENT FOR LANGGRAPH CLI
# =============================================================================

agent = create_main_agent()

