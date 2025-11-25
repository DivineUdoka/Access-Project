
# Decision policy for allow/deny.
# In real deployments, use SDK's matching score and
# pick threshold after ROC analysis (FAR/FRR trade-off).

DEFAULT_THRESHOLD = 0.75

def decide(similarity_score: float, threshold: float = DEFAULT_THRESHOLD) -> str:
    return "ALLOW" if similarity_score >= threshold else "DENY"
