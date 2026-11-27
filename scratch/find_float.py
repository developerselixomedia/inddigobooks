# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML
html = SEARCH_AND_MODALS_HTML

pos = html.find('floating-wa-btn')
print("floating-wa-btn pos:", pos)
if pos != -1:
    comment_start = html.rfind('<!--', 0, pos)
    a_start = html.rfind('<a', 0, pos)
    a_end = html.find('</a>', pos) + 4
    print("comment_start:", comment_start, "a_start:", a_start, "a_end:", a_end)
    print("Block:", repr(html[comment_start:a_end]))
