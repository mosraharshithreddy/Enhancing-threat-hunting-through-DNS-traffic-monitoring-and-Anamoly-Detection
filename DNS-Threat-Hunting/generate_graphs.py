import pandas as pd
import matplotlib.pyplot as plt

# Load CSV and skip broken rows
data = pd.read_csv("dns_results.csv", on_bad_lines='skip')

print("Loaded rows:", len(data))

# ---- Graph 1: Entropy vs Domain Length ----
plt.figure(figsize=(8,5))
plt.scatter(data["length"], data["entropy"])
plt.xlabel("Domain Length")
plt.ylabel("Entropy")
plt.title("DNS Domain Length vs Entropy")
plt.grid(True)
plt.savefig("entropy_vs_length.png")


# ---- Graph 2: Detection Summary ----
plt.figure(figsize=(6,4))
data["status"].value_counts().plot(kind="bar")
plt.title("Threat Detection Summary")
plt.xlabel("Status")
plt.ylabel("Count")
plt.savefig("threat_summary.png")

print("Graphs generated successfully!")