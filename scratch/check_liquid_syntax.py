import re
import os

def check_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    errors = []
    
    # Check liquid tags
    tags = re.findall(r'\{%(.*?)%\}', content, re.DOTALL)
    for t in tags:
        stripped = t.strip()
        # check unclosed quotes inside tags
        single_quotes = stripped.count("'")
        double_quotes = stripped.count('"')
        if single_quotes % 2 != 0 or double_quotes % 2 != 0:
            errors.append(f"Unbalanced quotes in tag: {{% {stripped} %}}")
            
    # Check liquid print expressions
    prints = re.findall(r'\{\{(.*?)\}\}', content, re.DOTALL)
    for p in prints:
        stripped = p.strip()
        single_quotes = stripped.count("'")
        double_quotes = stripped.count('"')
        if single_quotes % 2 != 0 or double_quotes % 2 != 0:
            errors.append(f"Unbalanced quotes in print: {{{{ {stripped} }}}}")

    return errors

print("Checking layout/theme.liquid...")
errs = check_file("layout/theme.liquid")
print(f"Errors in layout/theme.liquid: {len(errs)}")
for e in errs[:10]:
    print("  ", e)

print("Checking sections/main-store.liquid...")
errs2 = check_file("sections/main-store.liquid")
print(f"Errors in sections/main-store.liquid: {len(errs2)}")
for e in errs2[:10]:
    print("  ", e)
