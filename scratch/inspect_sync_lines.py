with open("sync_preview_to_shopify.py", "r", encoding="utf-8") as f:
    text = f.read()

# Let's inspect lines 50 to 125 of sync_preview_to_shopify.py
lines = text.splitlines()
for i in range(50, 125):
    print(f"{i+1}: {lines[i]}")
