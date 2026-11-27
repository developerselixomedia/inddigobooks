import sys, os, re
sys.path.insert(0, os.path.abspath('.'))
from build_html_generator import build_preview_html

html = build_preview_html()
all_wa = [m.start() for m in re.finditer(r'floating-store-location-btn', html)]
print("All floating-store-location-btn occurrences:", all_wa)

all_footers = [m.start() for m in re.finditer(r'<footer class="site-footer"', html)]
print("All footer occurrences:", all_footers)

for wa in all_wa:
    print(f"wa pos {wa}: snippet -> {html[wa-50:wa+100]}")
