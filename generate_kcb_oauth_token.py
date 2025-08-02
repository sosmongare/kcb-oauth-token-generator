import os
import requests
import base64
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def generate_token():
    """
    Generate OAuth token using client credentials flow from .env variables.
    """
    # Get credentials from .env
    consumer_key = os.getenv("CONSUMER_KEY")
    consumer_secret = os.getenv("CONSUMER_SECRET")
    token_url = os.getenv("TOKEN_URL")

    if not all([consumer_key, consumer_secret, token_url]):
        raise ValueError("Missing required environment variables. Check .env file.")

    # Create Basic Auth header
    credentials = f"{consumer_key}:{consumer_secret}"
    encoded_credentials = base64.b64encode(credentials.encode('utf-8')).decode('utf-8')
    auth_header = f"Basic {encoded_credentials}"

    # Request token
    response = requests.post(
        token_url,
        headers={
            'Authorization': auth_header,
            'Content-Type': 'application/x-www-form-urlencoded'
        },
        data={'grant_type': 'client_credentials'}
    )

    return response.json()

if __name__ == "__main__": 
    try:
        token_response = generate_token()
        print("Token generated successfully:")
        print(token_response)
    except Exception as e:
        print(f"Error generating token: {e}")