# -*- coding: utf-8 -*-
import os
import re

print("Starting replacement of WhatsApp / Phone number with Store Location & Email (info@indigobooks.com)...")

# 1. Update store_modals_and_search.py
with open("store_modals_and_search.py", "r", encoding="utf-8") as f:
    sms = f.read()

# Replace footer direct desk & phone
sms = sms.replace("Direct Desk: +91 8933063306<br>", "Headquarters: Prayagraj, Uttar Pradesh, India<br>")
sms = sms.replace("Direct Desk: +91 8933063306", "Headquarters: Prayagraj, Uttar Pradesh, India")

# Replace Customer Care links
old_cc = """        <!-- Reader Support & Policies -->\\n        <div>\\n          <h4 class="footer-col-title">Customer Care</h4>\\n          <ul class="footer-links-list">\\n            <li><a href="https://wa.me/918933063306?text=Hello%20Indigo%20Books!%20I%20would%20like%20to%20track%20my%20order." target="_blank">Track Your Order</a></li>\\n            <li><a href="https://wa.me/918933063306?text=What%20is%20the%20shipping%20time%20for%20my%20pincode?" target="_blank">Shipping &amp; Delivery Policy</a></li>\\n            <li><a href="https://wa.me/918933063306?text=I%20need%20help%20with%20a%20replacement%20or%20return." target="_blank">Easy Returns &amp; Replacements</a></li>\\n            <li><a href="https://wa.me/918933063306?text=Bulk%20School%20or%20Library%20order%20inquiry." target="_blank">Bulk / Library / School Orders</a></li>\\n            <li><a href="https://wa.me/918933063306?text=Hello!%20I%20have%20a%20question%20about%20Cash%20on%20Delivery." target="_blank">Cash on Delivery (COD) FAQ</a></li>\\n          </ul>\\n        </div>"""

new_cc = """        <!-- Reader Support & Policies -->\\n        <div>\\n          <h4 class="footer-col-title">Customer Care</h4>\\n          <ul class="footer-links-list">\\n            <li><a href="mailto:info@indigobooks.com?subject=Track%20Order">Track Your Order</a></li>\\n            <li><a href="mailto:info@indigobooks.com?subject=Shipping%20Policy%20Inquiry">Shipping &amp; Delivery Policy</a></li>\\n            <li><a href="mailto:info@indigobooks.com?subject=Return%20or%20Replacement%20Inquiry">Easy Returns &amp; Replacements</a></li>\\n            <li><a href="mailto:info@indigobooks.com?subject=Bulk%20Order%20Inquiry">Bulk / Library / School Orders</a></li>\\n            <li><a href="mailto:info@indigobooks.com?subject=COD%20FAQ%20Inquiry">Cash on Delivery (COD) FAQ</a></li>\\n            <li><a href="mailto:info@indigobooks.com" style="color: #E05A47; font-weight: 700;">Reach Us: info@indigobooks.com</a></li>\\n          </ul>\\n        </div>"""

if old_cc in sms:
    sms = sms.replace(old_cc, new_cc)
else:
    # Regex fallback for customer care
    sms = re.sub(
        r'<h4 class="footer-col-title">Customer Care</h4>.*?</ul>',
        r'<h4 class="footer-col-title">Customer Care</h4>\\n          <ul class="footer-links-list">\\n            <li><a href="mailto:info@indigobooks.com?subject=Track%20Order">Track Your Order</a></li>\\n            <li><a href="mailto:info@indigobooks.com?subject=Shipping%20Policy%20Inquiry">Shipping &amp; Delivery Policy</a></li>\\n            <li><a href="mailto:info@indigobooks.com?subject=Return%20or%20Replacement%20Inquiry">Easy Returns &amp; Replacements</a></li>\\n            <li><a href="mailto:info@indigobooks.com?subject=Bulk%20Order%20Inquiry">Bulk / Library / School Orders</a></li>\\n            <li><a href="mailto:info@indigobooks.com?subject=COD%20FAQ%20Inquiry">Cash on Delivery (COD) FAQ</a></li>\\n            <li><a href="mailto:info@indigobooks.com" style="color: #E05A47; font-weight: 700;">Reach Us: info@indigobooks.com</a></li>\\n          </ul>',
        sms,
        flags=re.DOTALL
    )

