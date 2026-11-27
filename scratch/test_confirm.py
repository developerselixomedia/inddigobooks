# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML
html = SEARCH_AND_MODALS_HTML

start = html.find('id="orderConfirmWaLink"')
link_start = html.rfind('<a', 0, start)
link_end = html.find('</a>', start) + len('</a>')
print('link_start:', link_start, 'link_end:', link_end)
print('link text:', repr(html[link_start:link_end]))
