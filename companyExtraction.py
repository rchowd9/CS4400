import re

# Pattern: word(s) followed by common corporate suffixes
company_pattern = re.compile(
    r'\b(?:[\w\-]+(?:\.\d+)?[\w\-]*)\s*(?:Inc\.|Ltd\.|Corp\.|LLC\.|Pvt\.? Ltd\.|Co\.|Holdings|Group)\b',
    re.IGNORECASE
)
