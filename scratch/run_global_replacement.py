# -*- coding: utf-8 -*-
import os
import re

print("=== 1. Updating store_modals_and_search.py ===")
with open('store_modals_and_search.py', 'r', encoding='utf-8') as f:
    sms = f.read()

# 1. Replace WhatsApp Concierge in footer with Store Location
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

if old_wa_concierge in sms:
    sms = sms.replace(old_wa_concierge, new_store_location)
    print("  [SUCCESS] Replaced WhatsApp Concierge with Store Location in footer")
else:
    sms = re.sub(r'<!-- Instant WhatsApp Concierge -->.*?<span>Chat on WhatsApp \(\+91 8933063306\)</span>\s*</a>\s*</div>', new_store_location, sms, flags=re.DOTALL)
    print("  [REGEX] Replaced WhatsApp Concierge with Store Location in footer")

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
if dup_hq in sms:
    sms = sms.replace(dup_hq, clean_hq)
    print("  [SUCCESS] Cleaned duplicate headquarters in column 1")

# 3. Replace floating WhatsApp button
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

if old_float in sms:
    sms = sms.replace(old_float, new_float)
    print("  [SUCCESS] Replaced floating WhatsApp button with floating Store Location button")
else:
    sms = re.sub(r'<!-- =+\s*14\. FLOATING.*?</a>', new_float, sms, flags=re.DOTALL)
    print("  [REGEX] Replaced floating WhatsApp button with floating Store Location button")

# 4. Replace Cart Drawer WhatsApp COD button
old_drawer_btn = """        <button type="button" class="btn-wa-checkout" onclick="checkoutViaWhatsApp()" style="width: 100%; background: #25D366; color: #FFFFFF; border: none; border-radius: 10px; padding: 12px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(37,211,102,0.2);">
          <span>Order on WhatsApp COD (+91 8933063306)</span>
        </button>"""

new_drawer_btn = """        <a href="mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry" class="btn-drawer-email" style="width: 100%; box-sizing: border-box; background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-radius: 10px; padding: 12px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; text-decoration: none; margin-top: 8px;">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #E05A47;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg>
          <span>Email Order Inquiry (info@indigobooks.com)</span>
        </a>"""

if old_drawer_btn in sms:
    sms = sms.replace(old_drawer_btn, new_drawer_btn)
    print("  [SUCCESS] Replaced Cart Drawer button with Email inquiry")
else:
    sms = re.sub(r'<button type="button" class="btn-wa-checkout".*?<span>Order on WhatsApp COD \(\+91 8933063306\)</span>\s*</button>', new_drawer_btn, sms, flags=re.DOTALL)
    print("  [REGEX] Replaced Cart Drawer button with Email inquiry")

# 5. Replace order confirmation ID and link
sms = sms.replace('#IND-893306', '#IND-720491')

old_modal_wa = """        <a id="orderConfirmWaLink" href="https://wa.me/918933063306" target="_blank" style="background: #10B981; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px;">
          <i data-lucide="message-circle" style="width: 16px; height: 16px;"></i> Track Order via WhatsApp (+91 8933063306)
        </a>"""

new_modal_email = """        <a id="orderConfirmWaLink" href="mailto:info@indigobooks.com?subject=Track%20Order" target="_blank" style="background: #1E293B; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(30, 41, 59, 0.3);">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #F59E0B;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg> <span>Track Order via Email: info@indigobooks.com</span>
        </a>"""

if old_modal_wa in sms:
    sms = sms.replace(old_modal_wa, new_modal_email)
    print("  [SUCCESS] Replaced Order Confirmation modal link")
else:
    sms = re.sub(r'<a id="orderConfirmWaLink" href="https://wa\.me/918933063306".*?Track Order via WhatsApp \(\+91 8933063306\)\s*</a>', new_modal_email, sms, flags=re.DOTALL)
    print("  [REGEX] Replaced Order Confirmation modal link")

with open('store_modals_and_search.py', 'w', encoding='utf-8') as f:
    f.write(sms)
print("  Saved store_modals_and_search.py")


print("\n=== 2. Updating assets/theme.css ===")
with open('assets/theme.css', 'r', encoding='utf-8') as f:
    css = f.read()

location_css = """
/* Floating Circular Store Location Button */
.location-tooltip,
.store-location-tooltip {
  display: none !important;
}
@media (min-width: 901px) {
  .floating-store-location-btn:hover .store-location-tooltip,
  .store-location-float-btn:hover .store-location-tooltip {
    display: block !important;
    position: absolute !important;
    right: 64px !important;
    background: #0F172A !important;
    color: #FFFFFF !important;
    padding: 6px 14px !important;
    border-radius: 6px !important;
    font-size: 12px !important;
    white-space: nowrap !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25) !important;
    pointer-events: none !important;
    border: 1px solid rgba(255, 255, 255, 0.15) !important;
  }
}
.floating-store-location-btn,
.store-location-float-btn {
  position: fixed;
  bottom: 24px;
  right: 24px;
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: #E05A47;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 18px rgba(224, 90, 71, 0.45);
  z-index: 99999;
  text-decoration: none;
  transition: all 0.25s ease;
  overflow: visible !important;
  border: 2px solid #FFFFFF;
}
.floating-store-location-btn:hover,
.store-location-float-btn:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 8px 24px rgba(224, 90, 71, 0.6);
  background: #C84635;
}
.floating-store-location-btn svg,
.store-location-float-btn svg {
  width: 26px !important;
  height: 26px !important;
  color: #FFFFFF !important;
}
"""

