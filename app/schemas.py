from pydantic import BaseModel, Field
from typing import Literal

class TriageRequest(BaseModel):
    question: str = Field(
        min_length=10,
        max_length=1000,
        description="Student's question"
    )

    course_level: Literal[
        "beginner",
        "intermediate",
        "advanced"
    ]


class TriageResponse(BaseModel):
    topic: str 
    difficulty: Literal[
        "beginner",
        "intermediate",
        "advanced"
    ]

    concept_gap: str 

    suggested_reply: str

    follow_up_question: str 

    confidence: float = Field( 
        ge=0.0,
        le=1.0
    )

    needs_human_review: bool