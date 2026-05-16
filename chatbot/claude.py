from langchain_anthropic import ChatAnthropic  
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()
os.environ["ANTHROPIC_API_KEY"] = os.getenv("ANTHROPIC_API_KEY")


## Langsmit Tracking
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

##promt template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistent. Please respond to the quires"),
        ("user","Question:{question}")
    ]
   
)

##streamlit freamwork
st.title("Langchain Demo with Claude Anthropic")
input_text = st.text_input("Search the topic you want")

##OpenAi LLM
llm = ChatAnthropic(model="")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))

