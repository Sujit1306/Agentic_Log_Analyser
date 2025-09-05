import streamlit as st 
from src.langgraph.ui.streamlit_ui.load_ui import LoadStreamlitUI
from src.langgraph.LLM.groq_llm import GroqLLM
from src.langgraph.graph.graph_builder import GraphBuilder
from src.langgraph.ui.streamlit_ui.display_results import DisplayResultStreamlit

def load_app():
    """
    Loads and runs the Agentic AI application
    """
    ui = LoadStreamlitUI()
    ui.load_streamlit_ui()

    if st.session_state.IsBeginButtonClicked:
        obj_llm = GroqLLM()
        model = obj_llm.get_llm_model()
        graph_builder = GraphBuilder(model)
        graph = graph_builder.setup_graph()
        DisplayResultStreamlit(graph).display_result_on_ui()

