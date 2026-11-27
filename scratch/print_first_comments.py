import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML
import re

comments = [m.start() for m in re.finditer(r'<!-- ===', SEARCH_AND_MODALS_HTML)]
for c in comments[:10]:
    end_c = SEARCH_AND_MODALS_HTML.find('-->', c)
    print(f"Pos {c}:")
    print(SEARCH_AND_MODALS_HTML[c:end_c+3].strip())
    print("-" * 50)
