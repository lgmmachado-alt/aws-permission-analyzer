import requests
from bs4 import BeautifulSoup

URL = (
    "https://docs.aws.amazon.com/"
    "service-authorization/latest/reference/"
    "reference_policies_actions-resources-contextkeys.html"
)

response = requests.get(URL, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

matches = []

for a in soup.find_all("a", href=True):
    href = a["href"]
    text = a.get_text(" ", strip=True)

    value = f"{href} {text}".lower()

    if (
        "elasticloadbalancing" in value
        or "loadbalancing" in value
        or "elb" in value
    ):
        matches.append((text, href))

print(f"Encontrados: {len(matches)}\n")

for text, href in matches:
    print(f"{text}\n  {href}\n")
