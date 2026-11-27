import sys, os
sys.path.insert(0, os.path.abspath('.'))
from store_modals_and_search import SEARCH_AND_MODALS_HTML

slice_1 = SEARCH_AND_MODALS_HTML[41700:53300]
print("Length of first orderConfirmationModal to next section:", len(slice_1))
print("End of slice_1:\n", slice_1[-500:])
