# -*- coding: utf-8 -*-
with open('build_html_generator.py', 'r', encoding='utf-8') as f:
    text = f.read()

old_drawer = """  <!-- Slide-out Mobile Navigation Drawer & Backdrop (Directly on Body for 100% Isolation & Clean Layering) -->
  <div id="v2MobileDrawerBackdrop" class="v2-mobile-drawer-backdrop" onclick="window.toggleMobileDrawer ? window.toggleMobileDrawer(false) : null;"></div>
  <aside id="v2MobileDrawer" class="v2-mobile-drawer" aria-label="Mobile Navigation Drawer">
    <!-- Drawer Top Bar -->
    <div class="v2-drawer-top-bar">
      <div class="v2-drawer-brand">
        <img src="assets/indigo-books-logo.png" alt="Indigo Books" class="v2-drawer-logo-img" onerror="this.src='assets/logo.png'" />
        <div class="v2-drawer-brand-text">
          <span class="v2-drawer-brand-name">INDIGO BOOKS</span>
          <span class="v2-drawer-brand-sub">PRAYAGRAJ &bull; INDIA</span>
        </div>
      </div>
      <button type="button" class="v2-drawer-close-btn" onclick="window.toggleMobileDrawer ? window.toggleMobileDrawer(false) : null;" aria-label="Close Menu">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>"""

new_drawer = """  <!-- Slide-out Mobile Navigation Drawer & Backdrop (Directly on Body for 100% Isolation & Clean Layering) -->
  <div id="v2MobileDrawerBackdrop" class="v2-mobile-drawer-backdrop" style="position: fixed; inset: 0; background: rgba(18, 18, 18, 0.6); z-index: 2147483645; display: none; opacity: 0; pointer-events: none;" onclick="window.toggleMobileDrawer ? window.toggleMobileDrawer(false) : null;"></div>
  <aside id="v2MobileDrawer" class="v2-mobile-drawer" style="position: fixed; top: 0; left: 0; width: min(85vw, 340px); height: 100vh; height: 100dvh; background: #FAF8F5; z-index: 2147483646; transform: translateX(-105%); display: flex; flex-direction: column; overflow-y: auto; pointer-events: none;" aria-label="Mobile Navigation Drawer">
    <!-- Drawer Top Bar -->
    <div class="v2-drawer-top-bar" style="display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-bottom: 1px solid #E2E8F0;">
      <div class="v2-drawer-brand" style="display: flex; align-items: center; gap: 10px;">
        <img src="assets/indigo-books-logo.png" alt="Indigo Books" class="v2-drawer-logo-img" style="height: 30px !important; max-width: 130px !important; width: auto !important; object-fit: contain !important;" width="130" height="30" onerror="this.src='assets/logo.png'" />
        <div class="v2-drawer-brand-text">
          <span class="v2-drawer-brand-name" style="font-family: var(--font-serif); font-size: 14px; font-weight: 800; color: #0F172A; letter-spacing: 0.04em;">INDIGO BOOKS</span>
          <span class="v2-drawer-brand-sub" style="font-size: 9.5px; font-weight: 700; color: #64748B; letter-spacing: 0.08em;">PRAYAGRAJ &bull; INDIA</span>
        </div>
      </div>
      <button type="button" class="v2-drawer-close-btn" onclick="window.toggleMobileDrawer ? window.toggleMobileDrawer(false) : null;" aria-label="Close Menu">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>"""

assert old_drawer in text, "old_drawer not found in build_html_generator.py"
text = text.replace(old_drawer, new_drawer)
with open('build_html_generator.py', 'w', encoding='utf-8') as f:
    f.write(text)
print("Updated build_html_generator.py with defensive inline styles!")
