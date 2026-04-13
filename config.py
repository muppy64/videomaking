import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Project Info
BASE_DIR = Path(__file__).parent
SCRIPTS_DIR = BASE_DIR / "scripts"
ASSETS_DIR = BASE_DIR / "assets"
DRAFTS_DIR = BASE_DIR / "drafts"

# Ensure directories exist
for d in [SCRIPTS_DIR, ASSETS_DIR, DRAFTS_DIR]:
    d.mkdir(exist_ok=True)

# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# CapCut Paths
CAPCUT_DRAFT_PATH = Path(os.getenv("CAPCUT_DRAFT_PATH", ""))
CACHE_PATH = Path(os.getenv("CACHE_PATH", ""))

# Default Settings
DEFAULT_VIDEO_RATIO = "9:16"  # Shorts/TikTok
DEFAULT_FPS = 30
