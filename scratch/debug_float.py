# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML
html = SEARCH_AND_MODALS_HTML

pos = html.find('floating-wa-btn')
print('floating-wa-btn pos:', pos)
if pos != -1:
    tag_start = html.rfind('<a', 0, pos)
    tag_end = html.find('</a>', pos) + 4
    print('Block:', repr(html[tag_start:tag_end]))
