with open("C:/Users/MOHIT/.gemini/antigravity/brain/4bd00de3-65f9-4d41-a334-5b93517bd44c/.system_generated/steps/24837/output.txt", "r", encoding="utf-8") as f:
    text = f.read()

print("File size:", len(text))
# Find JSON start
pos = text.find('{"valid"')
if pos != -1:
    import json
    data = json.loads(text[pos:])
    print("Total issues:", len(data["issues"]))
    syntax_errors = [i for i in data["issues"] if i.get("check") == "LiquidSyntaxError" or "Syntax error" in i.get("message", "")]
    print(f"Total syntax errors: {len(syntax_errors)}")
    for s in syntax_errors:
        print(f"File: {s['filePath']} | Line {s['startRow']}:{s['startColumn']} | {s['message']}")
else:
    print("Start of output:\n", text[:500])
