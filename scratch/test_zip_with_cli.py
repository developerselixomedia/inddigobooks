import zipfile, os, shutil, subprocess

test_dir = os.path.abspath("scratch/test_theme_zip_content")
if os.path.exists(test_dir):
    shutil.rmtree(test_dir)

os.makedirs(test_dir, exist_ok=True)

with zipfile.ZipFile("indigo-books-shopify-theme.zip", "r") as z:
    z.extractall(test_dir)

print(f"Extracted {len(os.listdir(test_dir))} top-level folders into {test_dir}")
print("Top-level entries:", sorted(os.listdir(test_dir)))

# Now run shopify theme check directly on test_dir!
cmd = ["npx", "@shopify/cli", "theme", "check", "--path", test_dir, "--output=json"]
res = subprocess.run(cmd, capture_output=True, text=True, shell=True)

import json
pos = res.stdout.find('{"valid"')
if pos != -1:
    data = json.loads(res.stdout[pos:])
    syntax_errs = [i for i in data["issues"] if i.get("check") == "LiquidSyntaxError" or "Syntax error" in i.get("message", "")]
    print(f"\n=======================================================")
    print(f"EXACT ZIP TEST RESULTS:")
    print(f"Total LiquidSyntaxError inside ZIP: {len(syntax_errs)}")
    print(f"=======================================================")
    for err in syntax_errs:
        print(f"  {err['filePath']}:{err['startRow']} -> {err['message']}")
else:
    print("Stdout:", res.stdout[:500])
    print("Stderr:", res.stderr[:500])
