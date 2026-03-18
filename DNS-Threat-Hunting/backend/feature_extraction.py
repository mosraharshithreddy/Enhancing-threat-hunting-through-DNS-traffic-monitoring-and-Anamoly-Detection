import math
from collections import Counter

def calculate_entropy(domain):
    counter = Counter(domain)
    length = len(domain)

    entropy = 0
    for count in counter.values():
        p = count / length
        entropy -= p * math.log2(p)

    return entropy

def extract_features(domain):
    return {
        "length": len(domain),
        "entropy": calculate_entropy(domain)
    }