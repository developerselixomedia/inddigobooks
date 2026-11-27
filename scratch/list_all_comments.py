import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML
import re

comments = [m.start() for m in re.finditer(r'<!-- ===', SEARCH_AND_MODALS_HTML)]
for c in comments:
    snippet = SEARCH_AND_MODALS_HTML[c:c+80].replace('\n', ' ')
    print(f"Pos {c}: {snippet}")
