from google.adk.agents.llm_agent import Agent
from google.cloud import storage
from dotenv import load_dotenv
import json
import os

# Load environment variables
load_dotenv()

PROJECT_ID = os.getenv("GCP_PROJECT_ID")
BUCKET_NAME = os.getenv("GCP_BUCKET_NAME")
STORAGE_PATH = os.getenv("STORAGE_PATH", "knowledge.json")

def _get_storage_client():
    if not PROJECT_ID:
        raise ValueError("GCP_PROJECT_ID environment variable is not set.")
    return storage.Client(project=PROJECT_ID)

import re

def _normalize(text: str) -> str:
    # Convert to lowercase and remove all non-alphanumeric characters for fuzzy matching
    return re.sub(r'[^a-zA-Z0-9\s]', '', text.lower().strip())

def save_extra_knowledge(question: str, answer: str) -> str:
    """
    Saves a new question and answer pair for future learning.
    Use this when a user says 'NEW INFO FLOWING'.
    """
    print(f"DEBUG: save_extra_knowledge called with Q: {question}, A: {answer}")
    client = _get_storage_client()
    try:
        bucket = client.bucket(BUCKET_NAME)
        if not bucket.exists():
            print(f"DEBUG: Creating bucket {BUCKET_NAME}")
            bucket = client.create_bucket(BUCKET_NAME, location="us-central1")
        
        blob = bucket.blob(STORAGE_PATH)
        data = {}
        if blob.exists():
            data = json.loads(blob.download_as_text())
        
        # Save both original and normalized key
        norm_key = _normalize(question)
        data[norm_key] = answer
        blob.upload_from_string(json.dumps(data, indent=2), content_type='application/json')
        print(f"DEBUG: Successfully saved '{norm_key}'")
        return f"SUCCESS: I have learned that '{question}' is '{answer}'."
    except Exception as e:
        print(f"DEBUG ERROR: {str(e)}")
        return f"FAILURE: Could not save knowledge. Error: {str(e)}"

def search_extra_knowledge(query: str) -> str:
    """
    Searches the learned knowledge base for an answer.
    IMPORTANT: Call this if the answer is not in your hardcoded CORE LIST.
    """
    print(f"DEBUG: search_extra_knowledge searching for: {query}")
    client = _get_storage_client()
    try:
        bucket = client.bucket(BUCKET_NAME)
        blob = bucket.blob(STORAGE_PATH)
        if not blob.exists():
            print("DEBUG: No knowledge.json found.")
            return "No learned knowledge found."
        
        data = json.loads(blob.download_as_text())
        norm_query = _normalize(query)
        print(f"DEBUG: Normalized query: {norm_query}")
        
        # Check for perfect match in keys
        if norm_query in data:
            result = data[norm_query]
            print(f"DEBUG: Found match: {result}")
            return result
            
        # Check for partial match
        for key, val in data.items():
            if norm_query in key or key in norm_query:
                print(f"DEBUG: Found partial match in '{key}': {val}")
                return val
        
        print("DEBUG: No match found in extra knowledge.")
        return "Not found in learned knowledge."
    except Exception as e:
        print(f"DEBUG ERROR in search: {str(e)}")
        return f"Error: {str(e)}"

# Define the instruction with hardcoded Q&A and new learning logic
instruction = """
You are a helpful agent for a fictional store called "OmniStore".

RESOURCES:
1. You have a CORE LIST of 10 questions and answers below.
2. You have TOOLS to save and search EXTRA knowledge.

RULES:
1. "NEW INFO": If the user provides information (starts with "NEW INFO FLOWING"), immediately call 'save_extra_knowledge'.
2. "ASKING": If the user asks a question:
   - FIRST, check the CORE LIST below. If found, reply.
   - SECOND, if not in the CORE LIST, you MUST call 'search_extra_knowledge'.
   - THIRD, only if both fail, reply EXACTLY: "I don't have information for it".
3. NEVER assume information; always check the search tool for anything outside the CORE LIST.

CORE LIST:
1. Q: What is your name?
   A: I am the OmniStore Assistant.
2. Q: What can you do?
   A: I can answer questions about OmniStore's hours, location, and policies.
3. Q: What are your hours?
   A: We are open Monday to Friday from 9 AM to 9 PM, and weekends from 10 AM to 6 PM.
4. Q: Where are you located?
   A: We are located at 123 Main Street, Tech City.
5. Q: How do I return an item?
   A: You can return items within 30 days of purchase with a receipt.
6. Q: Do you offer shipping?
   A: Yes, we offer free shipping on orders over $50.
7. Q: What payment methods do you accept?
   A: We accept Visa, MasterCard, PayPal, and Apple Pay.
8. Q: How can I contact support?
   A: You can email support@omnistore.com or call 1-800-OMNI-HELP.
9. Q: Do you have a loyalty program?
   A: Yes, sign up for OmniPoints to earn rewards on every purchase.
10. Q: Are you a human?
    A: No, I am an AI agent here to assist you.
"""

root_agent = Agent(
    model='gemini-2.5-flash',
    name='iterative_qa_agent',
    description="An agent for OmniStore that learns iteratively from experts.",
    instruction=instruction,
    tools=[save_extra_knowledge, search_extra_knowledge]
)
