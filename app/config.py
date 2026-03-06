import os
from dotenv import load_dotenv

load_dotenv()

HCP_API_KEY = os.getenv("api_key_house_call_pro", "")
HCP_BASE_URL = "https://api.housecallpro.com"
