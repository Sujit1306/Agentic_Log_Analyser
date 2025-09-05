import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage
import json

class DisplayResultStreamlit:
    def __init__(self, graph):
        self.graph = graph

    def display_result_on_ui(self):
        graph = self.graph
        result = graph.invoke({})
        st.write("## Summary\n\n"+result["summary"]+"\n\n")
        st.write("## Anomaly Report\n\n"+result["anomaly_report"])