with open('store_modals_and_search.py', 'r', encoding='utf-8') as f:
    text = f.read()

print("store_modals_and_search.py total length:", len(text))
print("Last 500 characters:")
print(text[-500:])
