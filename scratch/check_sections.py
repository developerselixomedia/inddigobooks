import os, sys
sys.path.insert(0, os.path.abspath('.'))
from scratch.find_liquid_errors import validate_liquid

sections_dir = "sections"
files = [f for f in os.listdir(sections_dir) if f.endswith('.liquid')]
print(f"Total sections: {len(files)}")

err_count = 0
for f in files:
    p = os.path.join(sections_dir, f)
    with open(p, 'r', encoding='utf-8', errors='ignore') as fl:
        code = fl.read()
    errs = validate_liquid(code, f)
    if errs:
        print(f"Section error in {f}: {errs}")
        err_count += 1

print(f"Total section errors: {err_count}")
