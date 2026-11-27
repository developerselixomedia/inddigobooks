import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML
import re

sections = re.findall(r'<!-- =+\s*([^\n=]+)\s*=+', SEARCH_AND_MODALS_HTML)
print("Sections inside SEARCH_AND_MODALS_HTML:")
for s in sections:
    print(" -", s.strip())

print(f"\nTotal length of SEARCH_AND_MODALS_HTML: {len(SEARCH_AND_MODALS_HTML)} bytes ({len(SEARCH_AND_MODALS_HTML)/1024:.2f} KB)")