# Replace Column 4: WhatsApp Concierge -> Store Location
sms = re.sub(
    r'<h4 class="footer-col-title">WhatsApp Concierge</h4>.*?Chat on WhatsApp \(\+91 8933063306\)</span>\\s*</a>\\s*</div>',
    r'<h4 class="footer-col-title">Store Location</h4>\\n          <p style="font-size: 13px; color: #94A3B8; line-height: 1.6; margin-bottom: 12px;">\\n            Visit our central bookstore &amp; literary distribution hub in Prayagraj.\\n          </p>\\n          <div style="font-size: 12.5px; color: #CBD5E1; line-height: 1.6; margin-bottom: 14px;">\\n            <strong>Indigo Books India</strong><br>\\n            Prayagraj, Uttar Pradesh, India<br>\\n            Email: <a href="mailto:info@indigobooks.com" style="color: #E05A47; text-decoration: none;">info@indigobooks.com</a>\\n          </div>\\n          <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" style="display: inline-flex; align-items: center; gap: 8px; background: #E05A47; color: #FFFFFF; padding: 10px 18px; border-radius: 8px; font-weight: 700; font-size: 13px; text-decoration: none; box-shadow: 0 4px 12px rgba(224,90,71,0.25);">\\n            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>\\n            <span>View Store Location &rarr;</span>\\n          </a>\\n        </div>',
    sms,
    flags=re.DOTALL
)

# Replace floating WhatsApp button with floating Store Location button
old_floating_pattern = r'<!-- ===+\\s+12\. FLOATING WHATSAPP BUTTON.*?</a>'
new_floating_btn = r"""<!-- =========================================================================
       12. FLOATING STORE LOCATION BUTTON
       ========================================================================= -->\\n  <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="floating-store-location-btn" aria-label="Visit Indigo Books Store Location in Prayagraj" title="Store Location: Prayagraj, UP">\\n    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>\\n    <span>Store Location &bull; Prayagraj</span>\\n  </a>"""

sms = re.sub(old_floating_pattern, new_floating_btn, sms, flags=re.DOTALL)

# Replace Cart Drawer WhatsApp button
sms = re.sub(
    r'<button type="button" class="btn-drawer-whatsapp".*?<span>Order on WhatsApp COD \(\+91 8933063306\)</span>\s*</button>',
    r'<a href="mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry%20Indigo%20Books" style="display: flex; align-items: center; justify-content: center; gap: 8px; width: 100%; background: #0F172A; color: #FFFFFF; font-size: 13.5px; font-weight: 600; padding: 12px 18px; border-radius: 8px; text-decoration: none; box-shadow: 0 4px 12px rgba(15,23,42,0.2);">\\n          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg>\\n          <span>Reach Us: info@indigobooks.com</span>\\n        </a>',
    sms,
    flags=re.DOTALL
)

# Replace UPI and Track on WhatsApp links in Confirmation Modal
sms = sms.replace("8933063306@paytm", "indigobooks@paytm")
sms = re.sub(
    r'<a id="orderConfirmWaLink" href="https://wa\.me/918933063306".*?Track Order via WhatsApp \(\+91 8933063306\)\s*</a>',
    r'<a id="orderConfirmWaLink" href="mailto:info@indigobooks.com?subject=Order%20Confirmation%20Inquiry" style="background: #0F172A; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px;">\\n          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg> Reach Customer Care: info@indigobooks.com\\n        </a>',
    sms,
    flags=re.DOTALL
)

with open("store_modals_and_search.py", "w", encoding="utf-8") as f:
    f.write(sms)
print("store_modals_and_search.py updated successfully.")

# 2. Update build_html_generator.py (Drawer WhatsApp button)
with open("build_html_generator.py", "r", encoding="utf-8") as f:
    bhg = f.read()

bhg = re.sub(
    r'<a href="https://wa\.me/918933063306\?text=[^"]*" target="_blank" rel="noopener noreferrer" class="v2-drawer-wa-btn">.*?<span>WhatsApp Order \(\+91 8933063306\)</span>\s*</a>',
    r'<a href="mailto:info@indigobooks.com?subject=Book%20Inquiry" class="v2-drawer-wa-btn" style="background: #0F172A;">\\n        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg>\\n        <span>Reach Us: info@indigobooks.com</span>\\n      </a>',
    bhg,
    flags=re.DOTALL
)

with open("build_html_generator.py", "w", encoding="utf-8") as f:
    f.write(bhg)
print("build_html_generator.py updated successfully.")

# 3. Update store_scripts.py
with open("store_scripts.py", "r", encoding="utf-8") as f:
    sc = f.read()

