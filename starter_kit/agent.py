# agent.py -- YOUR TASK
# ============================================================
#  InterviewIQ -- the Agent
#  Build a tool-calling agent for InterviewIQ that:
#    1. evaluates a candidate's answer using tools.py, and
#    2. remembers every turn, so it can answer meta-questions
#       like "how am I doing so far?" / "what's my weakest
#       area?" using the WHOLE session, not just the last turn.
#
#  You've already built this shape of loop before (Class 2's
#  agent.py: think -> maybe call a tool -> observe -> answer).
#  This file gives you the setup and the tool menu; the loop,
#  the memory, and the report logic are on you.
#
#  Note: tools.py now returns dicts, not strings. The OpenAI API
#  requires a *string* for a tool result message's content, so
#  you'll need to json.dumps() a dict before sending it back.
# ============================================================

import os, json
from dotenv import load_dotenv, find_dotenv
from openai import OpenAI
from tools import detect_filler_words, check_star_structure, score_relevance

load_dotenv(find_dotenv(), override=True)

# ---- Provider switch (same idea as Class 3) --------------------------------
PROVIDER = "groq"   # "groq" (free) or "openai"

if PROVIDER == "groq":
    MODEL = "llama-3.3-70b-versatile"
    client = OpenAI(api_key=os.getenv("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1")
else:
    MODEL = "gpt-4o-mini"
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---- Tool schema (the "menu" the model reads) ------------------------------
# Given, since getting this JSON exactly right isn't the point of the
# exercise -- deciding what to do with it is. Read the "description"
# fields: that's what the model uses to decide when to call each tool.
TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "detect_filler_words",
            "description": "Count filler words (um, like, basically, etc.) in a candidate's answer.",
            "parameters": {
                "type": "object",
                "properties": {"answer": {"type": "string"}},
                "required": ["answer"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_star_structure",
            "description": "Check whether a behavioral answer covers Situation, Task, Action, Result.",
            "parameters": {
                "type": "object",
                "properties": {"answer": {"type": "string"}},
                "required": ["answer"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "score_relevance",
            "description": "Score how many expected keywords/concepts for the question appear in the answer.",
            "parameters": {
                "type": "object",
                "properties": {
                    "answer": {"type": "string"},
                    "expected_keywords": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["answer", "expected_keywords"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "generate_final_report",
            "description": "Summarise the whole interview session so far, including the weakest area. Call this whenever the candidate asks how they're doing, what their weakest area is, or for an overall report -- at any point in the session, not only at the end.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

SYSTEM_PROMPT = """You are InterviewIQ, an AI mock-interview coach.
For every candidate answer, call the relevant evaluation tools
(filler words, STAR structure, relevance) before giving feedback.
Keep feedback short, specific, and encouraging.
If the candidate asks how they're doing, what their weakest area is,
or for an overall report -- at any point in the session -- call
generate_final_report and answer using what it returns."""


# TODO: some way to remember what's happened so far in this session
# (each turn's question, answer, and tool results), so
# generate_final_report() below has something to work with.


def generate_final_report(_args=None):
    """Summarise the session so far. Must do more than list raw tool
    output -- it should also work out and name the WEAKEST area (e.g.
    the question with the lowest relevance score), not just recap
    everything evenly. Called by the agent, not directly by the UI/CLI."""
    pass


# TODO: build the mapping from tool name (as it appears in TOOLS_SCHEMA)
# to the actual Python function that should run -- three live in tools.py,
# the fourth is generate_final_report above.
TOOL_FUNCTIONS = {}


def run_turn(question: str, answer: str, expected_keywords: list):
    """One interview turn: candidate answers `question`; the agent evaluates it.

    Send the question + answer + tool menu to the model. If it asks for
    tool(s), run them for real -- remember each tool's dict result so you
    can store it in memory, and json.dumps() it before sending it back as
    the tool message's content. Then get the model's final feedback, make
    sure this turn is recorded in memory, and return the feedback text.
    """
    pass


def ask_agent(user_message: str):
    """Free-form entry point for meta-questions ("how am I doing so far?",
    "what's my weakest area?") that aren't tied to a specific interview_bank
    question -- used by memory_check.py and the Gradio app's "ask the coach"
    box. Should reuse the same tools and the same session memory as
    run_turn, so the model can call generate_final_report on it."""
    pass


def ask_for_final_report():
    """A direct call the CLI/UI can use at the end of the mock interview."""
    return generate_final_report()
