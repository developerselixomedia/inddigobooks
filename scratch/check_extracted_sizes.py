with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Check extraction indices
cart_start = html.find('<div id="cartDrawerOverlay"')
overview_start = html.find('<div id="overviewModalOverlay"')
if overview_start == -1:
    overview_start = html.find('<div id="indigo-overview-modal"')
login_start = html.find('<div id="loginModalOverlay"')
express_start = html.find('<div id="expressPhoneCheckoutModal"')
order_confirm_start = html.find('<div id="orderConfirmationModal"')

script_pos = html.find('<script', order_confirm_start)
order_confirm_end = html.rfind('</div>', order_confirm_start, script_pos) + len('</div>')

print("cart_drawer length:", overview_start - cart_start)
print("overview_modal length:", login_start - overview_start)
print("login_modal length:", express_start - login_start)
print("express_modal length:", order_confirm_start - express_start)
print("order_confirm_modal length:", order_confirm_end - order_confirm_start)

nav_start = html.find('<header class="site-navbar')
nav_end = html.find('</header>', nav_start) + len('</header>')
footer_start = html.find('<footer class="site-footer"')
footer_end = html.find('</footer>', footer_start) + len('</footer>')
print("navbar length:", nav_end - nav_start)
print("footer length:", footer_end - footer_start)
