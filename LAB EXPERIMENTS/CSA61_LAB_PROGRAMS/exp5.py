stages = [
    ("Identification", "Identify the incident, systems, and potential evidence."),
    ("Preservation", "Protect evidence and maintain its integrity."),
    ("Collection", "Acquire relevant digital evidence using approved methods."),
    ("Examination and Analysis", "Extract, examine, and interpret evidence."),
    ("Reporting", "Document methods, findings, and conclusions.")
]
print("DIGITAL FORENSIC INVESTIGATION LIFECYCLE")
for number, (stage, detail) in enumerate(stages, 1):
    print(f"{number}. {stage}")
    print("   " + detail)
