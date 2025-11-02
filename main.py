from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# Import your agent functions from agents.py
try:
    from agents import get_price_suggestion, moderate_chat_message
except ImportError:
    print("Error: Could not import agent functions from agents.py.")
    print("Make sure the file exists and the function names are correct.")
    # Define dummy functions to allow the server to start for debugging
    def get_price_suggestion(*args, **kwargs):
        return {"error": "Price agent not loaded."}
    def moderate_chat_message(*args, **kwargs):
        return {"error": "Moderation agent not loaded."}

# Initialize the FastAPI app
app = FastAPI(
    title="Resellpur AI Agents API",
    description="API for Price Suggestion and Chat Moderation Agents."
)

# --- Define Request Models ---
# Pydantic models define the expected JSON body for POST requests

class PriceInput(BaseModel):
    category: str
    age_months: int
    condition: str
    # Example: {"category": "Mobile", "age_months": 24, "condition": "Good"}

class ModerateInput(BaseModel):
    message: str
    # Example: {"message": "hi is this available?"}


# --- API Endpoints ---

@app.get("/")
def read_root():
    """
    A simple root endpoint to check if the server is running.
    """
    return {"message": "Welcome to the Resellpur AI Agents API!"}


@app.post("/negotiate")
def negotiate_price(item: PriceInput):
    """
    Agent 1: Price Suggestor Endpoint.
    Takes product details and returns a price suggestion.
    """
    print(f"Received request for /negotiate: {item}")
    # Call your agent function
    suggestion = get_price_suggestion(
        category=item.category,
        age_months=item.age_months,
        condition=item.condition
    )
    return suggestion


@app.post("/moderate")
def moderate_chat(chat: ModerateInput):
    """
    Agent 2: Chat Moderation Endpoint.
    Takes a chat message and returns a moderation status.
    """
    print(f"Received request for /moderate: {chat.message}")
    # Call your agent function
    moderation = moderate_chat_message(
        message=chat.message
    )
    return moderation


# This block allows you to run the server directly using: python main.py
if __name__ == "__main__":
    print("Starting FastAPI server at http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000)