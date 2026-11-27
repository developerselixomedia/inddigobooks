with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re

start = html.find('id="orderConfirmationModal"')
start = html.rfind('<div', 0, start)
print("Start pos:", start)

# Balanced div parser
pos = start + 4
depth = 1
while depth > 0 and pos < len(html):
    next_open = html.find('<div', pos)
    next_close = html.find('</div>', pos)
    if next_close == -1:
        print("ERROR: No closing div found!")
        break
    if next_open != -1 and next_open < next_close:
        depth += 1
        pos = next_open + 4
    else:
        depth -= 1
        pos = next_close + 6

print("End pos of orderConfirmationModal:", pos)
print("True length of orderConfirmationModal:", pos - start)
print("Tail of orderConfirmationModal:")
print(html[pos-300:pos])

print("\nWhat comes immediately after orderConfirmationModal?")
print(html[pos:pos+400])
