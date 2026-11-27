with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# Remove master CSS block first
text_no_css = re.sub(r'<style id="indigo-master-production-styles">.*?</style>', '', text, flags=re.DOTALL)
print(f"Length without master CSS: {len(text_no_css)}")

# Find sections/elements in text_no_css
# Let's inspect where the bulk of the bytes are
lines = text_no_css.splitlines()
print(f"Total lines without master CSS: {len(lines)}")

# Let's group by tags
tags = ['<header', '<footer', '<main', 'cartDrawer', 'overviewModal', 'loginModal', 'expressPhoneCheckoutModal', 'orderConfirmationModal', '<script', '<style']
for t in tags:
    pos = text_no_css.find(t)
    if pos != -1:
        end = text_no_css.find('>', pos)
        tag_str = text_no_css[pos:min(end+1, pos+60)].replace('\n', '')
        # count size of this element until next sibling
        print(f"Found {tag_str} at pos {pos}")

# Print line ranges with character counts
chunk_size = 50000
for i in range(0, len(text_no_css), chunk_size):
    chunk = text_no_css[i:i+chunk_size]
    print(f"Chunk {i//chunk_size}: bytes {i}-{i+len(chunk)}")
    sample = chunk[:150].replace('\n', ' ')
    print(f"  Start: {sample}")
