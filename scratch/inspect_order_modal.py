with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

order_confirm_start = html.find('id="orderConfirmationModal"')
print("Surrounding text from order_confirm_start to + 5000:")
print(html[order_confirm_start:order_confirm_start + 4000])

# Find where </aside> or </div> ends orderConfirmationModal
modal_slice = html[order_confirm_start:order_confirm_start+5000]
close_btn = modal_slice.find('closeOrderConfirmationModal')
print("close button occurrences:")
for m in re.finditer(r'closeOrderConfirmationModal', modal_slice):
    print(m.start())
