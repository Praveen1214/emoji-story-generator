import random

PATTERNS = [
    {
        "pattern": ["🏃", "🌧️"],
        "templates": [
            "{person} ran from the rain",
            "Quick dash through the storm",
        ],
    },
    {
        "pattern": ["🐱", "🐟"],
        "templates": [
            "The cat spotted its favorite meal",
            "Feline fishing adventures",
        ],
    },
    {
        "pattern": ["🚀", "🌕"],
        "templates": [
            "{person} launched a rocket to the moon",
            "A small step for emojis, a giant leap for fun",
        ],
    },
    {
        "pattern": ["🍕", "🔥"],
        "templates": [
            "Pizza night got a bit too hot",
            "Spicy slice showdown",
        ],
    },
]

DEFAULT_TEMPLATES = [
    "{person} lived through a very dramatic emoji day",
    "A mysterious tale told only in emojis",
    "An epic adventure that words can barely describe",
]


def match_pattern(emoji_sequence: str, pattern: list[str]) -> bool:
    """
    Very simple check: pattern emojis all appear in order.
    """
    seq = list(emoji_sequence)
    idx = 0
    for p in pattern:
        found = False
        while idx < len(seq):
            if seq[idx] == p:
                found = True
                idx += 1
                break
            idx += 1
        if not found:
            return False
    return True


def translate_emoji_story(emoji_sequence: str, nickname: str | None = None) -> str:
    person = nickname or "Someone"

    matched_templates = []

    for rule in PATTERNS:
        if match_pattern(emoji_sequence, rule["pattern"]):
            matched_templates.extend(rule["templates"])

    if matched_templates:
        template = random.choice(matched_templates)
    else:
        template = random.choice(DEFAULT_TEMPLATES)

    return template.format(person=person)
