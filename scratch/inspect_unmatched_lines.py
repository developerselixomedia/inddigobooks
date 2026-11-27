files = [
    'sections/header-announcements.liquid',
    'sections/header.liquid',
    'sections/main-cart.liquid',
    'sections/main-collection.liquid',
    'sections/main-product.liquid',
    'sections/main-search.liquid'
]

import re

for filepath in files:
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    print(f"\n=================== {filepath} ===================")
    for line_num, line in enumerate(lines):
        o = line.count('{{')
        c = line.count('}}')
        if o != c:
            print(f"Line {line_num+1}: ({o} vs {c}) -> {line.strip()}")
