import os, zipfile, re

# 1. Phone number check
found_phone = []
for root, dirs, files in os.walk('.'):
    if any(p in root for p in ['.git', '__pycache__', 'v2_detailed_frames', 'video_correction_frames']):
        continue
    for f in files:
        if f.endswith(('.liquid', '.js', '.py', '.json', '.html', '.css', '.md')):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fl:
                c = fl.read()
                if '8933063306' in c:
                    found_phone.append(p)
print(f'1. Phone occurrences of 8933063306: {len(found_phone)}')
if found_phone:
    print('   Files with phone:', found_phone)

# 2. File sizes check
for f in ['layout/theme.liquid', 'sections/main-store.liquid', 'assets/theme.css', 'assets/main-store.css']:
    sz = os.path.getsize(f) / 1024
    print(f'2. File {f}: {sz:.2f} KB (Shopify limit: 256 KB for liquid)')

# 3. Zip root inspect
with zipfile.ZipFile('indigo-books-shopify-theme.zip', 'r') as z:
    names = z.namelist()
    top_dirs = set([n.split('/')[0] for n in names])
    print('3. Zip top-level entries:', sorted(list(top_dirs)))
    tl_size = z.getinfo('layout/theme.liquid').file_size / 1024
    ms_size = z.getinfo('sections/main-store.liquid').file_size / 1024
    print(f'   theme.liquid in zip: {tl_size:.2f} KB')
    print(f'   main-store.liquid in zip: {ms_size:.2f} KB')

# 4. Critical defensive styles inspect
with open('sections/main-store.liquid', 'r', encoding='utf-8') as f:
    ms_text = f.read()

print('4. Scatter hero has inline min-height:', 'min-height: 800px' in ms_text)
print('   v2-mobile-hero-showcase has style="display: none;":', 'class="v2-mobile-hero-showcase" style="display: none;"' in ms_text)
print('   scatter-book-cover has position: absolute:', 'position: absolute !important;' in ms_text)
print('   v2MobileDrawer has transform: translateX(-105%):', 'transform: translateX(-105%)' in ms_text)
