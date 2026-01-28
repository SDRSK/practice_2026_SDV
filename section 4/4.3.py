import os
from dotenv import load_dotenv

load_dotenv()

db_url = os.getenv("DB_URL")
api_key = os.getenv("API_KEY")

print("DB URL:", db_url)
print("API KEY:", api_key)
