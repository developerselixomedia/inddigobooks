with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

order_confirm_start = html.find('<div id="orderConfirmationModal"')
script_pos = html.find('<script', order_confirm_start)
print(f"order_confirm_start: {order_confirm_start}")
print(f"script_pos: {script_pos}")
print(f"Distance: {script_pos - order_confirm_start}")

# Look at what is inside that span:
snippet = html[order_confirm_start:order_confirm_start + 1000]
print("Starts with:\n", snippet)

# Find where the actual </div> for orderConfirmationModal is!
# Count nested <div>
pos = order_confirm_start + len('<div id="orderConfirmationModal"')
depth = 1
while depth > 0 and pos < len(html):
    next_open = html.find('<div', pos)
    next_close = html.find('</div>', pos)
    if next_close == -1:
        break
    if next_open != -1 and next_open < next_close:
        depth += 1
        pos = next_open + 4
    else:
        depth -= 1
        pos = next_close + 6

print(f"Actual closing of orderConfirmationModal is at pos: {pos}")
print(f"Actual size of orderConfirmationModal: {pos - order_confirm_start} bytes")

print("\nWhat came between pos and script_pos??")
print(html[pos:pos+1000])
