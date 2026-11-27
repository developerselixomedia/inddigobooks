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
# Overview modal has 5 closing divs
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

# 8. Order confirmation modal
order_start = SEARCH_AND_MODALS_HTML.find('<div id="orderConfirmationModal"')
order_btn = SEARCH_AND_MODALS_HTML.find('Continue Browsing Bookstore', order_start)
order_end = SEARCH_AND_MODALS_HTML.find('</div>\n    </div>\n  </div>', order_btn) + len('</div>\n    </div>\n  </div>')
order_confirm_html = SEARCH_AND_MODALS_HTML[order_start:order_end].strip()

print(f"search_html length: {len(search_html)}")
print(f"footer_html length: {len(footer_html)}")
print(f"location_btn_html length: {len(location_btn_html)}")
print(f"cart_html length: {len(cart_html)}")
print(f"overview_html length: {len(overview_html)}")
print(f"login_html length: {len(login_html)}")
print(f"express_html length: {len(express_html)}")
print(f"order_confirm_html length: {len(order_confirm_html)}")

total = len(search_html) + len(footer_html) + len(location_btn_html) + len(cart_html) + len(overview_html) + len(login_html) + len(express_html) + len(order_confirm_html)
print(f"\nTOTAL CLEAN MODALS LENGTH: {total} bytes ({total/1024:.2f} KB) - down from 354 KB!")
