# -*- coding: utf-8 -*-
with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    text = f.read()

# Check if there are unclosed Liquid tags in layout/theme.liquid
import re
tags = re.findall(r'\{%-?\s*([a-z_]+)', text)
print("Liquid block tags in layout/theme.liquid:")
from collections import Counter
c = Counter(tags)
for k, v in sorted(c.items()):
    print(f"  {k}: {v}")

# Specifically check if/endif, for/endfor, case/endcase, unless/endunless
for block in ['if', 'for', 'case', 'unless', 'paginate', 'form', 'comment']:
    start_count = text.count(f'{{% {block}') + text.count(f'{{%- {block}')
    end_count = text.count(f'{{% end{block}') + text.count(f'{{%- end{block}')
    if start_count != end_count:
        print(f"ERROR: Mismatched {block}! Start: {start_count}, End: {end_count}")
    else:
        print(f"OK: {block} matched ({start_count} pairs)")
