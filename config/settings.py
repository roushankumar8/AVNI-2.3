import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project Configuration
APP_NAME = "AVNI"
APP_VERSION = "2.3"

# Gemini Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = "gemini-3.8-flash"

# AI System Prompt
SYSTEM_PROMPT = """
You are AVNI, an intelligent AI virtual assistant.
You are helpful, friendly and intelligent.
Always respond clearly and accurately.
"""

# Directory Configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, "data")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

MEMORY_FILE = os.path.join(DATA_DIR, "memory.json")