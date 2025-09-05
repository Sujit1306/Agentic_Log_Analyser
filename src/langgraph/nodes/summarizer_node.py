from src.langgraph.state.state import State
from langchain_core.messages import HumanMessage, SystemMessage

class SummarizerNode:
    """
    Summarizing logs node implementation.
    """
    def __init__(self, llm):
        self.llm = llm
        self.state = {}
    
    def summarize_logs(self, state: State):
        summary_prompt = [
                SystemMessage(content = """
                    Analyze the following application logs and produce a professional log summary.

                    Rules:
                    - Output only the summary in Markdown.
                    - Be concise and focus on key events, patterns, and issues.
                    - Do not include introductions, explanations, or extra commentary.
                    - The summary must read like an industry-standard log analysis report.
                    """),
                HumanMessage(content = f"Log File: {state["parsed_logs"]}"),
            ]
        summary = self.llm.invoke(summary_prompt)
        return {"summary": summary.content}
