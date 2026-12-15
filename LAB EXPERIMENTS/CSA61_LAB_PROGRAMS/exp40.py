import hashlib
from pathlib import Path
from datetime import datetime

evidence = Path("case_evidence.txt")
evidence.write_text("Sample evidence collected for case DF-040")
digest = hashlib.sha256(evidence.read_bytes()).hexdigest()
print("DIGITAL FORENSIC CASE REPORT")
print("Case ID: DF-040")
print("Date:", datetime.now().strftime("%Y-%m-%d"))
print("Evidence:", evidence.name)
print("Size:", evidence.stat().st_size, "bytes")
print("SHA-256:", digest)
print("Finding: Sample evidence file was acquired successfully.")
print("Conclusion: Integrity hash recorded for verification.")
print("Recommendation: Preserve the original and document every transfer.")
