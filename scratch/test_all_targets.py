# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML
html = SEARCH_AND_MODALS_HTML

print("=== CHECKING ALL 8933063306 TARGETS ===")

# Target 1 & 2: Footer Concierge
concierge_idx = html.find('<!-- Instant WhatsApp Concierge -->')
concierge_end = html.find('</div>\n\n      </div>\n\n      <div class="footer-bottom-row">') + 6
print("Concierge:", concierge_idx, "to", concierge_end)

# Target 3: Floating button
float_idx = html.find('class="floating-wa-btn')
float_start = html.rfind('<!--', 0, float_idx)
float_end = html.find('</a>', float_idx) + 4
print("Float:", float_start, "to", float_end)

# Target 4: Cart drawer button
cart_idx = html.find('class="btn-wa-checkout"')
cart_start = html.rfind('<button', 0, cart_idx)
cart_end = html.find('</button>', cart_idx) + 9
print("Cart:", cart_start, "to", cart_end)

# Target 5 & 6: Order confirm modal
modal_idx = html.find('id="orderConfirmWaLink"')
modal_start = html.rfind('<a', 0, modal_idx)
modal_end = html.find('</a>', modal_idx) + 4
print("Modal link:", modal_start, "to", modal_end)
