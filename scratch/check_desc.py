with open(r'scratch/clean_zip_check/sections/product-list.liquid', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, l in enumerate(lines):
    if "desc:" in l:
        print(f'{i+1}: {l.strip()}')
