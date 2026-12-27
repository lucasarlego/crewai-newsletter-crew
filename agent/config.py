"""Only place that reads environment variables."""

import os
import tempfile
from pathlib import Path

# CrewAI writes small databases while it runs. Keep them out of the user's home folder.
os.environ.setdefault("CREWAI_STORAGE_DIR", str(Path(tempfile.gettempdir(), "crewai-newsletter-crew")))
# No question at the end of a run, in the terminal, about sending it to CrewAI AMP.
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")

MODEL = os.getenv("CREW_MODEL", "gemini/gemini-3.1-flash-lite")
