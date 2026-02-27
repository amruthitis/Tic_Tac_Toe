from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv()
url = os.getenv("DATABASE_URL")
key = os.getenv('DATABASE_KEY')

supabase: Client = create_client(url,key)


