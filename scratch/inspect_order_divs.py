import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML

first_order_modal = SEARCH_AND_MODALS_HTML.find('id="orderConfirmationModal"')
start = SEARCH_AND_MODALS_HTML.rfind('<div', 0, first_order_modal)

# Check the first 5000 chars of orderConfirmationModal
modal_text = SEARCH_AND_MODALS_HTML[start:start+6000]
print(f"Open divs in first 6000 chars: {modal_text.count('<div')}")
print(f"Close divs in first 6000 chars: {modal_text.count('</div>')}")

# Find all occurrences of 'Continue Browsing Bookstore'
btn_positions = []
pos = 0
while True:
    idx = SEARCH_AND_MODALS_HTML.find('Continue Browsing Bookstore', pos)
    if idx == -1:
        break
    btn_positions.append(idx)
    pos = idx + 1
print("Occurrences of Continue Browsing Bookstore:", btn_positions)

for idx in btn_positions:
    print(f"\nAfter occurrence at {idx}:")
    print(SEARCH_AND_MODALS_HTML[idx:idx+300])
