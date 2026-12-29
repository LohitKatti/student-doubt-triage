from app.schemas import TriageResponse, TriageRequest
from app.providers import MockProvider

# Create provider instance
provider = MockProvider() 

def triage_student_doubt(request: TriageRequest) -> TriageResponse:

    response = provider.generate_response(request)
    return response