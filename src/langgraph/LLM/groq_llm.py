import os 
import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
os.environ["LLM_MODEL"] = os.getenv("LLM_MODEL")

class GroqLLM:
    def get_llm_model(self):
        try:
            groq_api_key = os.environ["GROQ_API_KEY"]
            llm_model = os.environ["LLM_MODEL"]

            llm = ChatGroq(api_key = groq_api_key, model = llm_model)
        
        except Exception as e:
            raise ValueError (f"Error occured with Exception: {e}")
        
        return llm