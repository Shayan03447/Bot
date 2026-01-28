from datetime import datetime
from models.state import QuestionState
from graph.nodes import start_waiting
from graph.builder import build_graph

graph = build_graph()

initial_state=QuestionState(
    question_id= "q1",
    question_text= "What is the status?",
    status= "New",
    created_at=datetime.now(),
    human_replied=True,
    timer_started_at=None,
    time_duration=0,
    bot_prompt_sent=False
)

final_state=graph.invoke(initial_state)
print(final_state)
