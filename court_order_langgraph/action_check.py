import pandas as pd
from .shared_state import AgentState
import os

def action_lookup_agent(state: AgentState) -> AgentState:
    """If customer exists, find the action description from actions.csv."""
    if not state.get("customer_present"):
        # Customer not found, nothing else to do
        return state

    if not state.get("action_name"):
        state["result"] = "Action name missing in document."
        return state
    
    folder_path = r'/app/documents/'
    csv_file = os.path.join(folder_path, 'actions.csv')  # Construct full path

    df = pd.read_csv(csv_file)
    action_map = dict(zip(df['action_name'].str.lower(), df['description']))

    action_key = state["action_name"].strip().lower()
    desc = action_map.get(action_key)

    if desc:
        state["action_desc"] = desc
        state["result"] = (
            f"Summary of Court Order Processing:\n"
            f"- Action Identified: **{state['action_name']}**\n"
            f"- Description: {desc}\n"
            f"- National ID: {state.get('national_id', 'Not found')}\n"
            f"- Is the identified person a customer of bank: {'Yes' if state.get('customer_present') else 'No'}\n"
            f"\nAll relevant details have been extracted and matched against the database."
        )
    else:
        state["result"] = (
            f"Summary of Court Order Processing:\n"
            f"- Action Identified: **{state['action_name']}**\n"
            f"- Description: Not found in database.\n"
            f"- National ID: {state.get('national_id', 'Not found')}\n"
            f"- Is the identified person a customer of bank: {'Yes' if state.get('customer_present') else 'No'}\n"
            f"\nPlease verify the action description manually."
        )

    return state