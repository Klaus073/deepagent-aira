"""
Multi-Agent Billing Support System - Entry Point

This is the main entry point for the multi-agent billing support system.

Architecture:
    Main Agent (Orchestrator)
        ├── planner (Planning Sub-Agent)
        └── billing_executor (Billing Executor Sub-Agent)

Usage:
    from agent import agent
    
    result = agent.invoke({
        "messages": [{"role": "user", "content": "What is my balance for ACC001?"}]
    })
"""

from agents import create_main_agent


# =============================================================================
# CREATE THE AGENT
# =============================================================================

agent = create_main_agent()


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Billing Support Agent - Multi-Agent System")
    print("=" * 60)
    print("\nAgent Architecture:")
    print("  Main Agent (Orchestrator)")
    print("    ├── planner (Planning Sub-Agent)")
    print("    └── billing_executor (Billing Executor Sub-Agent)")
    print("\nAvailable Tools (in sub-agents):")
    print("  1. get_customer_account")
    print("  2. select_accounts")
    print("  3. get_billing_summary")
    print("  4. get_invoice_details")
    print("  5. get_payment_history")
    print("\nExample queries:")
    print("  - 'What is my balance for account ACC001?'")
    print("  - 'Show me my invoice details for ACC001'")
    print("  - 'What is my payment history?'")
    print("\n" + "=" * 60)
    
    # Interactive mode
    print("\nStarting interactive mode (type 'quit' to exit)...\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break
            
        if not user_input:
            continue
        
        try:
            result = agent.invoke({
                "messages": [{"role": "user", "content": user_input}]
            })
            
            for msg in reversed(result.get("messages", [])):
                if hasattr(msg, "content") and msg.content:
                    print(f"\nAssistant: {msg.content}\n")
                    break
        except Exception as e:
            print(f"\nError: {e}\n")
