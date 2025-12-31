# DeepAgent AIRA - Multi-Agent Billing Support System

A hierarchical multi-agent system built with DeepAgents and LangGraph for billing support operations.

## Architecture

```
Main Agent (Orchestrator)
    ├── planner (Planning Sub-Agent)
    └── billing_executor (Billing Executor Sub-Agent)
```

## Project Structure

```
deepagents/
├── agent.py                     # Main entry point
├── langgraph.json               # LangGraph CLI configuration
├── requirements.txt             # Dependencies
│
├── agents/                      # Agent definitions
│   ├── main_agent.py            # Main orchestrator agent
│   ├── planner.py               # Planning sub-agent
│   └── billing_executor.py      # Billing executor sub-agent
│
├── config/                      # Configuration files
│   └── planning_rulebook.yml    # YAML rulebook for planner
│
├── prompts/                     # System prompts
│   ├── main_agent_prompt.py
│   ├── planner_prompt.py
│   └── billing_executor_prompt.py
│
└── tools/                       # Domain-specific tools
    └── billing/
        ├── get_customer_account.py
        ├── select_accounts.py
        ├── get_billing_summary.py
        ├── get_invoice_details.py
        ├── get_payment_history.py
        └── mock_data.py
```

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file with your API key:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage

### Run with LangGraph CLI
```bash
langgraph dev
```

### Run directly
```bash
python agent.py
```

### Import in code
```python
from agents import create_main_agent

agent = create_main_agent()
result = agent.invoke({
    "messages": [{"role": "user", "content": "What is my balance for ACC001?"}]
})
```

## Available Tools

| Tool | Description |
|------|-------------|
| `get_customer_account` | Fetch customer account details |
| `select_accounts` | Select from multiple accounts |
| `get_billing_summary` | Get billing summary |
| `get_invoice_details` | Fetch detailed invoices |
| `get_payment_history` | Get payment transaction history |

## Example Queries

- "What is my balance for account ACC001?"
- "Show me my invoice details"
- "What is my payment history?"
- "Give me a full account review"

## License

MIT

