with open("sync_preview_to_shopify.py", "r", encoding="utf-8") as f:
    text = f.read()

lines = text.splitlines()
for i in range(280, 320):
    print(f"{i+1}: {lines[i]}")
