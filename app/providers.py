from abc import ABC, abstractmethod
from app.schemas import TriageRequest, TriageResponse


class TriageProvider(ABC):

    @abstractmethod
    def generate_response(
        self,
        request: TriageRequest
    ) -> TriageResponse:
        pass


class MockProvider(TriageProvider):

    def generate_response(
        self,
        request: TriageRequest
    ) -> TriageResponse:

        return TriageResponse(
            topic="overfitting",
            difficulty=request.course_level,
            concept_gap="generalization and train/test performance",
            suggested_reply="Your model may be memorizing training data. Try limiting tree depth and using cross-validation.",
            follow_up_question="What are your train and test scores?",
            confidence=0.86,
            needs_human_review=False
        )