# -*- coding: utf-8 -*-
with open('sections/main-store.liquid', 'r', encoding='utf-8') as f:
    text = f.read()

for block in ['if', 'for', 'case', 'unless', 'paginate', 'form', 'comment']:
    start_count = text.count(f'{{% {block}') + text.count(f'{{%- {block}')
    end_count = text.count(f'{{% end{block}') + text.count(f'{{%- end{block}')
    if start_count != end_count:
        print(f"ERROR: Mismatched {block} in main-store.liquid! Start: {start_count}, End: {end_count}")
    else:
        print(f"OK: {block} matched ({start_count} pairs)")
