import zipfile, os, shutil, subprocess

test_dir = r'd:\Games\indigo books\scratch\final_zip_test'
if os.path.exists(test_dir):
    shutil.rmtree(test_dir)
os.makedirs(test_dir, exist_ok=True)

zip_path = r'd:\Games\indigo books\indigo-books-shopify-theme.zip'
with zipfile.ZipFile(zip_path, 'r') as z:
    z.extractall(test_dir)

print(f"Extracted zip to {test_dir}")
print("Top-level directories/files:")
for item in sorted(os.listdir(test_dir)):
    p = os.path.join(test_dir, item)
    if os.path.isdir(p):
        print(f"  DIR:  {item}/ ({len(os.listdir(p))} items)")
    else:
        print(f"  FILE: {item}")

# Check for any backslashes in zip archive paths
with zipfile.ZipFile(zip_path, 'r') as z:
    backslash_names = [n for n in z.namelist() if '\\' in n]
    if backslash_names:
        print("ERROR: Found backslashes in zip namelist:", backslash_names[:5])
    else:
        print("PERFECT: All zip entries use forward slashes (/)!")

# Check total files
with zipfile.ZipFile(zip_path, 'r') as z:
    print(f"Total entries in ZIP: {len(z.namelist())}")
