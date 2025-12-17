# Check for conflicting NSG rules
conflicting_rules = []
for rule1 in security_rules:
    for rule2 in security_rules:
        if rule1.name != rule2.name:
            # Check for conflicting source, destination, port range
            if (rule1.source_address_prefix == rule2.source_address_prefix and
                rule1.destination_address_prefix == rule2.destination_address_prefix and
                rule1.destination_port_range == rule2.destination_port_range):
                # If one rule allows and the other denies, it's a conflict
                if rule1.access != rule2.access:
                    conflicting_rules.append((rule1, rule2))
for rule1, rule2 in conflicting_rules:
    print(f"Conflict detected between rules {rule1.name} and {rule2.name}")
