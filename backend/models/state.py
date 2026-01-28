from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

import uuid


class QuestionState(BaseModel):
    question_id: str= Field(default_factory=lambda: uuid.uuid4().hex)
    question_text: str
    status: str                      # NEW, PENDING, ANSWERED, UNANSWERED, BOT_REPLIED
    created_at: datetime = Field(default_factory=datetime.now)
    timer_started_at: Optional[datetime] = None
    time_duration: int = 5        # Seconds (10 minutes)
    human_replied: bool = False
    bot_prompt_sent: bool = False