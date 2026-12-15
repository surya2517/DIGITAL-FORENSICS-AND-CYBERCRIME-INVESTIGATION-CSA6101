domains = [
    "college.edu",
    "secure-account-verify-login.example",
    "google.com",
    "free-prize-winner-login.example"
]
keywords = ("verify", "login", "prize", "secure-account")
for domain in domains:
    score = sum(word in domain.lower() for word in keywords)
    if len(domain) > 30:
        score += 1
    if domain.count("-") >= 3:
        score += 1
    print(domain, "->", "SUSPICIOUS - REVIEW" if score >= 2 else "No basic warning")
