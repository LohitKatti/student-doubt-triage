from app.schemas import TriageResponse, TriageRequest


def triage_student_doubt(request: TriageRequest) -> TriageResponse:

    response = TriageResponse(
        topic="overfitting",
        difficulty=request.course_level,
        concept_gap="generalization and train/test performance",
        suggested_reply="Your model may be memorizing training data. Try limiting tree depth and using cross-validation.",
        follow_up_question="What are your train and test scores?",
        confidence=0.86,
        needs_human_review=False
    )

    return response