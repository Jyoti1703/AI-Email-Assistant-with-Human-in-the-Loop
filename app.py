import uuid

import streamlit as st
from langgraph.types import Command

from graph import graph

st.set_page_config(page_title="AI Email Assistant", page_icon="📧", layout="wide")

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = f"email-thread-{uuid.uuid4()}"

if "graph_result" not in st.session_state:
    st.session_state["graph_result"] = None

st.markdown(
    """
    <style>
    .block-container {
        max-width: 1100px;
        padding-top: 1.8rem;
        padding-bottom: 2rem;
    }
    .small-note {
        color: #9aa0a6;
        font-size: 0.9rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📧 AI Email Assistant")
st.caption("Draft, review, and approve emails with a human-in-the-loop workflow.")

with st.container(border=True):
    st.subheader("Create Email Draft")
    user_request = st.text_area(
        "Describe the email you want to send",
        height=150,
        placeholder=(
            "Example: Write a professional email requesting leave for tomorrow "
            "because I have a family function."
        ),
    )

    col1, col2 = st.columns([1, 1])
    with col1:
        generate_clicked = st.button("Generate Email", type="primary", use_container_width=True)
    with col2:
        clear_clicked = st.button("Clear", use_container_width=True)

if clear_clicked:
    st.session_state["graph_result"] = None
    st.rerun()

if generate_clicked:
    if not user_request.strip():
        st.warning("Please enter a request before generating an email.")
    else:
        config = {"configurable": {"thread_id": st.session_state["thread_id"]}}
        initial_state = {
            "user_request": user_request.strip(),
            "subject": "",
            "body": "",
            "review": "",
            "decision": "",
            "status": "",
        }
        with st.spinner("Generating and reviewing your email..."):
            result = graph.invoke(initial_state, config=config)
        st.session_state["graph_result"] = result
        st.rerun()

result = st.session_state.get("graph_result")
if result:
    st.divider()
    left_col, right_col = st.columns([1.35, 1], gap="large")

    with left_col:
        with st.container(border=True):
            st.subheader("Generated Email")
            st.text_input("Subject", value=result.get("subject", ""), disabled=True)
            st.text_area("Body", value=result.get("body", ""), height=300, disabled=True)

    with right_col:
        with st.container(border=True):
            st.subheader("AI Review")
            st.text_area("Review", value=result.get("review", ""), height=220, disabled=True)
            st.markdown('<p class="small-note">Review is generated before approval.</p>', unsafe_allow_html=True)

    if "__interrupt__" in result:
        st.warning("Human approval is required before this email can be sent.")
        action_col1, action_col2, action_col3 = st.columns(3)

        with action_col1:
            approve_clicked = st.button("Approve", type="primary", use_container_width=True)
        with action_col2:
            rewrite_clicked = st.button("Rewrite", use_container_width=True)
        with action_col3:
            cancel_clicked = st.button("Cancel", use_container_width=True)

        if approve_clicked:
            config = {"configurable": {"thread_id": st.session_state["thread_id"]}}
            with st.spinner("Sending approved email..."):
                approved_result = graph.invoke(Command(resume="approve"), config=config)
            st.session_state["graph_result"] = approved_result
            st.success("Email approved and sent successfully.")
            st.rerun()

        if rewrite_clicked:
            with st.spinner("Rewriting draft with the same request..."):
                config = {"configurable": {"thread_id": f"email-thread-{uuid.uuid4()}"}}
                st.session_state["thread_id"] = config["configurable"]["thread_id"]
                rewritten_result = graph.invoke(
                    {
                        "user_request": user_request.strip(),
                        "subject": "",
                        "body": "",
                        "review": "",
                        "decision": "",
                        "status": "",
                    },
                    config=config,
                )
            st.session_state["graph_result"] = rewritten_result
            st.info("Generated a fresh draft and review.")
            st.rerun()

        if cancel_clicked:
            st.session_state["graph_result"] = None
            st.info("Email workflow canceled.")
            st.rerun()

    if result.get("status"):
        st.success(result["status"])