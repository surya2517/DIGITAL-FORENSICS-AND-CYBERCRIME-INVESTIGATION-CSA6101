from collections import Counter
from urllib.parse import urlparse

history = [
    "https://example.com/home", "https://example.com/news",
    "http://login-verify-account.example", "https://college.edu",
    "http://login-verify-account.example"
]
counts = Counter(urlparse(url).netloc for url in history)
print("Frequently visited websites")
for site, count in counts.most_common():
    print(site, ":", count)
print("\\nSuspicious URL review")
for url in history:
    if "verify" in url.lower() or "login-" in url.lower() or url.startswith("http://"):
        print("REVIEW:", url)
