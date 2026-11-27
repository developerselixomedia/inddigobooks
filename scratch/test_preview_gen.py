import sys, os
sys.path.insert(0, os.path.abspath('.'))
from build_html_generator import build_preview_html

html = build_preview_html()
with open("preview.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"preview.html written successfully! Size: {os.path.getsize('preview.html') / 1024:.2f} KB")

# Verify all key elements exist in preview.html
checks = [
    '<header class="site-navbar',
    '<section id="editorial-scatter-hero"',
    'class="v2-mobile-hero-showcase" style="display: none;"',
    'class="scatter-book-cover" style="position: absolute !important;',
    'id="indigo-search-results-view"',
    '<footer class="site-footer"',
    'class="floating-store-location-btn',
    'id="cartDrawerOverlay"',
    'id="overviewModalOverlay"',
    'id="loginModalOverlay"',
    'id="expressPhoneCheckoutModal"',
    'id="orderConfirmationModal"',
    'Track Order via Email: info@indigobooks.com'
]

for c in checks:
    print(f"Check '{c[:35]}...':", c in html)
