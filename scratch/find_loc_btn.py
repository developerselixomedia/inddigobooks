with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

footer_start = html.find('<footer class="site-footer"')
footer_end = html.find('</footer>', footer_start) + len('</footer>')
print("footer_start:", footer_start)
print("footer_end:", footer_end)

wa_pos = html.find('floating-store-location-btn', footer_end)
print("floating-store-location-btn pos after footer_end:", wa_pos)
if wa_pos == -1:
    wa_pos = html.find('floating-store-location-btn')
    print("floating-store-location-btn pos anywhere:", wa_pos)
