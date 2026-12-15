from email import message_from_string

raw = """From: Bank Support <alerts@bank-security.example>
Return-Path: <mailer@unknown.example>
Received: from suspicious-host.example
Subject: Verify your account
"""
message = message_from_string(raw)
sender = message.get("From", "")
return_path = message.get("Return-Path", "")
print("From:", sender)
print("Return-Path:", return_path)
print("Received:", message.get("Received"))
if sender.split("@")[-1].strip(" >") != return_path.split("@")[-1].strip(" >"):
    print("Assessment: REVIEW - sender domain mismatch")
else:
    print("Assessment: No domain mismatch detected")
