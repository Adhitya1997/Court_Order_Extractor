import PyPDF2
import os
from .shared_state import AgentState  


def file_extract(state: AgentState) -> AgentState:
    # If a specific PDF path is provided, use it
    if state.get("pdf_path"):
        file_path = state["pdf_path"]
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            state["raw_text"] = text
        return state

    # Otherwise, scan the folder for PDFs
    folder_path = r'C:\Users\asus\Desktop\court_order_langgraph\documents\Court Order Samples'
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.pdf'):
            file_path = os.path.join(folder_path, filename)
            with open(file_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text()
                state["raw_text"] = text
    return state

