import sys, os, re
sys.path.insert(0, os.path.abspath('.'))
from build_html_generator import build_preview_html

html = build_preview_html()
print(f"Generated preview.html: {len(html)} bytes ({len(html)/1024:.2f} KB)")

# Test extraction of components
# 1. Navbar
nav_start = html.find('<header class="site-navbar')
nav_end = html.find('</header>', nav_start) + len('</header>')
navbar_html = html[nav_start:nav_end].strip()

# 2. Footer
footer_start = html.find('<footer class="site-footer"')
footer_end = html.find('</footer>', footer_start) + len('</footer>')
footer_html = html[footer_start:footer_end].strip()

# 3. Location btn
wa_pos = html.find('floating-store-location-btn', footer_end)
if wa_pos == -1:
    wa_pos = html.find('floating-wa-btn', footer_end)
assert wa_pos != -1, "Could not find floating store location button"
wa_start = html.rfind('<a', 0, wa_pos)
wa_end = html.find('</a>', wa_pos) + len('</a>')
wa_float_html = html[wa_start:wa_end].strip()

# 4. Cart drawer
cart_start = html.find('<div id="cartDrawerOverlay"')
cart_end = html.find('<div id="overviewModalOverlay"', cart_start)
cart_drawer_html = html[cart_start:cart_end].strip()

# 5. Overview modal
overview_start = html.find('<div id="overviewModalOverlay"')
overview_end = html.find('<div id="loginModalOverlay"', overview_start)
overview_modal_html = html[overview_start:overview_end].strip()

# 6. Login modal
login_start = html.find('<div id="loginModalOverlay"')
login_end = html.find('<div id="expressPhoneCheckoutModal"', login_start)
login_modal_html = html[login_start:login_end].strip()

# 7. Express modal
express_start = html.find('<div id="expressPhoneCheckoutModal"')
express_end = html.find('<div id="orderConfirmationModal"', express_start)
express_modal_html = html[express_start:express_end].strip()

# 8. Order confirm modal
order_confirm_start = html.find('<div id="orderConfirmationModal"')
order_confirm_btn = html.find('Continue Browsing Bookstore', order_confirm_start)
order_confirm_end = html.find('</div>\n    </div>\n  </div>', order_confirm_btn) + len('</div>\n    </div>\n  </div>')
order_confirm_modal_html = html[order_confirm_start:order_confirm_end].strip()

print(f"Navbar length: {len(navbar_html)}")
print(f"Footer length: {len(footer_html)}")
print(f"Location btn length: {len(wa_float_html)}")
print(f"Cart drawer length: {len(cart_drawer_html)}")
print(f"Overview modal length: {len(overview_modal_html)}")
print(f"Login modal length: {len(login_modal_html)}")
print(f"Express modal length: {len(express_modal_html)}")
print(f"Order confirm modal length: {len(order_confirm_modal_html)}")
