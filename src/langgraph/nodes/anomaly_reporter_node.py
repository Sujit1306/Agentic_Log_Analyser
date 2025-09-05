from src.langgraph.state.state import State
from langchain_core.messages import HumanMessage, SystemMessage

class AnomalyReporterNode:
    """
    Generate an Anomaly Report from logs.
    """
    def __init__(self, llm):
        self.llm = llm
        self.state = {}
    
    def generate_reporter(self, state: State):
        anomaly_prompt = [
                SystemMessage(content = """
                    Generate an Anomaly Report from the following logs.

                    Tasks:
                    1. Detect anomalies (errors, exceptions, error codes, unusual behaviours).
                    2. For each anomaly, include:
                       - Timestamp  
                       - Error type/code 
                       - Brief description  
                    3. Trace outcome: note retries/success or state no recovery, with time delay if applicable.
                    4. Format:
                       - Each anomaly in its own paragraph with resolution  
                       - End with overall process status (succeeded/failed)

                    Rules:
                    - One text block only, no extra commentary.
                    """),
                HumanMessage(content = f"Here is the Log File: {state["parsed_logs"]}"),
            ]
        anomaly_report = self.llm.invoke(anomaly_prompt)
        return {"anomaly_report":anomaly_report.content}
