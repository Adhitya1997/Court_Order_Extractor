class AgentState(dict):
    pdf_path: str = ""
    raw_text: str = ""
    national_id: str = ""
    action_name: str = ""
    action_desc: str = ""
    customer_present: bool = False
    result: str = ""