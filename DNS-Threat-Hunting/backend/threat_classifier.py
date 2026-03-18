def classify(features):

    length = features["length"]
    entropy = features["entropy"]

    if length >= 50:
        return "Possible DNS Tunneling"

    if entropy >= 3.8:
        return "DGA / Malware-like Domain"

    return "Benign"