from src.langgraph.state.state import State
import streamlit as st
import re

class LogParserNode:
    """
    Parse Raw Logs and populate the parsed_logs field in State.
    """
    def parse_logs(self, state: State):
        # with open("sample_logs.txt", "r", encoding="utf-8") as file:
        #     raw_content = file.read()
        raw_content = st.session_state.raw_logs

        entry_re = re.compile(
            r'^\[(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3})\]\s+'                  
            r'(?P<level>[A-Z]+)\s+-\s+'                                                          
            r'\[(?P<thread>[^\]]+)\]\s+'                                                         
            r'(?:(?P<source>[\w.$]+\([^)]*\)):\s+)?'                                             
            r'(?P<message>.*?)(?=\n\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3}\]\s+[A-Z]+|\Z)',  
            re.DOTALL | re.MULTILINE
        )

        kv_re = re.compile(r'([A-Za-z0-9_]+)\s*=\s*([^,}\n]+)')

        parsed_content = []
        for m in entry_re.finditer(raw_content):
            d = m.groupdict()
            msg = (d.get("message") or "").strip()

            if '{' in msg and '}' in msg:
                prefix = msg.split('{', 1)[0].strip()
                brace_match = re.search(r'\{(.*?)\}', msg, re.DOTALL)
                if brace_match:
                    brace = brace_match.group(1)
                    kv = {k: v.strip() for k, v in kv_re.findall(brace)}
                    d["message"] = kv
                if prefix:
                    d["message_prefix"] = prefix
            else:
                d["message"] = msg

            parsed_content.append({
                "timestamp": d["timestamp"],
                "level": d["level"],
                "thread": d["thread"],
                "source": d.get("source"),
                "message": d["message"],
                **({"message_prefix": d["message_prefix"]} if "message_prefix" in d else {})
            })

        return {"parsed_logs":parsed_content}

