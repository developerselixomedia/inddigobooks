# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML
html = SEARCH_AND_MODALS_HTML

print("Initial count:", html.count("8933063306"))

# 1. Target 5 & 6 (Order Confirm Modal) - replace first because it's latest in string
modal_idx = html.find('id="orderConfirmWaLink"')
modal_start = html.rfind('<a', 0, modal_idx)
modal_end = html.find('</a>', modal_idx) + 4
new_modal = """<a id="orderConfirmWaLink" href="mailto:info@indigobooks.com?subject=Track%20Order" target="_blank" style="background: #1E293B; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(30, 41, 59, 0.3);">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #F59E0B;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg> <span>Track Order via Email: info@indigobooks.com</span>
        </a>"""
html = html[:modal_start] + new_modal + html[modal_end:]
html = html.replace('#IND-893306', '#IND-720491')
print("After modal:", html.count("8933063306"))

# 2. Target 4 (Cart Drawer button)
cart_idx = html.find('class="btn-wa-checkout"')
cart_start = html.rfind('<button', 0, cart_idx)
cart_end = html.find('</button>', cart_idx) + 9
new_cart = """<a href="mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry" class="btn-drawer-email" style="width: 100%; box-sizing: border-box; background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-radius: 10px; padding: 12px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; text-decoration: none; margin-top: 8px;">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #E05A47;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg>
          <span>Email Order Inquiry (info@indigobooks.com)</span>
        </a>"""
html = html[:cart_start] + new_cart + html[cart_end:]
print("After cart drawer:", html.count("8933063306"))

# 3. Target 3 (Floating button)
float_idx = html.find('class="floating-wa-btn')
float_start = html.rfind('<!--', 0, float_idx)
float_end = html.find('</a>', float_idx) + 4
new_float = """<!-- =========================================================================
       12. FLOATING STORE LOCATION BUTTON (PRAYAGRAJ, UP, INDIA)
       ========================================================================= -->
  <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="floating-store-location-btn store-location-float-btn" aria-label="Visit Indigo Books Store in Prayagraj, Uttar Pradesh" title="Visit Indigo Books Store in Prayagraj, Uttar Pradesh">
    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>
    <span class="store-location-tooltip">Visit Store: Prayagraj, UP</span>
  </a>"""
html = html[:float_start] + new_float + html[float_end:]
print("After float button:", html.count("8933063306"))

# 4. Target 1 & 2 (Footer Concierge column -> Store Location)
concierge_idx = html.find('<!-- Instant WhatsApp Concierge -->')
concierge_end = html.find('</div>\n\n      </div>\n\n      <div class="footer-bottom-row">') + 6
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
html = html[:concierge_idx] + new_location + html[concierge_end:]
print("After concierge column:", html.count("8933063306"))

# 5. Clean duplicate headquarters in Column 1 if present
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
    print("Cleaned duplicate headquarters in Column 1")

assert html.count("8933063306") == 0, f"Error: Still has {html.count('8933063306')} occurrences of 8933063306!"

with open('store_modals_and_search.py', 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\nSEARCH_AND_MODALS_HTML = ' + repr(html) + '\n')

print("SUCCESS: store_modals_and_search.py now has exactly 0 occurrences of 8933063306!")
