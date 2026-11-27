# 1. Update build_html_generator.py
with open('build_html_generator.py', 'r', encoding='utf-8') as f:
    bg_code = f.read()

# Replace desktop header actions
old_desktop_actions = """        <button type="button" class="btn-reading-bag" onclick="window.toggleCartDrawer ? window.toggleCartDrawer() : null;">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
          <span>Reading Bag (<span id="cartCount">0</span>)</span>
        </button>
        <button type="button" class="btn-1click-express" onclick="window.openQuickOrderModal ? window.openQuickOrderModal('podium-godan') : null;">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#E04F33" stroke-width="2.2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>
          <span>1-Click Order</span>
        </button>"""

new_desktop_actions = """        <button type="button" class="btn-reading-bag" onclick="window.toggleCartDrawer ? window.toggleCartDrawer() : null;">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
          <span>Reading Bag (<span id="cartCount">0</span>)</span>
        </button>"""

if old_desktop_actions in bg_code:
    bg_code = bg_code.replace(old_desktop_actions, new_desktop_actions)
    print("Replaced desktop header actions in build_html_generator.py")
else:
    print("Warning: old_desktop_actions not found in build_html_generator.py")

# Replace mobile header actions
old_mobile_actions = """      <div class="v2-mobile-nav-actions">
        <button type="button" class="v2-mobile-quick-btn" onclick="window.openQuickOrderModal ? window.openQuickOrderModal('podium-godan') : null;" aria-label="1-Click WhatsApp Order" title="1-Click Order">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#E04F33" stroke-width="2.2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>
        </button>
        <button type="button" class="v2-mobile-bag-btn" onclick="window.toggleCartDrawer ? window.toggleCartDrawer() : null;" aria-label="Reading Bag">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
          <span class="v2-mobile-bag-badge" id="v2MobileBagCount">0</span>
        </button>
      </div>"""

new_mobile_actions = """      <div class="v2-mobile-nav-actions">
        <button type="button" class="v2-mobile-bag-btn" onclick="window.toggleCartDrawer ? window.toggleCartDrawer() : null;" aria-label="Reading Bag">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
          <span class="v2-mobile-bag-badge" id="v2MobileBagCount">0</span>
        </button>
      </div>"""

if old_mobile_actions in bg_code:
    bg_code = bg_code.replace(old_mobile_actions, new_mobile_actions)
    print("Replaced mobile header actions in build_html_generator.py")
else:
    print("Warning: old_mobile_actions not found in build_html_generator.py")

with open('build_html_generator.py', 'w', encoding='utf-8') as f:
    f.write(bg_code)

# 2. Update store_scripts.py
with open('store_scripts.py', 'r', encoding='utf-8') as f:
    ss_code = f.read()

# Replace empty check in openExpressPhoneCheckout
old_open_start = """function openExpressPhoneCheckout(bookId, qty) {
  const modal = document.getElementById('indigo-express-checkout-modal') || document.getElementById('expressPhoneCheckoutModal');
  if (!modal) return;"""

new_open_start = """function openExpressPhoneCheckout(bookId, qty) {
  const modal = document.getElementById('indigo-express-checkout-modal') || document.getElementById('expressPhoneCheckoutModal');
  if (!modal) return;

  // If no specific book requested, check if cart has items
  if (!bookId && !currentActivePdpBook && (!cart || cart.length === 0)) {
    if (typeof toggleCartDrawer === 'function') {
      toggleCartDrawer(true);
    } else if (typeof window.toggleCartDrawer === 'function') {
      window.toggleCartDrawer(true);
    } else {
      alert("Your reading bag is currently empty! Please choose a book first.");
    }
    return;
  }"""

if old_open_start in ss_code:
    ss_code = ss_code.replace(old_open_start, new_open_start)
    print("Updated openExpressPhoneCheckout start in store_scripts.py")
else:
    print("Warning: old_open_start not found in store_scripts.py")

