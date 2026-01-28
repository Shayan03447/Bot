
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))
sys.path.append(PROJECT_ROOT)
from backend.graph.builder import build_graph
from backend.models.state import QuestionState
from datetime import datetime
import streamlit as st
import uuid


#-------------------PAGE CONFIGURATION----------------------------

st.set_page_config(page_title="Whatsapp Group Simulator", layout='centered')

st.title("Whatsapp Group + Bot Simulator")
st.caption("Simulation of group -> wait -> Bot fallback")

#-----------------------SESSION STATE-------------------------

if "state" not in st.session_state:
    st.session_state.state = None

# If the stored session state was a plain dict (from previous runs), convert
# it back to a `QuestionState` instance so attribute access works.
if st.session_state.state and isinstance(st.session_state.state, dict):
    st.session_state.state = QuestionState(**st.session_state.state)

#-----------------------GROUP CHAT SECTION----------------------

question_text=st.text_input("Enter Your Question")
send_btn=st.button("Send to Group")

#-----------------------EVENT: NEW QUESTION------------

if send_btn and question_text:
    # STATE CREATE (EVENT-DRIVEN)
    st.session_state.state=QuestionState(
        question_id=uuid.uuid4().hex,
        question_text=question_text,
        status="New",
        created_at=datetime.now()
    )
    graph=build_graph()
    result = graph.invoke(st.session_state.state)
    # graph.invoke returns a dict of the new state; convert back to QuestionState
    if isinstance(result, dict):
        st.session_state.state = QuestionState(**result)
    else:
        st.session_state.state = result

#-----------------SHOW GROUP STATUS-----------------
if st.session_state.state:
    state = st.session_state.state
    st.subheader("Group Status")
    st.write(f"**Question:** `{state.question_text}`")
    st.write(f"**Status:** `{state.status}`")

    if not state.human_replied and not state.bot_prompt_sent:
        st.info("Waiting for human reply....")

#------------------------------HUMAN REPLY SIMULATION---------------

if st.session_state.state and not st.session_state.state.human_replied:
    st.divider()
    st.subheader("Human Agent (simulation)")

    if st.button("Mark as Human Replied"):
        st.session_state.state.human_replied = True
        st.session_state.state.status = "ANSWERED"
        graph = build_graph()
        result = graph.invoke(st.session_state.state)
        if isinstance(result, dict):
            st.session_state.state = QuestionState(**result)
        else:
            st.session_state.state = result


# ----------------------BOT PRIVATE DM SECTION-----------------
if st.session_state.state and st.session_state.state.bot_prompt_sent:
    st.divider()
    st.header("Private Chat (Bot)")

    st.warning("Bot: Need help? DM me")
    user_dm=st.text_input("User reply to bot")

    if user_dm:
        st.success("Bot will answer using FAQ/ AI (next step)")

#-------------DEBUG VIEW------------
with st.expander("DEBUG: FULL STATE"):
    st.write(st.session_state.state)