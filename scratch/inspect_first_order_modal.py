import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML

first_order_modal = SEARCH_AND_MODALS_HTML.find('id="orderConfirmationModal"')
print(SEARCH_AND_MODALS_HTML[first_order_modal:first_order_modal+2000])

# Find where </aside> or </div> ends this first modal
# Let's count div tags properly
start = SEARCH_AND_MODALS_HTML.rfind('<div', 0, first_order_modal)
pos = start + 4
depth = 1
while depth > 0 and pos < len(SEARCH_AND_MODALS_HTML):
    next_open = SEARCH_AND_MODALS_HTML.find('<div', pos)
    next_close = SEARCH_AND_MODALS_HTML.find('</div>', pos)
    if next_close == -1:
        break
    if next_open != -1 and next_open < next_close:
        depth += 1
        pos = next_open + 4
    else:
        depth -= 1
        pos = next_close + 6

print("Correct modal end pos:", pos)
print("Length of order confirmation modal:", pos - start)
print("Modal closing HTML snippet:")
print(SEARCH_AND_MODALS_HTML[pos-300:pos])
