import os, sys
sys.path.insert(0, os.path.abspath('.'))
from scratch.find_liquid_errors import validate_liquid

snippets_dir = "snippets"
files = [f for f in os.listdir(snippets_dir) if f.endswith('.liquid')]
print(f"Total snippets: {len(files)}")

err_count = 0
for f in files:
    p = os.path.join(snippets_dir, f)
    with open(p, 'r', encoding='utf-8', errors='ignore') as fl:
        code = fl.read()
    errs = validate_liquid(code, f)
    if errs:
        print(f"Snippet error in {f}: {errs}")
        err_count += 1

print(f"Total snippet errors: {err_count}")
