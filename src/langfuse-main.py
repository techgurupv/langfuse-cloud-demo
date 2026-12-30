from dotenv import load_dotenv
from langfuse import observe, get_client
# Load Langfuse Cloud credentials.
load_dotenv()
# Initialize the client.
langfuse = get_client()

@observe(name="validate-user-question")
def validate_question(question: str) -> str:
    """Validate a user-provided question."""
    if not question.strip():
        raise ValueError("Question cannot be empty.")
    return question.strip()

@observe(name="prepare-answer")
def prepare_answer(question: str) -> str:
    """Simulate preparing an AI application response."""
    return (
    f"Your question was: {question}. "
    "Langfuse Cloud tracing is working."
    )

@observe(name="first-cloud-trace")
def process_request(question: str) -> str:
    """Execute a request with nested observations."""
    clean_question = validate_question(question)
    answer = prepare_answer(clean_question)
    return answer


if __name__ == "__main__":
    result = process_request(
    "What is Langfuse?"
    )
    
print("Application response:")
print(result)
# Export buffered telemetry before exiting.
langfuse.flush()
print("Trace export completed.")