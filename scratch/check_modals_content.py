with open('store_modals_and_search.py', 'r', encoding='utf-8') as f:
    text = f.read()

print("store_modals_and_search.py length:", len(text))
print("Has maps.google.com:", 'maps.google.com' in text)
print("Has floating-store-location-btn:", 'floating-store-location-btn' in text)
print("Has floating-wa-btn:", 'floating-wa-btn' in text)
