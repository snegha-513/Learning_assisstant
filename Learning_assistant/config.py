import os
from dotenv import load_dotenv

load_dotenv()  # loads .env file for local use

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = "gpt-4o-mini"
