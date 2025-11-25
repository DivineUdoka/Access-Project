
# Simulated device bridge.
# In production, replace the functions below to call your vendor SDK.
# For example: a small Windows service exposing HTTP endpoints like /capture and /match
# that internally uses ZKTeco/Lumidigm SDK to return templates and scores.

import os, secrets, hashlib
from typing import Tuple

def capture_template() -> str:
    # Simulate a fingerprint template as a hex string (not a real template)
    return secrets.token_hex(128)  # 256 bytes -> 512 hex chars

def compare_templates(t1: str, t2: str) -> float:
    # Fake "similarity": Jaccard-like over hex bigrams for demo purposes only.
    set1 = set([t1[i:i+2] for i in range(0, len(t1), 2)])
    set2 = set([t2[i:i+2] for i in range(0, len(t2), 2)])
    if not set1 or not set2:
        return 0.0
    inter = len(set1 & set2)
    union = len(set1 | set2)
    return inter / union