if 'floating-store-location-btn' not in css:
    css += location_css
    with open('assets/theme.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("  [SUCCESS] Added floating store location button CSS to assets/theme.css")
else:
    print("  [INFO] floating-store-location-btn CSS already present in assets/theme.css")


print("\n=== 3. Updating sync_preview_to_shopify.py ===")
with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    sync_code = f.read()

# Update extraction check
old_wa_extract = """# 5. Extract Floating WhatsApp button
wa_start = html.find('class="floating-store-location-btn"', footer_end)
if wa_start == -1:
    wa_start = html.find('class="floating-wa-btn', footer_end)
if wa_start != -1:
    wa_start = html.rfind('<a', 0, wa_start)
    wa_end = html.find('</a>', wa_start) + len('</a>')
    assert wa_start != -1 and wa_end != -1, "Could not find floating WhatsApp button"
    wa_float_html = html[wa_start:wa_end].strip()"""

new_wa_extract = """# 5. Extract Floating Store Location button
wa_start = html.find('class="floating-store-location-btn"', footer_end)
if wa_start == -1:
    wa_start = html.find('class="floating-wa-btn', footer_end)
if wa_start != -1:
    wa_start = html.rfind('<a', 0, wa_start)
    wa_end = html.find('</a>', wa_start) + len('</a>')
    assert wa_start != -1 and wa_end != -1, "Could not find floating store location button"
    wa_float_html = html[wa_start:wa_end].strip()"""

if old_wa_extract in sync_code:
    sync_code = sync_code.replace(old_wa_extract, new_wa_extract)

# Update layout comment
sync_code = sync_code.replace("<!-- 4. GLOBAL FLOATING WHATSAPP BUTTON -->", "<!-- 4. GLOBAL FLOATING STORE LOCATION BUTTON -->")

# Update SVG safety in sync_preview_to_shopify.py
old_svg_wa = """.floating-wa-btn svg {
        width: 28px !important;
        height: 28px !important;
      }"""
new_svg_loc = """.floating-store-location-btn svg,
      .store-location-float-btn svg,
      .floating-wa-btn svg {
        width: 26px !important;
        height: 26px !important;
      }"""
if old_svg_wa in sync_code:
    sync_code = sync_code.replace(old_svg_wa, new_svg_loc)

with open('sync_preview_to_shopify.py', 'w', encoding='utf-8') as f:
    f.write(sync_code)
print("  [SUCCESS] Updated sync_preview_to_shopify.py")


print("\n=== 4. Updating snippets/whatsapp-button.liquid ===")
for p in ['snippets/whatsapp-button.liquid', 'indigo-books-shopify-theme/snippets/whatsapp-button.liquid']:
    if os.path.exists(p):
        with open(p, 'r', encoding='utf-8') as f:
            c = f.read()
        c = c.replace("'918933063306'", "''")
        c = c.replace("+91 8933063306", "info@indigobooks.com")
        c = c.replace("918933063306", "info@indigobooks.com")
        with open(p, 'w', encoding='utf-8') as f:
            f.write(c)
        print(f"  [SUCCESS] Updated {p}")


print("\n=== 5. Updating JavaScript runtime files ===")
js_files = [
    'assets/theme.js',
    'assets/store-engine.js',
    'assets/whatsapp-commerce.js',
    'indigo-books-shopify-theme/assets/theme.js',
    'indigo-books-shopify-theme/assets/store-engine.js',
    'indigo-books-shopify-theme/assets/whatsapp-commerce.js',
    'generate_store_scripts.py',
    'execute_master_rebuild.py',
    'temp_clean_script.js',
    'temp_node_check.js'
]

for jf in js_files:
    if os.path.exists(jf):
        with open(jf, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        if '8933063306' in content:
            content = content.replace("https://wa.me/918933063306?text=", "mailto:info@indigobooks.com?subject=Book%20Inquiry&body=")
            content = content.replace("https://wa.me/918933063306", "mailto:info@indigobooks.com")
            content = content.replace("+91 8933063306", "info@indigobooks.com")
            content = content.replace("918933063306", "info@indigobooks.com")
            with open(jf, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"  [SUCCESS] Cleaned 8933063306 from {jf}")


print("\n=== 6. Updating AGENTS.md ===")
if os.path.exists('AGENTS.md'):
    with open('AGENTS.md', 'r', encoding='utf-8') as f:
        doc = f.read()
    doc = doc.replace("WhatsApp & Customer Support: **+91 8933063306** | Email: **info@indigobooks.com**", "Customer Support & Orders: **info@indigobooks.com** | Headquarters: **Prayagraj, Uttar Pradesh, India**")
    doc = doc.replace("WhatsApp: 918933063306", "Support: info@indigobooks.com")
    doc = doc.replace("+91 8933063306", "info@indigobooks.com")
    doc = doc.replace("`918933063306`", "`info@indigobooks.com`")
    doc = doc.replace("918933063306", "info@indigobooks.com")
    with open('AGENTS.md', 'w', encoding='utf-8') as f:
        f.write(doc)
    print("  [SUCCESS] Updated AGENTS.md")

print("\n=== ALL REPLACEMENTS FINISHED CLEANLY ===")
