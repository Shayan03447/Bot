from models.state import QuestionState
from graph.builder import build_graph
from datetime import datetime
import streamlit as st

#-------------------Page layout----------------------------
st.title("Whatsapp Group Simulator")
st.write("Ask a travel-related-question. if no one replies, bot will help")

#-----------------------User input button----------------------

question=st.text_input("Enter Your Question")
send_button=st.button("Send to Group")

