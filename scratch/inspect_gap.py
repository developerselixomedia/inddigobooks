with open('preview.html', 'r', encoding='utf-8') as f:
    html = f.read()

order_confirm_start = html.find('<div id="orderConfirmationModal"')
script_pos = html.find('<script', order_confirm_start)
middle = html[order_confirm_start:script_pos]
print("Length between order_confirm_start and script_pos:", len(middle))

# Where is the </div> that closes orderConfirmationModal?
close_btn = middle.find('closeOrderConfirmationModal()')
print("close_btn pos:", close_btn)
if close_btn != -1:
    after_btn = middle[close_btn:close_btn+500]
    print("After close_btn:\n", after_btn)
    # Find the next </div></div></div>
    triple = middle.find('</div>\n    </div>\n  </div>', close_btn)
    print("triple pos:", triple)
    if triple != -1:
        end_of_modal = triple + len('</div>\n    </div>\n  </div>')
        print("Real end of modal distance:", end_of_modal)
        print("\nWHAT COMES AFTER REAL END OF MODAL AND BEFORE <script???")
        print(middle[end_of_modal:end_of_modal+1000])
