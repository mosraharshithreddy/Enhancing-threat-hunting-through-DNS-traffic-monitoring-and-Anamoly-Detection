from scapy.all import sniff, DNS


def capture_dns(callback):

    def process(packet):
        try:
            # Check if packet contains DNS query
            if packet.haslayer(DNS) and packet[DNS].qd:
                domain = packet[DNS].qd.qname.decode(errors="ignore").rstrip(".")

                # Send domain to the pipeline
                callback(domain)

        except Exception as e:
            print("DNS Capture Error:", e)

    # Capture DNS packets (UDP port 53)
    sniff(filter="udp port 53", prn=process, store=False)