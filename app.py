from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()


os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
os.environ["LANGSMITH_API_KEY"]=os.getenv("LANGSMITH_API_KEY")
os.environ["LANCHAIN_TRACING"]="true"

#prompt
prompt=ChatPromptTemplate.from_messages(
    [
        ("system", "you are an helping agent help the user"),
        ("user", "Question: {question}")
    ]
)

#streamlit

st.title('Langchain Demo')
input_text=st.text_input("ask anything")

#llm config

llm=ChatOpenAI(model="gpt-3.5-turbo")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke ({'question': input_text}))