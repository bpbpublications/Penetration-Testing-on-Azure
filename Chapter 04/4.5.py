# Check   for rules allowing unrestricted lateral movement
for rule in security_rules:
    if rule.source_address_prefix == "VirtualNetwork" and rule.destination_address_prefix == "VirtualNetwork":
        print(f"Rule {rule.name} allows traffic between subnets.")
        if "*" in rule.destination_port_range:
            print(f"Warning: Rule {rule.name} allows unrestricted lateral movement on any port!\n")
