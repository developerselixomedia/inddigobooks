import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML

last_modal = SEARCH_AND_MODALS_HTML[350250:]
print("Length of last modal block:", len(last_modal))
print(last_modal)
