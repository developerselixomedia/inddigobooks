# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML
html = SEARCH_AND_MODALS_HTML

start = html.find('class="btn-wa-checkout"')
btn_start = html.rfind('<button', 0, start)
btn_end = html.find('</button>', start) + len('</button>')
print('btn_start:', btn_start, 'btn_end:', btn_end)
print('btn text:', repr(html[btn_start:btn_end]))
