from langgraph.graph import StateGraph, START, END
from backend.models.state import QuestionState
from backend.graph.nodes import (
    start_waiting,
    route_human_reply,
    route_timeout,
    check_timeout,
    wait_more,
    send_bot_prompt,
)

def build_graph():
    graph=StateGraph(QuestionState)
    
    # Node register
    graph.add_node("start_waiting", start_waiting)
    # graph.add_node("check_human_reply", check_human_reply)
    graph.add_node("check_timeout", check_timeout)
    graph.add_node("wait_more", wait_more)
    graph.add_node("send_bot_prompt", send_bot_prompt)

    # Entry point

    graph.add_edge(START,"start_waiting")

    # graph.add_edge("start_waiting", "check_human_reply")

    # Conditional : Human Reply
    graph.add_conditional_edges(
        "start_waiting",
        route_human_reply,
        {
            "human_replied": END,
            "no_reply": "check_timeout",
        }
    )
    graph.add_conditional_edges(
        "check_timeout",
        route_timeout,
        {
            "wait_more": "wait_more",
            "send_bot_prompt": "send_bot_prompt",
        }
    )
    graph.add_edge("wait_more", END)
    graph.add_edge("send_bot_prompt", END)

    return graph.compile()
