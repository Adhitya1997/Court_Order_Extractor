import google.generativeai as genai
from .shared_state import AgentState  

# Configure Gemini API key (make sure your GOOGLE_API_KEY is set in env variables)
genai.configure(api_key="AIzaSyB8FLY7q0ykE3aFUQkw9BscoPz5FBzjt7A")

def llm_extractor_agent(state: AgentState) -> AgentState:
    # Initialize Gemini model
    model = genai.GenerativeModel("gemini-1.5-flash")  # You can use gemini-pro or other variants

    # Use extracted text from state
    extracted_text = state.get("raw_text", "")

    # Create the prompt
    prompt = f"""
    You are an information extraction assistant.
    From the following text, extract:
    1. National ID (numbers only)
    2. Action (one word: Freeze, Block, etc.)

    Rules for action:
    - If the text orders to suspend, block, freeze, restrict, or hold funds, return exactly: freeze_funds
    - If the text orders to remove restrictions, release, or unblock funds, return exactly: release_funds
    - Ignore unrelated details. Focus only on the financial action.
    
    Example:
    Input: "The assets of the individual shall be suspended until further investigation identification number 5544332211."
    Output: 
    National ID:5544332211
    Action : freeze_funds 

    Text:
    {extracted_text}

    Return output in the format:
    NationalID:<value>
    Action:<value>
    """

    # Call Gemini
    response = model.generate_content(prompt)

    # Extract text output
    output_text = response.text.strip()

    for line in output_text.splitlines():
        if line.lower().startswith("nationalid"):
            state["national_id"] = line.split(":")[1].strip()
        elif line.lower().startswith("action"):
            state["action_name"] = line.split(":")[1].strip().lower()
    return state
