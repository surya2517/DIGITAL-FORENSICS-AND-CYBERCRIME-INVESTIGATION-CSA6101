emails = [
    ("security@paypa1-support.com", "Urgent account suspended", "Click here to verify your password"),
    ("teacher@college.edu", "Lab timetable", "The practical exam is on Monday")
]
indicators = ["urgent", "verify", "password", "click here", "suspended", "login"]
for sender, subject, body in emails:
    text = (sender + " " + subject + " " + body).lower()
    hits = [word for word in indicators if word in text]
    print("\\nSender:", sender)
    print("Subject:", subject)
    print("Indicators:", ", ".join(hits) if hits else "None")
    print("Assessment:", "POSSIBLE PHISHING" if len(hits) >= 2 else "No strong indicators")
