import streamlit as st
from court_order_langgraph.shared_state import AgentState
from court_order_langgraph.main import main
from court_order_langgraph.text_extract import file_extract

def run_workflow_with_pdf(pdf_file):
    # Save uploaded PDF to a temp location
    temp_path = "uploaded.pdf"
    with open(temp_path, "wb") as f:
        f.write(pdf_file.read())
    state = AgentState()
    state["pdf_path"] = temp_path
    # Use file_extract directly with the uploaded file
    file_extract(state)
    graph = main()
    final_state = graph.invoke(state)
    return final_state

st.set_page_config(page_title="Court Order Extractor", layout="centered")
st.markdown(
    """
    <style>
    .main {background-color: #f8f9fa;}
    .stButton>button {background-color: #0056b3; color: white;}
    .stTextInput>div>input {background-color: #e9ecef;}
    </style>
    """, unsafe_allow_html=True
)

st.title("🏛️ Court Order Information Extractor")
st.write(
    "Upload a court order PDF to automatically extract the National ID, action, and description. "
    "Results are checked against your customer and action database."
)

pdf_file = st.file_uploader("Upload a Court Order PDF", type=["pdf"])

if pdf_file is not None:
    with st.spinner("Processing PDF..."):
        try:
            result_state = run_workflow_with_pdf(pdf_file)
            st.success("Extraction completed successfully!")
            st.subheader("🔎 Extraction Result")
            st.markdown("---")
            st.markdown(f"**National ID:** `{result_state.get('national_id', 'Not found')}`")
            st.markdown(f"**Action:** `{result_state.get('action_name', 'Not found')}`")
            st.markdown(f"**Action Description:** `{result_state.get('action_desc', 'Not found')}`")
            st.markdown(f"**Customer Present:** `{result_state.get('customer_present', False)}`")
            st.markdown("---")
            st.markdown(f"**Final Result:**<br>{result_state.get('result', 'No result found.')}", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"An error occurred during extraction: {e}")
else:
    st.info("Please upload a PDF file to begin.")
