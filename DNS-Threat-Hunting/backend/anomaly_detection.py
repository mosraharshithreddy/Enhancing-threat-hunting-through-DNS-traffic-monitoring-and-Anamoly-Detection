# Simple statistical anomaly detector (stable, no ML confusion)

def is_anomalous(features):
    length = features["length"]
    entropy = features["entropy"]

    # Rule 1: High entropy domains (DGA-like)
    if entropy >= 3.8:
        return True

    # Rule 2: Extremely long domains (DNS tunneling)
    if length >= 50:
        return True

    return False
