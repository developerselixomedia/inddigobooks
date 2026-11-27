import sys, os

# 1. Update store_modals_and_search.py to include the floating store location button
with open('store_modals_and_search.py', 'r', encoding='utf-8') as f:
    modals = f.read()

floating_btn = '''
  <!-- =========================================================================
       12. FLOATING STORE LOCATION BUTTON (PRAYAGRAJ, UP, INDIA)
       ========================================================================= -->
  <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="floating-store-location-btn store-location-float-btn" aria-label="Visit Indigo Books Store in Prayagraj, Uttar Pradesh" title="Visit Indigo Books Store in Prayagraj, Uttar Pradesh">
    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>
    <span class="store-location-tooltip">Visit Store: Prayagraj, UP</span>
  </a>
'''

if 'floating-store-location-btn' not in modals:
    # Insert right after </footer>
    pos_footer = modals.find('</footer>') + len('</footer>')
    modals = modals[:pos_footer] + "\n\n" + floating_btn + modals[pos_footer:]
    with open('store_modals_and_search.py', 'w', encoding='utf-8') as f:
        f.write(modals)
    print("Added floating-store-location-btn to store_modals_and_search.py")
else:
    print("floating-store-location-btn already in store_modals_and_search.py")

# 2. Update editorial_video_theme.py
with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    editorial = f.read()

# Replace <section id="editorial-scatter-hero">
old_sec = '<section id="editorial-scatter-hero">'
new_sec = '<section id="editorial-scatter-hero" style="position: relative !important; min-height: 800px !important; height: 92vh !important; width: 100% !important; background: #FAF8F5 !important; overflow: hidden !important; display: flex !important; align-items: center !important; justify-content: center !important;">'
if old_sec in editorial:
    editorial = editorial.replace(old_sec, new_sec)
    print("Updated editorial-scatter-hero section tag with inline layout styles")

# Replace <div class="v2-mobile-hero-showcase">
old_showcase = '<div class="v2-mobile-hero-showcase">'
new_showcase = '<div class="v2-mobile-hero-showcase" style="display: none;">'
if old_showcase in editorial:
    editorial = editorial.replace(old_showcase, new_showcase)
    print("Updated v2-mobile-hero-showcase with style='display: none;'")

# Make sure all .scatter-book-cover have position: absolute !important;
editorial = editorial.replace('class="scatter-book-cover" style="', 'class="scatter-book-cover" style="position: absolute !important; ')

with open('editorial_video_theme.py', 'w', encoding='utf-8') as f:
    f.write(editorial)
print("editorial_video_theme.py updated!")