# Replace book preview population in openExpressPhoneCheckout
old_preview_pop = """  // Populate book preview strip in modal
  const prevWrap = document.getElementById('checkoutBookPreview');
  const prevThumb = document.getElementById('checkoutBookThumb');
  const prevTitle = document.getElementById('checkoutBookTitle');
  const prevMeta = document.getElementById('checkoutBookMeta');
  if (currentActivePdpBook) {
    if (prevWrap) prevWrap.style.display = 'flex';
    if (prevThumb) {
      prevThumb.src = currentActivePdpBook.cover || '';
      prevThumb.style.display = currentActivePdpBook.cover ? 'block' : 'none';
    }
    if (prevTitle) prevTitle.textContent = currentActivePdpBook.title || 'Book';
    if (prevMeta) {
      const fmt = currentActivePdpBook.selectedFormat || currentActivePdpBook.binding || currentActivePdpBook.format || 'Paperback';
      const auth = currentActivePdpBook.author || 'Indigo Books';
      prevMeta.textContent = fmt + ' • ' + auth;
    }
  } else {
    if (prevWrap) prevWrap.style.display = 'none';
  }"""

new_preview_pop = """  // Populate book preview strip in modal
  const prevWrap = document.getElementById('checkoutBookPreview');
  const prevThumb = document.getElementById('checkoutBookThumb');
  const prevTitle = document.getElementById('checkoutBookTitle');
  const prevMeta = document.getElementById('checkoutBookMeta');
  if (currentActivePdpBook) {
    if (prevWrap) prevWrap.style.display = 'flex';
    if (prevThumb) {
      prevThumb.src = currentActivePdpBook.cover || currentActivePdpBook.image || '';
      prevThumb.style.display = (currentActivePdpBook.cover || currentActivePdpBook.image) ? 'block' : 'none';
    }
    if (prevTitle) prevTitle.textContent = currentActivePdpBook.title || 'Book';
    if (prevMeta) {
      const fmt = currentActivePdpBook.selectedFormat || currentActivePdpBook.binding || currentActivePdpBook.format || 'Paperback';
      const auth = currentActivePdpBook.author || 'Indigo Books';
      prevMeta.textContent = fmt + ' • ' + auth;
    }
  } else if (cart && cart.length > 0) {
    const firstItem = cart[0];
    if (prevWrap) prevWrap.style.display = 'flex';
    if (prevThumb) {
      prevThumb.src = firstItem.image || firstItem.cover || '';
      prevThumb.style.display = (firstItem.image || firstItem.cover) ? 'block' : 'none';
    }
    if (prevTitle) {
      prevTitle.textContent = cart.length === 1 ? (firstItem.title || 'Book') : (cart.length + ' Books in Reading Bag');
    }
    if (prevMeta) {
      prevMeta.textContent = cart.length === 1 ? ((firstItem.binding || firstItem.format || 'Paperback') + ' • ' + (firstItem.author || 'Indigo Books')) : 'Selected Editions • Pan-India Courier';
    }
  } else {
    if (prevWrap) prevWrap.style.display = 'none';
  }"""

if old_preview_pop in ss_code:
    ss_code = ss_code.replace(old_preview_pop, new_preview_pop)
    print("Updated book preview population in store_scripts.py")
else:
    print("Warning: old_preview_pop not found in store_scripts.py")

# Replace targetBook in submitExpressPhoneOrder
old_target = "const targetBook = currentActivePdpBook || (cart && cart.length ? cart[0] : null) || { id: 'podium-godan', title: 'Godan' };"
new_target = """const targetBook = currentActivePdpBook || (cart && cart.length ? cart[0] : null);
    if (!targetBook) {
      alert("No books selected for checkout. Please select a book to order.");
      return false;
    }"""

if old_target in ss_code:
    ss_code = ss_code.replace(old_target, new_target)
    print("Updated targetBook in submitExpressPhoneOrder in store_scripts.py")
else:
    print("Warning: old_target not found in store_scripts.py")

with open('store_scripts.py', 'w', encoding='utf-8') as f:
    f.write(ss_code)

print("All fixes applied.")
