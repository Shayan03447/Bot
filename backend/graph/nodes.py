from datetime import datetime
from backend.models.state import QuestionState

#-----------------------Waiting Node---------------------

def start_waiting(state: QuestionState):
    """
    Move question into waiting (state updated into pending)
    and start the timer
    """
    return {
        'status':'PENDING',
        'timer_started_at': datetime.now()
    }

#----------------------Decision Node-----------------

def route_human_reply(state: QuestionState) -> str:
    "Decide next step based on human reply"
    if state.human_replied:
        return "human_replied"
    else:
        return "no_reply"
    
# A lightweight node that performs no writes; used as the source for the
# conditional edges whose routing is determined by `route_timeout`.

def check_timeout(state: QuestionState):
    return {}
    
#----------------------------TIMEOUT CHECK NODE------------------

def route_timeout(state: QuestionState) -> str:
    """
    Decide if waiting time is over or not.
    """
    if not state.timer_started_at:
        return "wait_more"
    elapsed_seconds=(
        datetime.now() - state.timer_started_at
        ).total_seconds()
    if elapsed_seconds >= state.time_duration:
        return "send_bot_prompt"
    return "wait_more"




#--------------------------------WAIT MORE NODE------------------------

def wait_more(state: QuestionState):
    """Do noting. Just stop execution for now"""
    return {}

#-----------------------------SEND_BOT_PROMPT NODE-------------------

def send_bot_prompt(state: QuestionState)-> dict:
    """
    Send bot prompt when human can not replies on time
    """
    print("BOT MESSAGE: Need help? DM me")
    return {
        'status':"UNANSWERED",
        'bot_prompt_sent': True
    }


