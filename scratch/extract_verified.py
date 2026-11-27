import zipfile, os, shutil

test_dir = r'd:\Games\indigo books\scratch\final_verified_zip'
if os.path.exists(test_dir):
    shutil.rmtree(test_dir)
os.makedirs(test_dir, exist_ok=True)

zip_path = r'd:\Games\indigo books\indigo-books-shopify-theme.zip'
with zipfile.ZipFile(zip_path, 'r') as z:
    z.extractall(test_dir)

print(f"Extracted zip to {test_dir}")
for item in sorted(os.listdir(test_dir)):
    p = os.path.join(test_dir, item)
    if os.path.isdir(p):
        print(f"  DIR:  {item}/ ({len(os.listdir(p))} items)")
    else:
        print(f"  FILE: {item}")
