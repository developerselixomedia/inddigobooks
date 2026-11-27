import os, re

active_sections = [
    'main-store.liquid', 'main-product.liquid', 'product-information.liquid',
    'main-collection.liquid', 'main-cart.liquid', 'main-search.liquid',
    'main-404.liquid', 'main-page.liquid', 'main-blog.liquid',
    'main-blog-post.liquid', 'main-collection-list.liquid',
    'password.liquid', 'password-footer.liquid'
]

referenced_snippets = set()

# Check layout
for lf in ['layout/theme.liquid', 'layout/password.liquid']:
    if os.path.exists(lf):
        with open(lf, 'r', encoding='utf-8') as f:
            c = f.read()
            matches = re.findall(r'\{%\s*(?:render|include)\s+[\'"]([^\'"]+)[\'"]', c)
            for m in matches:
                referenced_snippets.add(m)

# Check active sections
for sf in active_sections:
    p = os.path.join('sections', sf)
    if os.path.exists(p):
        with open(p, 'r', encoding='utf-8') as f:
            c = f.read()
            matches = re.findall(r'\{%\s*(?:render|include)\s+[\'"]([^\'"]+)[\'"]', c)
            for m in matches:
                referenced_snippets.add(m)

print("Active snippets needed directly:", sorted(list(referenced_snippets)))

# Now recursively check if any of these snippets reference other snippets
to_check = list(referenced_snippets)
checked = set()
while to_check:
    sn = to_check.pop()
    checked.add(sn)
    sp = os.path.join('snippets', sn + '.liquid')
    if os.path.exists(sp):
        with open(sp, 'r', encoding='utf-8') as f:
            c = f.read()
            matches = re.findall(r'\{%\s*(?:render|include)\s+[\'"]([^\'"]+)[\'"]', c)
            for m in matches:
                if m not in referenced_snippets:
                    referenced_snippets.add(m)
                    to_check.append(m)

print(f"Total needed snippets (including recursive): {len(referenced_snippets)}")
for s in sorted(list(referenced_snippets)):
    sp = os.path.join('snippets', s + '.liquid')
    exists = os.path.exists(sp)
    print(f"  {s}: exists={exists}")
