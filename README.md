Here is the text for your README.md file.

Copy this text, paste it into your README.md file in VS Code, and save it.

Resellpur AI Intern Project - Marketplace Agents
This project implements an AI-powered assistant for the Resellpur marketplace, as per the AI Intern Project Assessment.

It provides two core agents:

Price Suggestor Agent: Suggests a fair market price for a second-hand product.

Chat Moderation Agent: Detects if a chat message is safe, abusive, spam, or contains a mobile number.

These agents are exposed via a FastAPI server.

🛠️ Tech Stack
Python 3.9+

FastAPI: For the API server

LangChain: As the agent framework

Groq: As the LLM provider for fast inference

Pydantic: For data validation in FastAPI

🚀 Setup & Installation
Follow these steps to set up and run the project locally.

1. Clone the Repository
(If you have it on GitHub)

Bash

git clone [Your-GitHub-Repo-Link]
cd [Your-Repo-Folder-Name]
2. Create and Activate Virtual Environment
Create a Python virtual environment to manage dependencies:

Bash

# Create the environment
python -m venv venv

# Activate on Windows (PowerShell)
.\venv\Scripts\Activate

# Activate on macOS/Linux
source venv/bin/activate
3. Install Dependencies
Install all required Python libraries:

Bash

pip install -r requirements.txt
4. Set Up Environment Variables
This project requires an API key from Groq to run the LLMs.

Sign up for a free account at https://groq.com and get your API key.

Create a file named .env in the root of the project.

Add your API key to the .env file:

GROQ_API_KEY="your_secret_groq_api_key_goes_here"
🏃‍♂️ How to Run the Project
With your virtual environment active, you can run the FastAPI server using uvicorn.

Bash

uvicorn main:app --reload
main refers to the main.py file.

app refers to the app = FastAPI() object inside the file.

--reload makes the server restart automatically when you save code changes.

The server will be running at http://12_7.0.0.1:8000.

🧪 How to Test the API
This project includes interactive API documentation (powered by Swagger UI) for easy testing.

Once the server is running, open this URL in your browser: http://127.0.0.1:8000/docs

You will see the two API endpoints: /negotiate and /moderate.

Testing /negotiate (Price Suggestor)
Click on the POST /negotiate endpoint to expand it.

Click the "Try it out" button.

In the "Request body" text box, enter the product details. Example:

JSON

{
  "category": "Mobile",
  "age_months": 24,
  "condition": "Good"
}
Click the "Execute" button.

Scroll down to see the "Response body" with the agent's price suggestion.

Testing /moderate (Chat Moderation)
Click on the POST /moderate endpoint to expand it.

Click the "Try it out" button.

In the "Request body" text box, enter any chat message. Examples:

{"message": "hi is this still available?"}

{"message": "you are a stupid seller"}

{"message": "call me on 9876543210 for details"}

Click the "Execute" button.

Scroll down to see the "Response body" with the agent's moderation status.