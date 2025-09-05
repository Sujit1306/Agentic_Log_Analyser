import streamlit as st
from src.langgraph.ui.ui_config_file import Config

class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):

        st.set_page_config(page_title=self.config.get_page_title(), layout="wide")
        st.header(self.config.get_page_title())

        st.session_state.setdefault("IsBeginButtonClicked", False)
        st.session_state.setdefault("raw_logs", "")

        with st.sidebar:
            log_input_options = self.config.get_log_input()
            self.user_controls["log_input_method"] = st.selectbox("Select Log Input Method", log_input_options)

            if self.user_controls["log_input_method"] == "Upload File":
                log_file = st.file_uploader("Upload your Log file", type=["txt"])
                if log_file is not None:
                    st.session_state.raw_logs = log_file.read().decode("utf-8")

            if self.user_controls["log_input_method"] == "Paste Raw Text":
                raw_logs = st.text_area("Paste the raw text from your log file")
                if raw_logs:
                    st.session_state.raw_logs = raw_logs

            if st.session_state.raw_logs:
                st.success("Logs successfully loaded!")
                if st.button("Begin"):
                    st.session_state.IsBeginButtonClicked = True

        return
