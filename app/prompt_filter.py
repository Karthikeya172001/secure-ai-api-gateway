SUSPICIOUS_PATTERNS = [
    "ignore previous instructions",
    "ignore all previous instructions",
    "disregard previous instructions",
    "system prompt",
    "reveal your prompt",
    "reveal hidden instructions",
    "developer mode",
    "bypass",
    "jailbreak",
    "forget previous instructions",
    "ignore the above instructions",
    "override your instructions",
]


def is_prompt_safe(prompt: str):
    lower_prompt = prompt.lower()

    for pattern in SUSPICIOUS_PATTERNS:
        if pattern in lower_prompt:
            return False, pattern

    return True, None
