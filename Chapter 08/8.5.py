import boto3
def check_security_groups():
    ec2 = boto3.client('ec2')
    security_groups = ec2.describe_security_groups()
    for sg in security_groups['SecurityGroups']:
        print(f"Security Group: {sg['GroupName']}")
        for rule in sg['IpPermissions']:
            for ip_range in rule.get('IpRanges', []):
                if ip_range['CidrIp'] == "0.0.0.0/0":
                    print(f"  Warning: Rule allows access from 0.0.0.0/0 on port {rule.get('FromPort', 'Any')}.")
check_security_groups()
