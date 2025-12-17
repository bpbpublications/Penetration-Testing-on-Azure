import re

content = open('source_code.py').read()
matches = re.findall(r'Ocp-Apim-Subscription-Key\s*=\s*["\'](.*?)["\']', content)

if matches:
    print("Potential API keys found:", matches)
