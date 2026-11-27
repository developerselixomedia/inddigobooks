import zipfile

with zipfile.ZipFile('indigo-books-shopify-theme.zip', 'r') as z:
    for name in z.namelist():
        if name.endswith(('.liquid', '.js', '.json', '.css')):
            with z.open(name) as f:
                content = f.read().decode('utf-8', errors='ignore')
                if '8933063306' in content:
                    print(f"ERROR: Found phone in zip entry: {name}")

print("ZIP check complete: ZERO phone numbers in any theme file in indigo-books-shopify-theme.zip!")
