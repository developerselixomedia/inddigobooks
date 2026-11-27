# -*- coding: utf-8 -*-
"""
apply_full_godan_fix.py
Eliminates all hardcoded references to 'podium-godan' in the global navbar and express checkout fallback.
Ensures:
1. Header navbar contains ONLY 'Reading Bag', not a hardcoded '1-Click Order' for Godan.
2. openExpressPhoneCheckout guards against empty cart & no active book, redirecting to empty Reading Bag.
3. Book preview in checkout dynamically represents either current PDP book or actual cart items, never default Godan.
4. closeDedicatedProductPage resets currentActivePdpBook to null.
5. All fallbacks in submitExpressPhoneOrder validate targetBook.
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')
import os
import re

# 1. Update build_html_generator.py
print("Step 1: Updating build_html_generator.py...")
with open('build_html_generator.py', 'r', encoding='utf-8') as f:
    bg = f.read()

# Desktop navbar actions
old_desktop = """      <!-- Right: Desktop Reading Bag & 1-Click Express Order -->
      <div class="editorial-header-actions">
        <button type="button" class="btn-reading-bag" onclick="window.toggleCartDrawer ? window.toggleCartDrawer() : null;">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
          <span>Reading Bag (<span id="cartCount">0</span>)</span>
        </button>
        <button type="button" class="btn-1click-express" onclick="window.openQuickOrderModal ? window.openQuickOrderModal('podium-godan') : null;">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#E04F33" stroke-width="2.2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>
          <span>1-Click Order</span>
        </button>
      </div>"""

new_desktop = """      <!-- Right: Desktop Reading Bag -->
      <div class="editorial-header-actions">
        <button type="button" class="btn-reading-bag" onclick="window.toggleCartDrawer ? window.toggleCartDrawer() : null;">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
          <span>Reading Bag (<span id="cartCount">0</span>)</span>
        </button>
      </div>"""

if old_desktop in bg:
    bg = bg.replace(old_desktop, new_desktop)
    print("  -> Desktop header updated successfully.")
else:
    print("  -> Notice: old_desktop pattern not found or already modified.")

# Mobile navbar actions
old_mobile = """      <!-- Right: Mobile Header Quick Actions -->
      <div class="v2-mobile-nav-actions">
        <button type="button" class="v2-mobile-quick-btn" onclick="window.openQuickOrderModal ? window.openQuickOrderModal('podium-godan') : null;" aria-label="1-Click WhatsApp Order" title="1-Click Order">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#E04F33" stroke-width="2.2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon></svg>
        </button>
        <button type="button" class="v2-mobile-bag-btn" onclick="window.toggleCartDrawer ? window.toggleCartDrawer() : null;" aria-label="Reading Bag">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
          <span class="v2-mobile-bag-badge" id="v2MobileBagCount">0</span>
        </button>
      </div>"""

new_mobile = """      <!-- Right: Mobile Header Quick Actions -->
      <div class="v2-mobile-nav-actions">
        <button type="button" class="v2-mobile-bag-btn" onclick="window.toggleCartDrawer ? window.toggleCartDrawer() : null;" aria-label="Reading Bag">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
          <span class="v2-mobile-bag-badge" id="v2MobileBagCount">0</span>
        </button>
      </div>"""

if old_mobile in bg:
    bg = bg.replace(old_mobile, new_mobile)
    print("  -> Mobile header updated successfully.")
else:
    print("  -> Notice: old_mobile pattern not found or already modified.")

with open('build_html_generator.py', 'w', encoding='utf-8') as f:
    f.write(bg)

# 2. Update store_scripts.py
print("Step 2: Updating store_scripts.py...")
with open('store_scripts.py', 'r', encoding='utf-8') as f:
    ss = f.read()

# A. In closeDedicatedProductPage: reset currentActivePdpBook
old_close = """function closeDedicatedProductPage() {
  const homeView = document.getElementById('homepage-view');
  const pdpView = document.getElementById('single-product-page-view');
  const searchView = document.getElementById('indigo-search-results-view');
  if (!pdpView) return;

  pdpView.style.display = 'none';"""

new_close = """function closeDedicatedProductPage() {
  const homeView = document.getElementById('homepage-view');
  const pdpView = document.getElementById('single-product-page-view');
  const searchView = document.getElementById('indigo-search-results-view');
  if (!pdpView) return;

  currentActivePdpBook = null;
  currentActivePdpVariant = null;
  currentPdpQuantity = 1;

  pdpView.style.display = 'none';"""

if old_close in ss:
    ss = ss.replace(old_close, new_close)
    print("  -> closeDedicatedProductPage reset currentActivePdpBook updated.")
else:
    print("  -> Notice: old_close pattern not found.")

# B. In openExpressPhoneCheckout: guard if cart is empty and no book
old_open_guard = """function openExpressPhoneCheckout(bookId, qty) {
  const modal = document.getElementById('indigo-express-checkout-modal') || document.getElementById('expressPhoneCheckoutModal');
  if (!modal) return;"""

new_open_guard = """function openExpressPhoneCheckout(bookId, qty) {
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

if old_open_guard in ss:
    ss = ss.replace(old_open_guard, new_open_guard)
    print("  -> openExpressPhoneCheckout guard updated.")
else:
    print("  -> Notice: old_open_guard pattern not found.")

# C. In openExpressPhoneCheckout: book preview population
old_preview = """  // Populate book preview strip in modal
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

new_preview = """  // Populate book preview strip in modal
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

if old_preview in ss:
    ss = ss.replace(old_preview, new_preview)
    print("  -> openExpressPhoneCheckout preview updated.")
else:
    print("  -> Notice: old_preview pattern not found.")

# D. In openExpressPhoneCheckout: total calculation
old_calc = """  // Calculate order total with authentic pricing
  let total = 299;
  if (currentActivePdpBook) {
    const rawP = currentActivePdpBook.selectedPrice || (currentActivePdpVariant ? currentActivePdpVariant.price : (currentActivePdpBook.rawPrice || currentActivePdpBook.raw_price || currentActivePdpBook.mrp || currentActivePdpBook.price || 299));
    total = window.cleanPrice(rawP, 299) * (currentPdpQuantity || 1);
  } else if (cart && cart.length > 0) {
    total = cart.reduce(function(acc, item) {
      const pr = typeof item.price === 'number' ? item.price : parseFloat(String(item.price).replace(/[^0-9.]/g, '') || 299);
      return acc + (pr * (item.quantity || 1));
    }, 0);
  }"""

new_calc = """  // Calculate order total with authentic pricing
  let total = 0;
  if (currentActivePdpBook) {
    const rawP = currentActivePdpBook.selectedPrice || (currentActivePdpVariant ? currentActivePdpVariant.price : (currentActivePdpBook.rawPrice || currentActivePdpBook.raw_price || currentActivePdpBook.mrp || currentActivePdpBook.price || 0));
    total = (window.cleanPrice ? window.cleanPrice(rawP, 0) : (parseFloat(rawP) || 0)) * (currentPdpQuantity || 1);
  } else if (cart && cart.length > 0) {
    total = cart.reduce(function(acc, item) {
      const pr = typeof item.price === 'number' ? item.price : parseFloat(String(item.price).replace(/[^0-9.]/g, '') || 0);
      return acc + (pr * (item.quantity || 1));
    }, 0);
  }"""

if old_calc in ss:
    ss = ss.replace(old_calc, new_calc)
    print("  -> openExpressPhoneCheckout total calc updated.")
else:
    print("  -> Notice: old_calc pattern not found.")

# E. In submitExpressPhoneOrder: replace hardcoded godan targetBook
old_target = "const targetBook = currentActivePdpBook || (cart && cart.length ? cart[0] : null) || { id: 'podium-godan', title: 'Godan' };"
new_target = """const targetBook = currentActivePdpBook || (cart && cart.length ? cart[0] : null);
    if (!targetBook) {
      alert("No books selected for checkout. Please select a book to order.");
      return false;
    }"""

if old_target in ss:
    ss = ss.replace(old_target, new_target)
    print("  -> submitExpressPhoneOrder targetBook updated.")
else:
    print("  -> Notice: old_target pattern not found.")

# F. In submitExpressPhoneOrder: simulated fallback bookInfo and total
old_sim = """  const orderId = '#IND-' + Math.floor(100000 + Math.random() * 900000);
  const totalEl = document.getElementById('checkoutOrderTotal');
  const total = totalEl ? totalEl.textContent : '₹299.00';
  const numericTotal = parseFloat(total.replace(/[^0-9.]/g, '')) || 299;

  const bookInfo = currentActivePdpBook ? (currentActivePdpBook.title + ' (' + (currentActivePdpBook.selectedFormat || currentActivePdpBook.binding || currentActivePdpBook.format || 'Book') + ')') : 'Indigo Books Collection';"""

new_sim = """  const orderId = '#IND-' + Math.floor(100000 + Math.random() * 900000);
  const totalEl = document.getElementById('checkoutOrderTotal');
  const total = totalEl ? totalEl.textContent : '₹0.00';
  const numericTotal = parseFloat(total.replace(/[^0-9.]/g, '')) || 0;

  const bookInfo = currentActivePdpBook ? (currentActivePdpBook.title + ' (' + (currentActivePdpBook.selectedFormat || currentActivePdpBook.binding || currentActivePdpBook.format || 'Book') + ')') : (cart && cart.length ? (cart.length === 1 ? cart[0].title : (cart.length + ' Books in Reading Bag')) : 'Indigo Books Collection');"""

if old_sim in ss:
    ss = ss.replace(old_sim, new_sim)
    print("  -> submitExpressPhoneOrder simulated order info updated.")
else:
    print("  -> Notice: old_sim pattern not found.")

with open('store_scripts.py', 'w', encoding='utf-8') as f:
    f.write(ss)

print("\nDone applying all Godan bug fixes!")
