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

print("=== LINKS RELACIONADOS A LOAD BALANCER ===")

count = 0

for link in soup.find_all("a", href=True):
    href = link["href"]
    text = link.get_text(" ", strip=True)

    value = f"{href} {text}".lower()

    if (
        "elasticloadbalancing" in value
        or "loadbalancing" in value
        or "elb" in value
    ):
        count += 1
        print(f"{count:02d}")
        print("TEXT :", text)
        print("HREF :", href)
        print()
