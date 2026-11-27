import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML
import re

for m in re.finditer(r'id="orderConfirmationModal"', SEARCH_AND_MODALS_HTML):
    pos = m.start()
    print(f"orderConfirmationModal at pos {pos}:")
    print(SEARCH_AND_MODALS_HTML[pos:pos+300])
    print("-" * 50)
