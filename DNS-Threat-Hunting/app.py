from flask import Flask, render_template
import threading
from datetime import datetime

from backend.dns_capture import capture_dns
from backend.feature_extraction import extract_features
from backend.anomaly_detection import is_anomalous
from backend.threat_classifier import classify
from csv_logger import initialize_csv, log_dns_result

app = Flask(__name__)
records = []

# create CSV file
initialize_csv()


def dns_pipeline(domain):

    features = extract_features(domain)
    threat = classify(features)
    anomalous = is_anomalous(features)

    status = "ANOMALOUS" if anomalous else "BENIGN"

    record = {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "domain": domain,
        "length": features["length"],
        "entropy": features["entropy"],
        "threat": threat,
        "status": status
    }

    records.append(record)

    if len(records) > 200:
        records.pop(0)

    # write to csv
    log_dns_result(
        domain,
        features["length"],
        features["entropy"],
        threat,
        status
    )

    print("[DNS]", domain, status)


@app.route("/")
def dashboard():
    return render_template("index.html", records=records)


def start_sniffing():
    capture_dns(dns_pipeline)


if __name__ == "__main__":

    print("Starting DNS Threat Hunting System...")

    sniff_thread = threading.Thread(target=start_sniffing)
    sniff_thread.daemon = True
    sniff_thread.start()

    app.run(host="0.0.0.0", port=5000, debug=True)