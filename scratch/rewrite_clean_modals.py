import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML

# 1. Search view
s_start = SEARCH_AND_MODALS_HTML.find('<!-- =========================================================================\n       DEDICATED SEARCH RESULTS PAGE VIEW')
s_end = SEARCH_AND_MODALS_HTML.find('</div><!-- /#indigo-search-results-view -->') + len('</div><!-- /#indigo-search-results-view -->')
search_html = SEARCH_AND_MODALS_HTML[s_start:s_end].strip()

# 2. Footer
f_start = SEARCH_AND_MODALS_HTML.find('<footer class="site-footer"')
f_end = SEARCH_AND_MODALS_HTML.find('</footer>', f_start) + len('</footer>')
footer_html = SEARCH_AND_MODALS_HTML[f_start:f_end].strip()

# 3. Floating store location button
loc_start = SEARCH_AND_MODALS_HTML.find('<a href="https://maps.google.com/?q=Indigo+Books+Prayagraj')
loc_end = SEARCH_AND_MODALS_HTML.find('</a>', loc_start) + len('</a>')
location_btn_html = SEARCH_AND_MODALS_HTML[loc_start:loc_end].strip()

# 4. Cart drawer
cart_start = SEARCH_AND_MODALS_HTML.find('<div id="cartDrawerOverlay"')
cart_end = SEARCH_AND_MODALS_HTML.find('</aside>', cart_start) + len('</aside>')
cart_html = SEARCH_AND_MODALS_HTML[cart_start:cart_end].strip()

# 5. Overview modal
over_start = SEARCH_AND_MODALS_HTML.find('<div id="overviewModalOverlay"')
over_end = SEARCH_AND_MODALS_HTML.find('<!-- =========================================================================\n       15. MEMBER SIGN IN', over_start)
overview_html = SEARCH_AND_MODALS_HTML[over_start:over_end].strip()

# 6. Login modal
login_start = SEARCH_AND_MODALS_HTML.find('<div id="loginModalOverlay"')
login_end = SEARCH_AND_MODALS_HTML.find('<!-- =========================================================================\n       16. 1-CLICK PHONE', login_start)
login_html = SEARCH_AND_MODALS_HTML[login_start:login_end].strip()

# 7. Express checkout modal
express_start = SEARCH_AND_MODALS_HTML.find('<div id="expressPhoneCheckoutModal"')
express_end = SEARCH_AND_MODALS_HTML.find('<!-- 17. Order Confirmation Modal -->', express_start)
express_html = SEARCH_AND_MODALS_HTML[express_start:express_end].strip()

# 8. Order confirmation modal (The clean 4.5KB one)
last_order_start = SEARCH_AND_MODALS_HTML.rfind('<div id="orderConfirmationModal"')
order_confirm_html = SEARCH_AND_MODALS_HTML[last_order_start:].strip()

clean_combined = "\n\n  ".join([
    search_html,
    footer_html,
    location_btn_html,
    cart_html,
    overview_html,
    login_html,
    express_html,
    order_confirm_html
])

print("Total clean combined length:", len(clean_combined))

# Check phone number
import re
phones = re.findall(r'8933063306', clean_combined)
print("Phones found:", len(phones))

with open("store_modals_and_search.py", "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write("SEARCH_AND_MODALS_HTML = '''" + clean_combined + "'''\n")

print("store_modals_and_search.py cleanly rewritten!")
