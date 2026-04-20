import streamlit as st
from agents.research_agent import research_agent
from agents.code_agent import code_agent
from agents.summary_agent import summary_agent
from agents.diet_agent import diet_agent
from agents.planner_agent import planner_agent
from pipeline import research_pipeline, code_pipeline, auto_pipeline

st.set_page_config(page_title="Multi AI Agent Chatbot")

st.title("🧠 Multi AI Agent Chatbot")

# Sidebar selection
mode = st.sidebar.selectbox(
    "Select Agent Mode",
    ["Research", "Code", "Summary", "Diet", "Planner", "Research Pipeline", "Code Pipeline", "Auto"]
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    with st.spinner("Thinking..."):
        if mode == "Research":
            response = research_agent(user_input)

        elif mode == "Code":
            response = code_agent(user_input)

        elif mode == "Summary":
            response = summary_agent(user_input)

        elif mode == "Diet":
            response = diet_agent(user_input)

        elif mode == "Planner":
            response = planner_agent(user_input)

        elif mode == "Research Pipeline":
            response = research_pipeline(user_input)

        elif mode == "Code Pipeline":
            response = code_pipeline(user_input)

        elif mode == "Auto":
            response = auto_pipeline(user_input)

    with st.chat_message("assistant"):
        st.write(response)

    st.session_state.messages.append({"role": "assistant", "content": response})