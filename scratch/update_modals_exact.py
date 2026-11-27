# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML

html = SEARCH_AND_MODALS_HTML

# 1. WhatsApp Concierge -> Store Location
old_wa_concierge = """        <!-- Instant WhatsApp Concierge -->
        <div>
          <h4 class="footer-col-title">WhatsApp Concierge</h4>
          <p style="font-size: 13px; color: #94A3B8; line-height: 1.6; margin-bottom: 16px;">
            Order any book or get personalized book suggestions directly on WhatsApp with our Prayagraj team.
          </p>
          <a href="https://wa.me/918933063306?text=Hello%20Indigo%20Books%20Prayagraj!%20I%20would%20like%20recommendations%20for%20reading." target="_blank" class="nav-whatsapp-btn" style="width: 100%; justify-content: center; padding: 12px 18px;">
            <i data-lucide="message-circle" style="width: 16px; height: 16px;"></i>
            <span>Chat on WhatsApp (+91 8933063306)</span>
          </a>
        </div>"""

new_store_location = """        <!-- Store Location & Visitor Desk -->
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

assert old_wa_concierge in html, "old_wa_concierge not found in html"
html = html.replace(old_wa_concierge, new_store_location)
print("1. Replaced WhatsApp Concierge with Store Location")

# 2. Clean duplicate headquarters in column 1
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
    print("2. Cleaned duplicate headquarters in column 1")

# 3. Replace floating button
old_float = """  <!-- =====================================================================
       14. FLOATING WHATSAPP ORDER & ASSISTANCE BUTTON
       ===================================================================== -->
  <a href="https://wa.me/918933063306?text=Hello%20Indigo%20Books%20Prayagraj!%20I%20would%20like%20to%20inquire%20about%20a%20book." target="_blank" class="floating-wa-btn whatsapp-float-btn floating-whatsapp-btn" aria-label="Chat on WhatsApp">
    <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path></svg>
    <span class="wa-tooltip">Order on WhatsApp</span>
  </a>"""

new_float = """  <!-- =====================================================================
       14. FLOATING STORE LOCATION BUTTON (PRAYAGRAJ, UP, INDIA)
       ===================================================================== -->
  <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="floating-store-location-btn store-location-float-btn" aria-label="Visit Indigo Books Store in Prayagraj, Uttar Pradesh" title="Visit Indigo Books Store in Prayagraj, Uttar Pradesh">
    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>
    <span class="store-location-tooltip">Visit Store: Prayagraj, UP</span>
  </a>"""

assert old_float in html, "old_float not found in html"
html = html.replace(old_float, new_float)
print("3. Replaced floating WhatsApp button with floating Store Location button")

# 4. Replace Cart Drawer button
old_drawer_btn = """        <button type="button" class="btn-wa-checkout" onclick="checkoutViaWhatsApp()" style="width: 100%; background: #25D366; color: #FFFFFF; border: none; border-radius: 10px; padding: 12px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(37,211,102,0.2);">
          <span>Order on WhatsApp COD (+91 8933063306)</span>
        </button>"""

new_drawer_btn = """        <a href="mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry" class="btn-drawer-email" style="width: 100%; box-sizing: border-box; background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-radius: 10px; padding: 12px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; text-decoration: none; margin-top: 8px;">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #E05A47;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg>
          <span>Email Order Inquiry (info@indigobooks.com)</span>
        </a>"""

assert old_drawer_btn in html, "old_drawer_btn not found in html"
html = html.replace(old_drawer_btn, new_drawer_btn)
print("4. Replaced Cart Drawer button with Email inquiry")

# 5. Order confirmation modal
old_modal_wa = """        <div id="orderConfirmId" style="font-family: monospace; font-size: 16px; font-weight: 700; color: #0F172A; margin-top: 2px;">#IND-893306</div>
        <div style="font-size: 12px; color: #64748B; margin-top: 8px;">Estimated Dispatch:</div>
        <div style="font-size: 13.5px; font-weight: 600; color: #16A34A;">Same-Day via Express Pan-India Courier</div>
      </div>
      <div style="display: flex; flex-direction: column; gap: 10px;">
        <a id="orderConfirmWaLink" href="https://wa.me/918933063306" target="_blank" style="background: #10B981; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px;">
          <i data-lucide="message-circle" style="width: 16px; height: 16px;"></i> Track Order via WhatsApp (+91 8933063306)
        </a>"""

new_modal_email = """        <div id="orderConfirmId" style="font-family: monospace; font-size: 16px; font-weight: 700; color: #0F172A; margin-top: 2px;">#IND-720491</div>
        <div style="font-size: 12px; color: #64748B; margin-top: 8px;">Estimated Dispatch:</div>
        <div style="font-size: 13.5px; font-weight: 600; color: #16A34A;">Same-Day via Express Pan-India Courier</div>
      </div>
      <div style="display: flex; flex-direction: column; gap: 10px;">
        <a id="orderConfirmWaLink" href="mailto:info@indigobooks.com?subject=Track%20Order" target="_blank" style="background: #1E293B; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(30, 41, 59, 0.3);">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #F59E0B;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg> <span>Track Order via Email: info@indigobooks.com</span>
        </a>"""

assert old_modal_wa in html, "old_modal_wa not found in html"
html = html.replace(old_modal_wa, new_modal_email)
print("5. Replaced Order Confirmation modal link")

print(f"Remaining '8933063306' in html: {html.count('8933063306')}")
assert html.count('8933063306') == 0, f"Expected 0 occurrences, got {html.count('8933063306')}"

with open('store_modals_and_search.py', 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\nSEARCH_AND_MODALS_HTML = ' + repr(html) + '\n')

print("SUCCESS: Updated store_modals_and_search.py with 0 remaining occurrences!")
