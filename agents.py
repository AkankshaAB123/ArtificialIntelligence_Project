import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

# Load environment variables from .env file
# This line finds your .env file and loads the GROQ_API_KEY
load_dotenv()

def get_price_suggestion(category: str, age_months: int, condition: str):
    """
    Agent 1: Suggests a price for a second-hand item using an LLM.
    """
    
    # Initialize the LLM (using the active model from your screenshot)
    llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0)
    
    # Define the prompt template
    prompt_template = """
    You are an expert price suggestion agent for 'Resellpur', a second-hand marketplace. 
    Your goal is to suggest a fair market price range (in INR) for a product based on its details.

    **Product Details:**
    * Category: {category}
    * Age: {age_months} months
    * Condition: {condition}

    **Instructions:**
    1. Base your reasoning on general depreciation rules (e.g., phones lose 35-45% value after 24 months, laptops lose 40-50% after 36 months).
    2. You MUST reply **only** with a valid JSON object matching this exact format:
    
    {{
      "fair_price_range": "₹XX,XXX - ₹YY,YYY",
      "reasoning": "Your brief reasoning here."
    }}
    """
    
    prompt = ChatPromptTemplate.from_template(prompt_template)
    
    # Define the JSON output parser
    output_parser = JsonOutputParser()
    
    # Create the chain: prompt -> llm -> output_parser
    chain = prompt | llm | output_parser
    
    print("Calling Price Suggestor Agent...")
    # Invoke the chain with the input details
    result = chain.invoke({
        "category": category,
        "age_months": age_months,
        "condition": condition
    })
    
    return result

def moderate_chat_message(message: str):
    """
    Agent 2: Moderates a chat message using an LLM.
    """
    
    # Initialize the LLM (using the active model from your screenshot)
    llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0)
    
    # Define the prompt template
    prompt_template = """
    You are a chat moderation agent for a marketplace. Analyze the following message and classify it.

    **Message:**
    "{message}"

    **Classification Rules:**
    1. "Abusive": Contains insulting language, profanity, or hate speech.
    2. "Spam": Contains spammy links or clear scam attempts.
    3. "Mobile Number": Contains a 10-digit phone number (e.g., 9876543210).
    4. "Safe": The message is a normal, safe conversation.

    You MUST reply **only** with a valid JSON object matching this exact format:
    
    {{
      "status": "Safe | Abusive | Spam | Mobile Number",
      "reason": "Brief reason for your classification."
    }}
    """
    
    prompt = ChatPromptTemplate.from_template(prompt_template)
    
    # Define the JSON output parser
    output_parser = JsonOutputParser()
    
    # Create the chain
    chain = prompt | llm | output_parser
    
    print(f"\nCalling Chat Moderation Agent for message: '{message}'")
    # Invoke the chain
    result = chain.invoke({"message": message})
    
    return result

# This block allows you to test the file directly
if __name__ == "__main__":
    
    # --- Test Agent 1 ---
    # Get input from the dataset (iPhone 12)
    product_details = {
        "category": "Mobile",
        "age_months": 24,
        "condition": "Good"
    }
    price_suggestion = get_price_suggestion(**product_details)
    print("\n--- Price Suggestor Output ---")
    print(price_suggestion)
    
    # --- Test Agent 2 ---
    # Test 1: Abusive message
    msg_abusive = "you are a stupid seller"
    moderation_result = moderate_chat_message(msg_abusive)
    print("\n--- Chat Moderation Output (Abusive) ---")
    print(moderation_result)
    
    # Test 2: Mobile number message
    msg_phone = "hi call me on 9876543210 for details"
    moderation_result = moderate_chat_message(msg_phone)
    print("\n--- Chat Moderation Output (Mobile Number) ---")
    print(moderation_result)
    
    # Test 3: Safe message
    msg_safe = "Is this still available?"
    moderation_result = moderate_chat_message(msg_safe)
    print("\n--- Chat Moderation Output (Safe) ---")
    print(moderation_result)