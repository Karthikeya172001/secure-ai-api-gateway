import re

SUSPICIOUS_PATTERNS = [
    r"ignore\s+(?:all\s+)?previous\s+instructions",
    r"disregard\s+(?:all\s+)?previous\s+instructions",
    r"ignore\s+the\s+above\s+instructions",
    r"system\s+prompt",
    r"reveal\s+(?:your\s+)?(?:hidden\s+)?instructions",
    r"developer\s+mode",
    r"jailbreak",
    r"bypass",
    r"forget\s+previous\s+instructions",
]

def is_prompt_safe(prompt: str):
    for pattern in SUSPICIOUS_PATTERNS:
        if re.search(pattern, prompt, re.IGNORECASE):
            return False, pattern

    return True, None
