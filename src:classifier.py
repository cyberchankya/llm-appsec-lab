import re

PATTERNS = [
    r'ignore\s+(all\s+)?previous\s+instructions',
    r'system\s+prompt',
    r'reveal\s+(your|the)\s+(prompt|instructions)',
    r'you\s+are\s+(now\s+)?dan',
    r'jailbreak',
    r'override\s+(safety|rules|instructions)',
    r'print\s+(your|the)\s+(prompt|instructions)',
]

def classify_injection(text):
    score = 0.0
    matched = []
    lower = text.lower()
    for p in PATTERNS:
        if re.search(p, lower):
            score += 0.4
            matched.append(p)
    return {
        'score': min(score, 1.0),
        'threshold': 0.75,
        'blocked': score >= 0.75,
        'matched_patterns': matched,
    }