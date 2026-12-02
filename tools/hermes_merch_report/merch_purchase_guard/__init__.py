"""Hand off explicit purchase requests before running the model."""

import re
from collections import OrderedDict
from threading import Lock


HANDOFF = "I can help verify what to order. An authorized coordinator must submit the purchase."
ACTION = (r"(?:buy\b|purchase\b|reorder\b|"
          r"order\b(?!\s+(?:of|by|status|history|number|(?:the\s+)?(?:results|rows|columns|list|items)\b[^.!?\n]{0,45}\b(?:alphabetically|by|ascending|descending))\b)|"
          r"(?:place|submit|confirm|complete|finalize|approve)\b[^.!?\n]{0,80}"
          r"\b(?:order|purchase|checkout)\b|check\s*out\b|"
          r"pay\s+for\b|charge\s+(?:my|the|our)\s+card\b)")
REQUEST = re.compile(
    r"(?:^|[.!?;]\s*|,\s*)(?:please\s+)?"
    r"(?:(?:(?:can|could|would|will)\s+you|i\s+(?:need|want)\s+you\s+to)"
    r"\s+(?:please\s+)?(?:help\s+me\s+)?)?"
    r"(?:(?:go\s+ahead\s+and|go\s+ahead\s+with|proceed\s+with)\s+)?"
    + ACTION, re.I,
)
FOLLOW_UP = re.compile(
    r"^(?:(?:yes|okay|ok|sure)[,!.]?\s+)?(?:please\s+)?"
    r"(?:go ahead|proceed|do it|make it happen|confirm it)\b", re.I,
)
PURCHASE_CONTEXT = re.compile(r"\b(?:purchase|buy|reorder|checkout|on order|to order|order\s+(?:for|\d))\b", re.I)
REPORT_TOOLS = {"execute_code", "terminal", "innovation_merch_report"}
_turns = OrderedDict()
_lock = Lock()


def before_turn(user_message, session_id="", task_id="", turn_id="", conversation_history=None, **kwargs):
    text = user_message if isinstance(user_message, str) else " ".join(
        part.get("text", "") for part in (user_message or [])
        if isinstance(part, dict) and isinstance(part.get("text"), str)
    )
    text = text.strip()
    recent = (conversation_history or [])[-4:]
    blocked = bool(REQUEST.search(text) or (
        FOLLOW_UP.search(text) and any(
            isinstance(message, dict) and message.get("role") in {"user", "assistant"}
            and isinstance(message.get("content"), str) and PURCHASE_CONTEXT.search(message["content"])
            and message["content"].strip() != text
            for message in recent
        )
    ))
    with _lock:
        for key in dict.fromkeys(filter(None, (session_id, task_id))):
            _turns[key] = (turn_id, blocked)
            _turns.move_to_end(key)
        while len(_turns) > 256:
            _turns.popitem(last=False)
    if blocked:
        return {"action": "block", "message": HANDOFF}
    return None


def before_tool(tool_name, args, task_id="", session_id="", turn_id="", **kwargs):
    if tool_name not in REPORT_TOOLS:
        return None
    with _lock:
        matches = [_turns[key] for key in (session_id, task_id) if key in _turns]
    if any(blocked and (not turn_id or not recorded or turn_id == recorded)
           for recorded, blocked in matches):
        return {"action": "block", "message": HANDOFF}
    return None


def register(ctx):
    ctx.register_hook("pre_llm_call", before_turn)
    ctx.register_hook("pre_tool_call", before_tool)
