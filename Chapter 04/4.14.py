from scapy.all import sniff, ARP
def detect_arp_spoof(pkt):
    if ARP in pkt and pkt[ARP].op == 2:  # ARP reply
        # Check for duplicate MAC addresses
        if pkt[ARP].psrc in arp_table:
            if arp_table[pkt[ARP].psrc] != pkt[ARP].hwsrc:
                print(f"Possible ARP spoofing detected! {pkt[ARP].psrc} is now mapped to {pkt[ARP].hwsrc}")
        else:
            arp_table[pkt[ARP].psrc] = pkt[ARP].hwsrc
# ARP table to track IP-to-MAC mappings
arp_table = {}
# Sniff ARP packets and detect spoofing
sniff(filter="arp", prn=detect_arp_spoof, store=0)
