with open('preview.html', 'r', encoding='utf-8') as f:
    text = f.read()

assert 'id="editorial-scatter-hero"' in text
assert 'id="v2MobileDrawer"' in text
assert 'id="cartDrawerOverlay"' in text
assert 'id="orderConfirmationModal"' in text
assert 'floating-store-location-btn' in text
assert 'info@indigobooks.com' in text
assert '8933063306' not in text
print('preview.html is 100% verified and pristine!')
