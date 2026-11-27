with open('sections/main-product.liquid', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'mailto:info@indigobooks.com ' in l or ('}}' in l and '{{' not in l):
        print(f"Line {i+1}: {l.strip()}")
