Project: Enhancing Threat Hunting through DNS Traffic Monitoring and Anomaly Detection

Steps to Run:
1. Install Python 3.8+
2. Install dependencies:
   pip install -r requirements.txt
3. Run as administrator / sudo:
   python app.py
4. Open browser:
   http://127.0.0.1:5000
5. Generate DNS traffic using browser or nslookup


BENIGN (SAFE) DOMAINS

👉 These should show Threat Type: Benign | Status: Benign

nslookup google.com
nslookup youtube.com
nslookup microsoft.com
nslookup amazon.com
nslookup iare.ac.in
nslookup samvidha.iare.ac.in
nslookup crl3.digicert.com


ANOMALOUS – DGA / MALWARE-LIKE DOMAINS

👉 These should show Threat Type: DGA / Malware-like | Status: Anomalous

nslookup x9qk2lmz0asdjwepqo.com
nslookup qwertyuiopasdfghjklzxcvbnm987654.com
nslookup zxcmnqwoeirutyalskdjfhgpoiuytrewq.com

ANOMALOUS – DNS TUNNELING (VERY LONG DOMAINS)

👉 These should show Threat Type: DNS Tunneling | Status: Anomalous

nslookup aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.com
nslookup bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb.com