# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML
html = SEARCH_AND_MODALS_HTML

# 1 & 2. WhatsApp Concierge Column -> Store Location Column
old_concierge = html[html.find('<!-- Instant WhatsApp Concierge -->'):html.find('</div>\n\n      </div>\n\n      <div class="footer-bottom-row">') + 6]
new_location = """<!-- Store Location & Visitor Desk -->
        <div>
          <h4 class="footer-col-title">Store Location</h4>
          <p style="font-size: 13px; color: #94A3B8; line-height: 1.6; margin-bottom: 12px;">
            Visit our physical bookstore or contact our team directly from Prayagraj, UP:
          </p>
          <div style="font-size: 12.5px; color: #CBD5E1; margin-bottom: 14px; line-height: 1.6;">
            <strong>Indigo Books India</strong><br>
            Prayagraj, Uttar Pradesh, India<br>
            <span style="color: #E05A47; font-weight: 600;">Email: info@indigobooks.com</span>
          </div>
          <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="nav-location-btn" style="width: 100%; justify-content: center; padding: 12px 18px; display: inline-flex; align-items: center; gap: 8px; background: #E05A47; color: #FFFFFF; font-weight: 700; font-size: 13px; border-radius: 8px; text-decoration: none; transition: background 0.2s;">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>
            <span>Get Directions on Google Maps</span>
          </a>
        </div>"""
html = html.replace(old_concierge, new_location)
print("1. Replaced WhatsApp Concierge column with Store Location column")

# 3. Floating WhatsApp button -> Floating Store Location button
old_float_start = html.find('<!-- =====================================================================\n       14. FLOATING')
old_float_end = html.find('</a>', old_float_start) + 4
old_float = html[old_float_start:old_float_end]
new_float = """<!-- =====================================================================
       14. FLOATING STORE LOCATION BUTTON (PRAYAGRAJ, UP, INDIA)
       ===================================================================== -->
  <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="floating-store-location-btn store-location-float-btn" aria-label="Visit Indigo Books Store in Prayagraj, Uttar Pradesh" title="Visit Indigo Books Store in Prayagraj, Uttar Pradesh">
    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>
    <span class="store-location-tooltip">Visit Store: Prayagraj, UP</span>
  </a>"""
html = html.replace(old_float, new_float)
print("2. Replaced floating WhatsApp button with Store Location button")

# 4. Cart Drawer WhatsApp COD button -> Email Inquiry button
old_cart_btn_start = html.find('<button type="button" class="btn-wa-checkout"')
old_cart_btn_end = html.find('</button>', old_cart_btn_start) + 9
old_cart_btn = html[old_cart_btn_start:old_cart_btn_end]
new_cart_btn = """<a href="mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry" class="btn-drawer-email" style="width: 100%; box-sizing: border-box; background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-radius: 10px; padding: 12px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; text-decoration: none; margin-top: 8px;">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #E05A47;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg>
          <span>Email Order Inquiry (info@indigobooks.com)</span>
        </a>"""
html = html.replace(old_cart_btn, new_cart_btn)
print("3. Replaced Cart Drawer WhatsApp button with Email Inquiry button")

# 5 & 6. Order Confirmation Modal link & ID
html = html.replace('#IND-893306', '#IND-720491')
old_modal_start = html.find('<a id="orderConfirmWaLink"')
old_modal_end = html.find('</a>', old_modal_start) + 4
old_modal = html[old_modal_start:old_modal_end]
new_modal = """<a id="orderConfirmWaLink" href="mailto:info@indigobooks.com?subject=Track%20Order" target="_blank" style="background: #1E293B; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(30, 41, 59, 0.3);">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #F59E0B;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg> <span>Track Order via Email: info@indigobooks.com</span>
        </a>"""
html = html.replace(old_modal, new_modal)
print("4. Replaced Order Confirmation modal WhatsApp button with Email tracking")

# Clean duplicate headquarters in Column 1 if present
dup_hq = """          <div style="font-size: 12px; color: #64748B;">
            Headquarters: Prayagraj, Uttar Pradesh, India<br>
            Headquarters: Prayagraj, Uttar Pradesh, India<br>
            Email: info@indigobooks.com
          </div>"""
clean_hq = """          <div style="font-size: 12.5px; color: #94A3B8; line-height: 1.6;">
            Headquarters: Prayagraj, Uttar Pradesh, India<br>
            Email: <a href="mailto:info@indigobooks.com" style="color: #E05A47; text-decoration: none; font-weight: 600;">info@indigobooks.com</a>
          </div>"""
if dup_hq in html:
    html = html.replace(dup_hq, clean_hq)
    print("5. Cleaned duplicate headquarters in Column 1")

print(f"Final count of '8933063306' in html: {html.count('8933063306')}")
assert html.count('8933063306') == 0, f"Error: {html.count('8933063306')} occurrences remaining!"

with open('store_modals_and_search.py', 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\nSEARCH_AND_MODALS_HTML = ' + repr(html) + '\n')

print("SUCCESS: store_modals_and_search.py updated with 0 occurrences!")
