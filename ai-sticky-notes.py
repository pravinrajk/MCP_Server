from pathlib import Path
from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP("ai-sticky-notes")

NOTES_DIR = Path.home() / "Library" / "Application Support" / "ai-sticky-notes"
NOTES_FILE = NOTES_DIR / "notes.txt"

def ensure_file():
    NOTES_DIR.mkdir(parents=True, exist_ok=True)
    NOTES_FILE.touch(exist_ok=True)

@mcp.tool()
def add_note(message: str) -> str:
    """
    Append an new note to the sticky note file.

    Args: 
        message(str): The note content to be added. 

    Returns: 
        str: confirmation message indicating the note was saved.
    """
    ensure_file()
    with open(NOTES_FILE, "a") as f:
        f.write(message + "\n")
    return "Note saved!"

@mcp.resource("notes://latest")
def get_latest_notes() -> str:
    ensure_file()
    with open(NOTES_FILE, "r") as f:
        lines = f.readline()
    return lines[-1].strip() if lines else "No notes yet"

@mcp.prompt()
def note_summary_prompt() -> str:
    ensure_file()
    with open(NOTES_FILE, "r") as f:
        content = f.read().strip()
    if not content:
        return "There is no notes yet"
    return f"Summarize the current notes: {content}"
