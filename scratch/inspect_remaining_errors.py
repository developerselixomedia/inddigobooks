import json

with open("C:/Users/MOHIT/.gemini/antigravity/brain/4bd00de3-65f9-4d41-a334-5b93517bd44c/.system_generated/steps/24878/output.txt", "r", encoding="utf-8") as f:
    text = f.read()

pos = text.find('{"valid"')
data = json.loads(text[pos:])

syntax_errors = [i for i in data["issues"] if i.get("check") == "LiquidSyntaxError" or "Syntax error" in i.get("message", "")]
print(f"Total LiquidSyntaxError remaining: {len(syntax_errors)}")
for s in syntax_errors:
    print(f"File: {s['filePath']} | Line {s['startRow']}:{s['startColumn']} | {s['message']}")

# Check what other 'error' severity issues exist
errors = [i for i in data["issues"] if i.get("severity") == "error"]
print(f"\nTotal 'error' severity issues: {len(errors)}")
from collections import Counter
check_counts = Counter([e["check"] for e in errors])
for c, cnt in check_counts.items():
    print(f"  {c}: {cnt}")
