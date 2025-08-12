from langchain_core.runnables import RunnableLambda
import google.generativeai as genai
from langgraph.graph import StateGraph, END

from .shared_state import AgentState  
from .text_extract import file_extract
from .llm_call import llm_extractor_agent
from .customer_check import customer_lookup_agent
from .action_check import action_lookup_agent
from .responder import responder



def main():
    builder = StateGraph(AgentState)
    builder.add_node("file_extract", RunnableLambda(file_extract))
    builder.add_node("llm_extractor_agent", RunnableLambda(llm_extractor_agent))
    builder.add_node("customer_lookup_agent", RunnableLambda(customer_lookup_agent))
    builder.add_node("action_lookup_agent", RunnableLambda(action_lookup_agent))
    builder.add_node("responder", RunnableLambda(responder))

    builder.set_entry_point("file_extract")
    builder.add_edge("file_extract", "llm_extractor_agent")
    builder.add_edge("llm_extractor_agent", "customer_lookup_agent")
    builder.add_edge("customer_lookup_agent", "action_lookup_agent")
    builder.add_edge("action_lookup_agent", "responder")
    builder.add_edge("responder", END)

    return builder.compile()

if __name__ == "__main__":
    graph = main()
    initial_state = AgentState()
    final_state = graph.invoke(initial_state)
    print("Workflow finished. Final state:", final_state)