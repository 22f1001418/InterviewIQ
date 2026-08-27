# tools.py -- YOUR TASK
# ============================================================
#  Three evaluation "tools" the agent will call on a candidate's
#  interview answer. Keep the logic rule-based (plain string /
#  keyword checks) -- no ML needed.
#
#  Each function must return a dict (not a string) -- agent.py
#  needs the raw values to build the final report (e.g. to work
#  out which answer was the weakest), and will serialize your
#  dict to JSON itself before sending it back to the model.
#
#  Design decisions (what counts as a filler word, what signals
#  a STAR stage, exactly which keys your dict has) are up to
#  you, with one constraint: score_relevance's dict must include
#  a numeric 0-100 score, since the final report ranks questions
#  by it. Keep each function's parameters as given below, since
#  agent.py calls these by name.
# ============================================================


def detect_filler_words(answer: str) -> dict:
    """Flag filler words (e.g. "um", "like", "basically") in a candidate's answer."""
    pass


def check_star_structure(answer: str) -> dict:
    """Check whether a behavioral answer covers Situation, Task, Action, and Result."""
    pass


def score_relevance(answer: str, expected_keywords: list) -> dict:
    """Score (0-100) how many of the expected concepts/keywords appear in the answer."""
    pass
