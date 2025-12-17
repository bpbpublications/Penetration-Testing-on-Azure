# Check for misaligned NSG rule priorities
sorted_rules = sorted(security_rules, key=lambda r: r.priority)
previous_rule = None
for rule in sorted_rules:
    if previous_rule and rule.access == "Deny" and previous_rule.access == "Allow":
        print(f"Misaligned rule priorities detected:")
        print(f"Allow rule ({previous_rule.name}) has lower priority than Deny rule ({rule.name})")
    previous_rule = rule
