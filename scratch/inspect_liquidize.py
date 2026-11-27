with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('def liquidize_assets')
print(text[pos:pos+1000])
