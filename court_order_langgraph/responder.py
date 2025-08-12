from .shared_state import AgentState  

def responder(state: AgentState) -> AgentState:
    print("\n==== FINAL RESULT ====")
    print(f"National ID: {state.get('national_id', 'Not found')}")
    print(f"Action: {state.get('action_name', 'Not found')}")
    print(f"Action Description: {state.get('action_desc', 'Not found')}")
    print(f"Customer Present: {state.get('customer_present', False)}")
    print("---")
    print(state.get("result", "No result found."))
    return state