# Retrieve VPN Gateway configuration for access control testing
acl_rules = vpn_gateway.vpn_client_configuration.vpn_client_root_certificates
# Check if authorized IP ranges are properly configured
authorized_ips = ["203.0.113.5", "198.51.100.10"]
for rule in acl_rules:
    if rule.public_cert_data not in authorized_ips:
        print(f"Warning: Unauthorized IP address {rule.public_cert_data} found in VPN Gateway ACL.")
