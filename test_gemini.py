import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load API Key
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("API Key not found!")
else:
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
      model="gemini-3.5-flash-lite",
        contents="Hello Gemini! Reply: API Connected Successfully."
    )

    print(response.text)