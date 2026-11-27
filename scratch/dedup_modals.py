import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML

# Find where the first complete set of modals ends
# The structure should be:
# 1. Search Results View (#indigo-search-results-view)
# 2. Solo Product Page View (#single-product-page-view / #indigo-solo-product-view)
# 3. Footer (site-footer)
# 4. Floating Store Location Button
# 5. Cart Drawer (#cartDrawerOverlay, #cartDrawer)
# 6. Overview Modal (#overviewModalOverlay)
# 7. Login Modal (#loginModalOverlay)
# 8. Express Checkout Modal (#expressPhoneCheckoutModal)
# 9. Order Confirmation Modal (#orderConfirmationModal)

# Let's inspect where orderConfirmationModal first appears and where its closing div is!
first_order_modal = SEARCH_AND_MODALS_HTML.find('id="orderConfirmationModal"')
print("First orderConfirmationModal pos:", first_order_modal)

# Find the end of this first orderConfirmationModal
btn_close = SEARCH_AND_MODALS_HTML.find('closeOrderConfirmationModal()', first_order_modal + 150)
print("btn_close pos:", btn_close)
end_div = SEARCH_AND_MODALS_HTML.find('</div>\n    </div>\n  </div>', btn_close)
print("end_div pos:", end_div)
if end_div != -1:
    end_pos = end_div + len('</div>\n    </div>\n  </div>')
    clean_html = SEARCH_AND_MODALS_HTML[:end_pos]
    print(f"Clean single-set length: {len(clean_html)} bytes ({len(clean_html)/1024:.2f} KB)")
    
    # Check all required IDs exist in clean_html
    required_ids = [
        'indigo-search-results-view',
        'site-footer',
        'floating-store-location-btn',
        'cartDrawer',
        'overviewModalOverlay',
        'loginModalOverlay',
        'expressPhoneCheckoutModal',
        'orderConfirmationModal'
    ]
    for rid in required_ids:
        print(f"Has {rid}:", rid in clean_html)
        
    print("\nNext 300 chars after end_pos in original:")
    print(SEARCH_AND_MODALS_HTML[end_pos:end_pos+300])
