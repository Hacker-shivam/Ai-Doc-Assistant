import re

def parse_lab_text(text):
    parsed = {}
    patterns = {
        'hemoglobin': r'(?:Hemoglobin|Hb)\s*[:\-]?\s*([0-9]+\.?[0-9]*)',
        'wbc': r'(?:WBC|White Blood Cells)\s*[:\-]?\s*([0-9]+\.?[0-9]*)',
        'glucose': r'(?:Glucose|Fasting glucose|Blood glucose)\s*[:\-]?\s*([0-9]+\.?[0-9]*)',
    }
    for key, pat in patterns.items():
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            parsed[key] = float(m.group(1))
    # flag abnormal
    ranges = {'hemoglobin': (12.0, 16.0), 'wbc': (4.0, 11.0), 'glucose': (70, 110)}
    flags = {}
    for k, val in parsed.items():
        lo, hi = ranges.get(k, (None, None))
        if lo is not None:
            flags[k] = 'low' if val < lo else ('high' if val > hi else 'normal')
    return {'values': parsed, 'flags': flags}
