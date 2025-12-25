
import os
from google.genai import Client

def list_models():
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in environment variables.")
        return

    client = Client(api_key=api_key)
    try:
        print("Fetching available models...")
        for model in client.models.list(config={"query_base": True}):
            # Just print the name and display name if available
            print(f"Name: {model.name}")
            try:
                print(f"Display Name: {model.display_name}")
            except:
                pass
            print("-" * 20)
    except Exception as e:
        print(f"Error listing models: {e}")

if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    list_models()
