import pandas as pd
import os
from .shared_state import AgentState  

def customer_lookup_agent(state: AgentState) -> AgentState:

    folder_path = r'/app/documents/'
    csv_file = os.path.join(folder_path, 'customers.csv')  # Construct full path

    #Check if the national ID is present in customers.csv.
    if not state.get("national_id"):
        state["result"] = "No National ID extracted from document."
        return state

    df = pd.read_csv(csv_file)
    customer_ids = set(df['national_id'].astype(str))

    if state["national_id"] in customer_ids:
        state["customer_present"] = True
    else:
        state["customer_present"] = False
        state["result"] = f"No action taken. National ID {state['national_id']} not found in customers list."
    
    return state
