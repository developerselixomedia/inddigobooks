import os
import shutil
import glob
import subprocess
import json

dist_dir = r'd:\Games\indigo books\scratch\clean_theme_dist'
if os.path.exists(dist_dir):
    shutil.rmtree(dist_dir)

# Create standard 7 Shopify folders
folders = ['assets', 'config', 'layout', 'locales', 'sections', 'snippets', 'templates']
for f in folders:
    os.makedirs(os.path.join(dist_dir, f), exist_ok=True)

# 1. Copy config
for f in os.listdir('config'):
    if f.endswith('.json'):
        shutil.copy2(os.path.join('config', f), os.path.join(dist_dir, 'config', f))

# 2. Copy layout
shutil.copy2('layout/theme.liquid', os.path.join(dist_dir, 'layout', 'theme.liquid'))
shutil.copy2('layout/password.liquid', os.path.join(dist_dir, 'layout', 'password.liquid'))

# 3. Copy templates
for f in os.listdir('templates'):
    if f.endswith(('.json', '.liquid')):
        shutil.copy2(os.path.join('templates', f), os.path.join(dist_dir, 'templates', f))

# 4. Copy active sections
active_sections = [
    'main-store.liquid', 'product-information.liquid', 'main-product.liquid',
    'main-collection.liquid', 'main-cart.liquid', 'main-search.liquid',
    'main-404.liquid', 'main-page.liquid', 'main-blog.liquid',
    'main-blog-post.liquid', 'main-collection-list.liquid',
    'password.liquid', 'password-footer.liquid'
]
for s in active_sections:
    src = os.path.join('sections', s)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(dist_dir, 'sections', s))
    else:
        print(f"WARNING: active section {s} not found!")

# 5. Copy needed snippets
needed_snippets = [
    'book-filter-facets.liquid', 'icon.liquid', 'pagination.liquid',
    'price.liquid', 'product-card.liquid', 'whatsapp-button.liquid'
]
for sn in needed_snippets:
    src = os.path.join('snippets', sn)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(dist_dir, 'snippets', sn))
    else:
        print(f"WARNING: needed snippet {sn} not found!")

# 6. Copy locales
for f in os.listdir('locales'):
    if f.endswith('.json'):
        shutil.copy2(os.path.join('locales', f), os.path.join(dist_dir, 'locales', f))

# 7. Copy assets (all images, css, js)
for f in os.listdir('assets'):
    # skip .d.ts or non-theme assets if any
    if f.endswith(('.css', '.js', '.png', '.jpg', '.jpeg', '.svg', '.webp', '.woff', '.woff2', '.ttf', '.json')):
        shutil.copy2(os.path.join('assets', f), os.path.join(dist_dir, 'assets', f))

print("Clean theme assembled successfully!")
print(f"Sections: {len(os.listdir(os.path.join(dist_dir, 'sections')))}")
print(f"Snippets: {len(os.listdir(os.path.join(dist_dir, 'snippets')))}")
print(f"Templates: {len(os.listdir(os.path.join(dist_dir, 'templates')))}")
print(f"Layouts: {len(os.listdir(os.path.join(dist_dir, 'layout')))}")
print(f"Assets: {len(os.listdir(os.path.join(dist_dir, 'assets')))}")
