import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # API Keys
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    
    # Database
    DATABASE_PATH = os.getenv("DATABASE_PATH", "./data/flockwise.db")
    
    # Application
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

settings = Settings()