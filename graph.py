from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from agents.send_agent import send_email
from state import EmailState

from agents.draft_agent import draft_email
from agents.review_agent import review_email
from agents.approval_agent import approval_node



builder = StateGraph(EmailState)

# Add nodes
builder.add_node("draft_email", draft_email)
builder.add_node("review_email", review_email)
builder.add_node("approval", approval_node)
builder.add_node("send_email", send_email)

# Connect nodes
builder.add_edge(START, "draft_email")
builder.add_edge("draft_email", "review_email")
builder.add_edge("review_email", "approval")
builder.add_edge("approval", "send_email")
builder.add_edge("send_email", END)

# Create a checkpointer
memory = MemorySaver()

# Compile with memory
graph = builder.compile(checkpointer=memory)