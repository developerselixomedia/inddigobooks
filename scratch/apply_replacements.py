# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from store_modals_and_search import SEARCH_AND_MODALS_HTML
html = SEARCH_AND_MODALS_HTML

print("Initial 8933063306 count:", html.count("8933063306"))

# Block 1: Footer WhatsApp Concierge -> Store Location
start1 = html.find('<!-- Instant WhatsApp Concierge -->')
end1 = html.find('</div>\n\n      </div>\n\n      <div class="footer-bottom-row">') + 6
assert start1 != -1 and end1 != -1, "Concierge not found"

new_block1 = """<!-- Store Location & Visitor Desk -->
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

html = html[:start1] + new_block1 + html[end1:]
print("Step 1 done. 8933063306 count:", html.count("8933063306"))

# Block 2: Floating WhatsApp Button -> Floating Store Location Button
pos2 = html.find('floating-wa-btn')
assert pos2 != -1, "floating-wa-btn not found"
start2 = html.rfind('<!--', 0, pos2)
end2 = html.find('</a>', pos2) + 4

new_block2 = """<!-- =========================================================================
       12. FLOATING STORE LOCATION BUTTON (PRAYAGRAJ, UP, INDIA)
       ========================================================================= -->
  <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="floating-store-location-btn store-location-float-btn" aria-label="Visit Indigo Books Store in Prayagraj, Uttar Pradesh" title="Visit Indigo Books Store in Prayagraj, Uttar Pradesh">
    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>
    <span class="store-location-tooltip">Visit Store: Prayagraj, UP</span>
  </a>"""

html = html[:start2] + new_block2 + html[end2:]
print("Step 2 done. 8933063306 count:", html.count("8933063306"))

# Block 3: Cart Drawer WhatsApp Button -> Email Inquiry Button
pos3 = html.find('class="btn-wa-checkout"')
assert pos3 != -1, "btn-wa-checkout not found"
btn_start = html.rfind('<button', 0, pos3)
btn_end = html.find('</button>', pos3) + 9

new_block3 = """<a href="mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry" class="btn-drawer-email" style="width: 100%; box-sizing: border-box; background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-radius: 10px; padding: 12px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; text-decoration: none; margin-top: 8px;">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #E05A47;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg>
          <span>Email Order Inquiry (info@indigobooks.com)</span>
        </a>"""

html = html[:btn_start] + new_block3 + html[btn_end:]
print("Step 3 done. 8933063306 count:", html.count("8933063306"))

# Block 4: Order Confirmation Modal link & reference ID
html = html.replace('#IND-893306', '#IND-720491')
pos4 = html.find('id="orderConfirmWaLink"')
assert pos4 != -1, "orderConfirmWaLink not found"
link_start = html.rfind('<a', 0, pos4)
link_end = html.find('</a>', pos4) + 4

new_block4 = """<a id="orderConfirmWaLink" href="mailto:info@indigobooks.com?subject=Track%20Order" target="_blank" style="background: #1E293B; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(30, 41, 59, 0.3);">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #F59E0B;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg> <span>Track Order via Email: info@indigobooks.com</span>
        </a>"""

html = html[:link_start] + new_block4 + html[link_end:]
print("Step 4 done. 8933063306 count:", html.count("8933063306"))

# Block 5: Clean duplicate headquarters in Column 1 if present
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
    print("Step 5 done: Cleaned duplicate headquarters in Column 1")

assert html.count("8933063306") == 0, f"Still has {html.count('8933063306')} occurrences of 8933063306!"

with open('store_modals_and_search.py', 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\nSEARCH_AND_MODALS_HTML = ' + repr(html) + '\n')

print("SUCCESS: store_modals_and_search.py completely cleaned with 0 occurrences!")
