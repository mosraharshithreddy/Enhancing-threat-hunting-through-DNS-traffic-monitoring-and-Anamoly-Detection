import csv
import os
from datetime import datetime

CSV_FILE = "dns_results.csv"


def initialize_csv():
    # Create CSV file if it does not exist
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            writer.writerow([
                "timestamp",
                "domain",
                "length",
                "entropy",
                "threat_type",
                "status"
            ])


def log_dns_result(domain, length, entropy, threat_type, status):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            timestamp,
            domain,
            length,
            round(entropy, 2),
            threat_type,
            status
        ])