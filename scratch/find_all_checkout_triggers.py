import re

with open('preview.html', 'r', encoding='utf-8') as f:
    c = f.read()

pattern = re.compile(r'<(?:button|a)[^>]*onclick=["\'][^"\']*(?:openExpress|openQuickOrder|Checkout|pdpBuyNow)[^"\']*["\'][^>]*>.*?</(?:button|a)>', re.DOTALL)
matches = pattern.findall(c)
print('Total matches:', len(matches))
for m in matches[:15]:
    # print tag opening and text
    tag_open = m[:m.find('>')+1]
    inner = m[m.find('>')+1:m.rfind('<')].strip()
    # clean inner
    inner_clean = re.sub(r'<[^>]+>', ' ', inner).strip()
    print(f"TAG: {tag_open} -> TEXT: {inner_clean[:60]}")
