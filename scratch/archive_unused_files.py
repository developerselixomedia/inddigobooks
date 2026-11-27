import os
import shutil

backup_dir = r'd:\Games\indigo books\scratch\unused_horizon_backup'
os.makedirs(os.path.join(backup_dir, 'sections'), exist_ok=True)
os.makedirs(os.path.join(backup_dir, 'snippets'), exist_ok=True)

active_sections = {
    'main-store.liquid', 'product-information.liquid', 'main-product.liquid',
    'main-collection.liquid', 'main-cart.liquid', 'main-search.liquid',
    'main-404.liquid', 'main-page.liquid', 'main-blog.liquid',
    'main-blog-post.liquid', 'main-collection-list.liquid',
    'password.liquid', 'password-footer.liquid'
}

active_snippets = {
    'book-filter-facets.liquid', 'icon.liquid', 'pagination.liquid',
    'price.liquid', 'product-card.liquid', 'whatsapp-button.liquid',
    'meta-pixel-events.liquid'
}

# Move unused sections to backup
sec_dir = r'd:\Games\indigo books\sections'
moved_secs = 0
for f in os.listdir(sec_dir):
    if f not in active_sections:
        shutil.move(os.path.join(sec_dir, f), os.path.join(backup_dir, 'sections', f))
        moved_secs += 1

# Move unused snippets to backup
snip_dir = r'd:\Games\indigo books\snippets'
moved_snips = 0
for f in os.listdir(snip_dir):
    if f not in active_snippets:
        shutil.move(os.path.join(snip_dir, f), os.path.join(backup_dir, 'snippets', f))
        moved_snips += 1

print(f"Archived {moved_secs} unused sections and {moved_snips} unused snippets to scratch backup.")
print(f"Remaining active sections: {len(os.listdir(sec_dir))}")
print(f"Remaining active snippets: {len(os.listdir(snip_dir))}")
