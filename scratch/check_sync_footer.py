# -*- coding: utf-8 -*-
with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

footer_start = html.find('<footer class="site-footer">')
footer_end = html.find('</footer>', footer_start) + len('</footer>')
print("footer_start:", footer_start, "footer_end:", footer_end)

loc1 = html.find('class="floating-store-location-btn"')
loc2 = html.find('floating-store-location-btn')
print("class='floating-store-location-btn' pos:", loc1)
print("floating-store-location-btn pos:", loc2)
if loc2 != -1:
    print("loc2 snippet:", repr(html[loc2-50:loc2+80]))
