# -*- coding: utf-8 -*-
import os, sys, re, json, zipfile

sys.path.insert(0, os.path.abspath('.'))

def run_test():
    with open("preview.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Extract CSS
    raw_styles = re.findall(r'<style[^>]*>(.*?)</style>', html, re.DOTALL)
    css_content = '\n\n'.join([s.strip() for s in raw_styles if s.strip()])
    print(f"css_content: {len(css_content)} chars")

    # 2. Extract JS
    order_confirm_pos = html.find('id="orderConfirmationModal"')
    if order_confirm_pos == -1: order_confirm_pos = 0
    raw_scripts = re.findall(r'<script[^>]*>(.*?)</script>', html[order_confirm_pos:], re.DOTALL)
    script_js = '\n\n'.join([s.strip() for s in raw_scripts if s.strip()])
    print(f"script_js: {len(script_js)} chars")

    # 3. Navbar
    nav_start = html.find('<header class="site-navbar')
    nav_end = html.find('</header>', nav_start) + len('</header>')
    navbar_html = html[nav_start:nav_end].strip()

    # 4. Footer
    footer_start = html.find('<footer class="site-footer"')
    footer_end = html.find('</footer>', footer_start) + len('</footer>')
    footer_html = html[footer_start:footer_end].strip()

    # 5. Location btn
    wa_pos = html.find('floating-store-location-btn', footer_end)
    if wa_pos == -1:
        wa_pos = html.find('floating-wa-btn', footer_end)
    wa_start = html.rfind('<a', 0, wa_pos)
    wa_end = html.find('</a>', wa_pos) + len('</a>')
    wa_float_html = html[wa_start:wa_end].strip()

    # 6. Cart Drawer
    cart_start = html.find('<div id="cartDrawerOverlay"')
    cart_end = html.find('<div id="overviewModalOverlay"', cart_start)
    cart_drawer_html = html[cart_start:cart_end].strip()

    # 7. Overview Modal
    overview_start = html.find('<div id="overviewModalOverlay"')
    overview_end = html.find('<div id="loginModalOverlay"', overview_start)
    overview_modal_html = html[overview_start:overview_end].strip()

    # 8. Login Modal
    login_start = html.find('<div id="loginModalOverlay"')
    login_end = html.find('<div id="expressPhoneCheckoutModal"', login_start)
    login_modal_html = html[login_start:login_end].strip()

    # 8B. Express Phone Checkout Modal
    express_start = html.find('<div id="expressPhoneCheckoutModal"')
    express_end = html.find('<div id="orderConfirmationModal"', express_start)
    express_modal_html = html[express_start:express_end].strip()

    # 8C. Order Confirmation Modal
    order_confirm_start = html.find('<div id="orderConfirmationModal"')
    order_confirm_btn = html.find('Continue Browsing Bookstore', order_confirm_start)
    order_confirm_end = html.find('</div>\n    </div>\n  </div>', order_confirm_btn) + len('</div>\n    </div>\n  </div>')
    order_confirm_modal_html = html[order_confirm_start:order_confirm_end].strip()

    # 9. Main Content
    main_content_html = html[nav_end:footer_start].strip()

    print(f"navbar: {len(navbar_html)}")
    print(f"footer: {len(footer_html)}")
    print(f"location btn: {len(wa_float_html)}")
    print(f"cart drawer: {len(cart_drawer_html)}")
    print(f"overview modal: {len(overview_modal_html)}")
    print(f"login modal: {len(login_modal_html)}")
    print(f"express modal: {len(express_modal_html)}")
    print(f"order confirm modal: {len(order_confirm_modal_html)}")
    print(f"main content: {len(main_content_html)}")

run_test()