sc = sc.replace('window.open("https://wa.me/918933063306?text=" + encodeURIComponent(msg), \'_blank\');', 'window.location.href = "mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry&body=" + encodeURIComponent(msg);')
sc = sc.replace('waBtn.href = "https://wa.me/918933063306?text=" + encodeURIComponent(lines.join("\\\\n"));', 'waBtn.href = "mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry&body=" + encodeURIComponent(lines.join("\\\\n"));')
sc = sc.replace('window.open("https://wa.me/918933063306?text=" + encodeURIComponent(text), \'_blank\');', 'window.location.href = "mailto:info@indigobooks.com?subject=Reading%20Cart%20Inquiry&body=" + encodeURIComponent(text);')
sc = sc.replace("window.open('https://wa.me/918933063306?text=' + msg, '_blank');", "window.location.href = 'mailto:info@indigobooks.com?subject=Indigo%20Books%20Inquiry&body=' + msg;")
sc = sc.replace('8933063306@paytm', 'indigobooks@paytm')
sc = sc.replace("waLink.href = 'https://wa.me/918933063306?text=' + waMsg;", "waLink.href = 'mailto:info@indigobooks.com?subject=Order%20Inquiry&body=' + waMsg;")
sc = sc.replace("Send UPI Confirmation on WhatsApp (+91 8933063306)", "Send UPI Confirmation to info@indigobooks.com")
sc = sc.replace("Track Order via WhatsApp (+91 8933063306)", "Track Order via info@indigobooks.com")
sc = sc.replace('<a href="https://wa.me/918933063306?text=Hello%20Indigo%20Books!%20I%20am%20looking%20for%20a%20book:%20${encodeURIComponent(activeSearchQuery)}" target="_blank" style="display: inline-flex; align-items: center; gap: 6px; background: #25D366; color: #FFFFFF; border: none; border-radius: 8px; padding: 10px 18px; font-size: 13.5px; font-weight: 700; text-decoration: none;">', '<a href="mailto:info@indigobooks.com?subject=Book%20Request&body=Hello%20Indigo%20Books!%20I%20am%20looking%20for%20a%20book:%20${encodeURIComponent(activeSearchQuery)}" style="display: inline-flex; align-items: center; gap: 6px; background: #0F172A; color: #FFFFFF; border: none; border-radius: 8px; padding: 10px 18px; font-size: 13.5px; font-weight: 700; text-decoration: none;">')

with open("store_scripts.py", "w", encoding="utf-8") as f:
    f.write(sc)
print("store_scripts.py updated successfully.")

# 4. Update sync_preview_to_shopify.py extractor for floating button
with open("sync_preview_to_shopify.py", "r", encoding="utf-8") as f:
    sps = f.read()

sps = sps.replace('"telephone": "+918933063306",', '"email": "info@indigobooks.com",')
sps = sps.replace("Direct Desk: +91 8933063306<br>", "Headquarters: Prayagraj, Uttar Pradesh, India<br>")
sps = sps.replace('wa_start = html.find(\'<a href="https://wa.me/918933063306\', footer_end)', """wa_start = html.find('class="floating-store-location-btn"', footer_end)
    if wa_start == -1:
        wa_start = html.find('class="floating-wa-btn', footer_end)
    if wa_start != -1:
        wa_start = html.rfind('<a', 0, wa_start)""")

with open("sync_preview_to_shopify.py", "w", encoding="utf-8") as f:
    f.write(sps)
print("sync_preview_to_shopify.py updated successfully.")

# 5. Update sections/*.liquid
section_files = [
    "sections/header-announcements.liquid",
    "sections/header.liquid",
    "sections/main-404.liquid",
    "sections/main-cart.liquid",
    "sections/main-collection.liquid",
    "sections/main-product.liquid",
    "sections/main-search.liquid",
    "sections/media-with-content.liquid"
]

for sf in section_files:
    if os.path.exists(sf):
        with open(sf, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Replace occurrences of 8933063306
        content = content.replace("WhatsApp Order: +91 8933063306", "Reach Us: info@indigobooks.com")
        content = content.replace("+91 8933063306", "info@indigobooks.com")
        content = content.replace("918933063306", "info@indigobooks.com")
        content = re.sub(r'https://wa\.me/[^\s"\']+', 'mailto:info@indigobooks.com', content)
        content = content.replace("Order on WhatsApp COD", "Reach Us: info@indigobooks.com")
        content = content.replace("Ask Book Concierge on WhatsApp", "Reach Us: info@indigobooks.com")
        content = content.replace("Ask on WhatsApp", "Reach Us: info@indigobooks.com")
        content = content.replace("Order via WhatsApp", "Reach Us: info@indigobooks.com")
        content = content.replace("Order Cart via WhatsApp COD", "Reach Us: info@indigobooks.com")
        
        with open(sf, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"{sf} updated.")

print("All replacements executed cleanly.")
