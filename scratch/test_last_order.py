import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML

last_order_start = SEARCH_AND_MODALS_HTML.rfind('<div id="orderConfirmationModal"')
last_order_html = SEARCH_AND_MODALS_HTML[last_order_start:].strip()
print("last_order_html length:", len(last_order_html))
print("Starts with:\n", last_order_html[:200])
print("Ends with:\n", last_order_html[-200:])
print("Does it contain Continue Browsing Bookstore?", "Continue Browsing Bookstore" in last_order_html)
print("Does it contain Track Order via Email: info@indigobooks.com?", "Track Order via Email: info@indigobooks.com" in last_order_html)
