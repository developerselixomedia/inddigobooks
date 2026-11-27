with open('sync_preview_to_shopify.py', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Update arcname in zip writing
old_zip = 'arcname = os.path.relpath(file_path, ".")'
new_zip = 'arcname = os.path.relpath(file_path, ".").replace("\\\\", "/")'
if old_zip in c:
    c = c.replace(old_zip, new_zip)
    print('Updated arcname replace in zip')

# 2. Add #v2MobileDrawer styles to critical_styles
old_defensive = """      #overviewModalOverlay,
      #loginModalOverlay,
      #cartDrawerOverlay,
      #v2MobileDrawerBackdrop {
        display: none !important;
      }"""

new_defensive = """      #overviewModalOverlay,
      #loginModalOverlay,
      #cartDrawerOverlay,
      #v2MobileDrawerBackdrop {
        display: none !important;
      }
      #v2MobileDrawer {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        width: min(85vw, 340px) !important;
        height: 100vh !important;
        background: #FAF8F5 !important;
        z-index: 2147483646 !important;
        transform: translateX(-105%) !important;
        display: flex !important;
        flex-direction: column !important;
        overflow-y: auto !important;
        pointer-events: none !important;
        box-shadow: 8px 0 32px rgba(0, 0, 0, 0.25) !important;
      }
      #v2MobileDrawer.is-open {
        transform: translateX(0) !important;
        pointer-events: auto !important;
      }
      #v2MobileDrawerBackdrop.is-open {
        display: block !important;
        opacity: 1 !important;
        pointer-events: auto !important;
      }
      .v2-drawer-logo-img {
        height: 30px !important;
        max-width: 130px !important;
        width: auto !important;
        object-fit: contain !important;
      }
      .v2-mobile-deck-card img {
        width: 105px !important;
        height: 156px !important;
        max-width: 100% !important;
        object-fit: cover !important;
        border-radius: 4px !important;
      }
      .floating-store-location-btn, .store-location-float-btn {
        position: fixed !important;
        bottom: 24px !important;
        right: 24px !important;
        z-index: 9999 !important;
        display: flex !important;
        align-items: center !important;
        gap: 10px !important;
        background: #0F172A !important;
        color: #FFFFFF !important;
        text-decoration: none !important;
        padding: 12px 18px !important;
        border-radius: 999px !important;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.25) !important;
        font-size: 13.5px !important;
        font-weight: 600 !important;
      }"""

if old_defensive in c:
    c = c.replace(old_defensive, new_defensive)
    print('Updated defensive CSS in sync_preview_to_shopify.py')
else:
    print('Warning: old_defensive not found')

with open('sync_preview_to_shopify.py', 'w', encoding='utf-8') as f:
    f.write(c)

print('sync_preview_to_shopify.py patched successfully.')
