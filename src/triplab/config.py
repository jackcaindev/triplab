import os
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("TRIPLAB_MODEL", "anthropic/claude-sonnet-5")
MAX_ITER = int(os.getenv("TRIPLAB_MAX_ITER", "6"))
MAX_RPM = int(os.getenv("TRIPLAB_MAX_RPM", "10"))
SEARCH_RESULTS = int(os.getenv("TRIPLAB_SEARCH_RESULTS", "5"))