from langgraph.graph import StateGraph, START, END
from src.langgraph.state.state import State
from src.langgraph.nodes.log_parser_node import LogParserNode
from src.langgraph.nodes.summarizer_node import SummarizerNode
from src.langgraph.nodes.anomaly_reporter_node import AnomalyReporterNode

class GraphBuilder:
    def __init__(self, model):
        self.llm = model
        self.graph_builder = StateGraph(State)

    def setup_graph(self):
        parser_node = LogParserNode()
        summary_node = SummarizerNode(self.llm)
        anomaly_node = AnomalyReporterNode(self.llm)

        # add nodes
        self.graph_builder.add_node("parse logs", parser_node.parse_logs)
        self.graph_builder.add_node("summarize logs", summary_node.summarize_logs)
        self.graph_builder.add_node("anomaly reporter", anomaly_node.generate_reporter)
        
        # add edges
        self.graph_builder.set_entry_point("parse logs")
        self.graph_builder.add_edge("parse logs", "summarize logs")
        self.graph_builder.add_edge("summarize logs", "anomaly reporter")
        self.graph_builder.add_edge("anomaly reporter", END)

        return self.graph_builder.compile()