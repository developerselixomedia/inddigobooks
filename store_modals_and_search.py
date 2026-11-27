# -*- coding: utf-8 -*-
SEARCH_AND_MODALS_HTML = '''<!-- =========================================================================
       DEDICATED SEARCH RESULTS PAGE VIEW (#indigo-search-results-view)
       ========================================================================= -->
  <div id="indigo-search-results-view" class="store-view-section" style="display: none; background: #F4F1EA; min-height: 90vh; padding: 48px 0 80px;">
    <div class="site-container" style="max-width: 1320px; margin: 0 auto; padding: 0 24px; box-sizing: border-box;">
      
      <!-- Top Breadcrumb Bar -->
      <div style="display: flex; align-items: center; justify-content: space-between; padding: 8px 0 20px; border-bottom: 1px solid #E2E8F0; margin-bottom: 28px; font-size: 13px; color: #64748B; flex-wrap: wrap; gap: 12px;">
        <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
          <a href="#top" onclick="window.closeSearchResultsView(); return false;" style="color: #E04F33; text-decoration: none; font-weight: 600;">Home</a>
          <span style="color: #94A3B8; font-size: 12px;">&rsaquo;</span>
          <span style="color: #0F172A; font-weight: 600;">Search Results</span>
        </div>
        <button type="button" class="btn-back-to-store" onclick="window.closeSearchResultsView()" style="display: inline-flex; align-items: center; gap: 6px; background: #FFFFFF; color: #0F172A; border: 1px solid #CBD5E1; padding: 6px 14px; border-radius: 6px; font-size: 13px; font-weight: 600; cursor: pointer;">
          <i data-lucide="arrow-left" style="width: 15px; height: 15px;"></i> Back to Bookstore
        </button>
      </div>

      <!-- Search Header & Active Search Form -->
      <div style="text-align: center; max-width: 720px; margin: 0 auto 32px;">
        <div style="font-size: 11px; font-weight: 800; color: #B45309; text-transform: uppercase; letter-spacing: 0.14em; margin-bottom: 6px;">
          PAN-INDIA ARCHIVE SEARCH
        </div>
        <h1 style="font-family: 'Merriweather', Georgia, serif; font-size: 32px; font-weight: 700; color: #0F172A; margin: 0 0 8px;">
          Search Results for "<span id="search-query-display"></span>"
        </h1>
        <p style="font-size: 14px; color: #64748B; margin: 0 0 20px;">
          (Found <strong id="search-result-count" style="color: #0F172A;">0</strong> books)
        </p>

        <!-- Search Input with Auto-Suggestions -->
        <form onsubmit="window.submitSearch(event, 'results-search-input'); return false;" class="search-input-wrap" style="position: relative; display: flex; align-items: center; background: #FFFFFF; border: 1px solid #CBD5E1; border-radius: 10px; padding: 6px 8px 6px 16px; box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06); gap: 10px;">
          <i data-lucide="search" style="width: 18px; height: 18px; color: #94A3B8; flex-shrink: 0;"></i>
          <input
            type="text"
            id="results-search-input"
            placeholder="Search title, author, ISBN..."
            oninput="handleSearchInput(this.value, 'results')"
            style="flex: 1; border: none; outline: none; font-size: 14px; color: #0F172A; background: transparent; padding: 8px 0;"
            autocomplete="off"
          />
          <button type="submit" style="background: #121212; color: #FFFFFF; border: none; border-radius: 8px; padding: 10px 20px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: inline-flex; align-items: center; gap: 6px;">
            Search
          </button>
          <div id="results-search-suggestions" class="search-suggestions-dropdown" style="display: none;"></div>
        </form>
      </div>

      <!-- Filter & Sort Toolbar -->
      <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 16px; margin-bottom: 28px; padding: 12px 16px; background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 10px;">
        <!-- Category Filter Pills -->
        <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;" id="searchResultsCategoryPills">
          <button type="button" class="cat-pill active-pill" onclick="filterSearchResults('all', this)" style="padding: 6px 14px; font-size: 12px;">All Matches</button>
          <button type="button" class="cat-pill" onclick="filterSearchResults('shayari', this)" style="padding: 6px 14px; font-size: 12px;">Shayari &amp; Poetry</button>
          <button type="button" class="cat-pill" onclick="filterSearchResults('novel', this)" style="padding: 6px 14px; font-size: 12px;">Novels &amp; Fiction</button>
          <button type="button" class="cat-pill" onclick="filterSearchResults('classics', this)" style="padding: 6px 14px; font-size: 12px;">Hindi Classics &amp; Sahitya</button>
          <button type="button" class="cat-pill" onclick="filterSearchResults('drama', this)" style="padding: 6px 14px; font-size: 12px;">Plays &amp; Drama</button>
          <button type="button" class="cat-pill" onclick="filterSearchResults('history', this)" style="padding: 6px 14px; font-size: 12px;">History &amp; Biography</button>
          <button type="button" class="cat-pill" onclick="filterSearchResults('law', this)" style="padding: 6px 14px; font-size: 12px;">Law &amp; Academic</button>
          <button type="button" class="cat-pill" onclick="filterSearchResults('bestseller', this)" style="padding: 6px 14px; font-size: 12px;">Top Bestsellers</button>
        </div>

        <!-- Sort Dropdown -->
        <div style="display: flex; align-items: center; gap: 8px;">
          <label for="searchResultsSort" style="font-size: 12.5px; font-weight: 600; color: #64748B;">Sort by:</label>
          <select id="searchResultsSort" onchange="sortSearchResults(this.value)" style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 6px 12px; font-size: 12.5px; font-weight: 600; color: #0F172A; background: #FFFFFF; outline: none; cursor: pointer;">
            <option value="featured">Featured Relevance</option>
            <option value="price-asc">Price: Low to High</option>
            <option value="price-desc">Price: High to Low</option>
            <option value="title-asc">Title: A-Z</option>
          </select>
        </div>
      </div>

      <!-- 4-Column Responsive Results Grid -->
      <div id="search-results-grid" class="catalog-cards-grid" style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px;">
        <!-- Rendered dynamically by window.openSearchResultsPage -->
      </div>

    </div>
  </div><!-- /#indigo-search-results-view -->

  <footer class="site-footer">
    <div class="site-container">
      
      <div class="footer-grid">
        
        <!-- Brand Summary -->
        <div>
          <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 16px;">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 354 352" width="40" height="40" class="indigo-emblem-svg shrink-0" style="width: 40px !important; height: 40px !important; max-width: 40px !important; max-height: 40px !important; min-width: 40px !important; min-height: 40px !important; display: inline-block !important; vertical-align: middle !important; flex-shrink: 0 !important; object-fit: contain !important;" fill="#0066B3" fill-rule="evenodd" aria-hidden="true"><path d="M 207 206 L 207 308 L 211 312 L 296 313 L 296 351 L 352 350 L 351 295 L 313 294 L 313 210 L 309 206 Z M 314 312 L 335 313 L 334 334 L 313 333 Z M 224 223 L 296 224 L 295 295 L 223 294 Z M 44 206 L 42 207 L 41 208 L 40 210 L 39 295 L 1 295 L 1 351 L 57 350 L 58 312 L 141 312 L 143 311 L 146 308 L 146 206 Z M 19 312 L 40 313 L 39 334 L 18 333 Z M 58 223 L 129 224 L 128 295 L 57 294 Z M 296 1 L 295 39 L 212 39 L 210 40 L 207 43 L 207 145 L 309 145 L 313 141 L 314 56 L 352 55 L 351 0 Z M 224 56 L 296 57 L 295 128 L 223 127 Z M 314 17 L 335 18 L 334 39 L 313 38 Z M 75 0 L 75 17 L 144 17 L 147 18 L 150 19 L 152 20 L 154 21 L 158 24 L 162 28 L 164 31 L 167 37 L 168 41 L 167 167 L 42 167 L 38 166 L 32 163 L 28 160 L 24 156 L 22 153 L 19 147 L 18 143 L 18 74 L 1 74 L 1 143 L 2 149 L 3 152 L 4 155 L 8 163 L 10 166 L 19 176 L 10 185 L 8 188 L 6 192 L 3 198 L 2 202 L 1 208 L 1 277 L 18 277 L 18 208 L 19 204 L 23 196 L 29 190 L 32 188 L 38 185 L 42 184 L 168 185 L 168 310 L 167 314 L 164 320 L 154 330 L 152 331 L 150 332 L 147 333 L 144 334 L 75 334 L 75 351 L 144 351 L 149 350 L 153 349 L 156 348 L 162 345 L 165 343 L 169 340 L 176 332 L 185 341 L 188 343 L 191 345 L 197 348 L 200 349 L 203 350 L 209 351 L 278 351 L 278 334 L 209 334 L 205 333 L 199 330 L 195 327 L 191 323 L 189 320 L 186 314 L 185 311 L 186 184 L 311 184 L 315 185 L 321 188 L 324 190 L 329 195 L 331 198 L 332 200 L 333 202 L 334 205 L 335 209 L 335 277 L 352 276 L 352 209 L 351 203 L 350 199 L 349 196 L 345 188 L 342 184 L 333 175 L 342 167 L 345 163 L 349 155 L 350 152 L 351 148 L 352 142 L 352 74 L 335 74 L 335 142 L 334 146 L 333 149 L 332 151 L 331 153 L 328 156 L 328 157 L 326 159 L 321 163 L 315 166 L 311 167 L 185 166 L 185 40 L 186 37 L 187 34 L 188 32 L 191 28 L 196 23 L 199 21 L 205 18 L 209 17 L 278 17 L 278 0 L 209 0 L 203 1 L 200 2 L 197 3 L 189 7 L 186 9 L 176 19 L 168 10 L 165 8 L 162 6 L 156 3 L 153 2 L 149 1 L 144 0 Z M 1 0 L 2 56 L 40 57 L 40 141 L 44 145 L 146 145 L 146 43 L 143 40 L 141 39 L 57 38 L 56 0 Z M 58 56 L 129 57 L 128 128 L 57 127 Z M 19 17 L 40 18 L 39 39 L 18 38 Z" /></svg>
            <span style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 18px; font-weight: 800; color: #FFFFFF; letter-spacing: 0.06em;">INDIGO BOOKS</span>
          </div>
          <p style="font-size: 13px; color: #94A3B8; line-height: 1.6; margin-bottom: 18px;">
            India's premier cultural bookstore rooted in Prayagraj. Over 5,500+ curated publisher editions covering Hindi fiction, Rekhta poetry, competitive law, and global literary masterpieces.
          </p>
          <div style="font-size: 12.5px; color: #94A3B8; line-height: 1.6;">
            Headquarters: Prayagraj, Uttar Pradesh, India<br>
            Email: <a href="mailto:info@indigobooks.com" style="color: #E05A47; text-decoration: none; font-weight: 600;">info@indigobooks.com</a>
          </div>
        </div>

        <!-- Curated Collections -->
        <div>
          <h4 class="footer-col-title">Literary Curations</h4>
          <ul class="footer-links-list">
            <li><a href="#bestsellers-podium" onclick="closeDedicatedProductPage()">Trending Top 5 Bestsellers</a></li>
            <li><a href="#mehfil-rekhta" onclick="closeDedicatedProductPage()">Mehfil-e-Rekhta Urdu Poetry</a></li>
            <li><a href="#contemporary-fiction" onclick="closeDedicatedProductPage()">Contemporary Hindi Classics</a></li>
            <li><a href="#law-academic-vault" onclick="closeDedicatedProductPage()">High Court &amp; Judiciary Treatises</a></li>
            <li><a href="#shop-all-catalog" onclick="closeDedicatedProductPage(); filterCatalog('all')">Pan-India 5,500+ Book Catalog</a></li>
          </ul>
        </div>

        <!-- Reader Support & Policies -->
        <div>
          <h4 class="footer-col-title">Customer Care</h4>
          <ul class="footer-links-list">
            <li><a href="mailto:info@indigobooks.com?subject=Track%20Order">Track Your Order</a></li>
            <li><a href="mailto:info@indigobooks.com?subject=Shipping%20Policy%20Inquiry">Shipping &amp; Delivery Policy</a></li>
            <li><a href="mailto:info@indigobooks.com?subject=Return%20or%20Replacement%20Inquiry">Easy Returns &amp; Replacements</a></li>
            <li><a href="mailto:info@indigobooks.com?subject=Bulk%20Order%20Inquiry">Bulk / Library / School Orders</a></li>
            <li><a href="mailto:info@indigobooks.com?subject=COD%20FAQ%20Inquiry">Cash on Delivery (COD) FAQ</a></li>
            <li><a href="mailto:info@indigobooks.com" style="color: #E05A47; font-weight: 700;">Reach Us: info@indigobooks.com</a></li>
          </ul>
        </div>

        <!-- Store Location & Visitor Desk -->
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
        </div>

      </div>

      <div class="footer-bottom-row">
        <div>
          &copy; 2026 Indigo Books India (Prayagraj). All Rights Reserved. 100% Genuine Publisher Editions.
        </div>
        <div style="display: flex; gap: 16px;">
          <span>Privacy Policy</span>
          <span>Terms of Service</span>
          <span>COD Policy</span>
        </div>
      </div>

    </div>
  </footer>


  <!-- =========================================================================
       12. FLOATING STORE LOCATION BUTTON (PRAYAGRAJ, UP, INDIA)
       ========================================================================= -->
  <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="floating-store-location-btn store-location-float-btn" aria-label="Visit Indigo Books Store in Prayagraj, Uttar Pradesh" title="Visit Indigo Books Store in Prayagraj, Uttar Pradesh">
    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>
    <span class="store-location-tooltip">Visit Store: Prayagraj, UP</span>
  </a>


  <a href="https://maps.google.com/?q=Indigo+Books+Prayagraj+Uttar+Pradesh+India" target="_blank" rel="noopener noreferrer" class="nav-location-btn" style="width: 100%; justify-content: center; padding: 12px 18px; display: inline-flex; align-items: center; gap: 8px; background: #E05A47; color: #FFFFFF; font-weight: 700; font-size: 13px; border-radius: 8px; text-decoration: none; transition: background 0.2s;">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #ffffff;"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle></svg>
            <span>Get Directions on Google Maps</span>
          </a>

  <div id="cartDrawerOverlay" class="cart-overlay" onclick="toggleCartDrawer(false)"></div>
  <aside id="cartDrawer" class="cart-drawer" style="background: #FFFFFF; box-shadow: -10px 0 40px rgba(0,0,0,0.18);">
    <!-- Warm Editorial Cart Header -->
    <div class="cart-drawer-header" style="background: #FAF7F0; padding: 20px 24px; border-bottom: 1px solid #EAE5DC; display: flex; align-items: center; justify-content: space-between;">
      <div style="display: flex; align-items: center; gap: 10px;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#121212" stroke-width="2.2"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"></path><line x1="3" y1="6" x2="21" y2="6"></line></svg>
        <h3 style="font-family: 'Cormorant Garamond', Georgia, serif; font-size: 22px; font-weight: 600; color: #121212; margin: 0;">Reading Bag (<span id="cartItemCount">0</span>)</h3>
      </div>
      <button type="button" class="drawer-close-btn" onclick="toggleCartDrawer(false)" aria-label="Close Bag" style="background: none; border: none; cursor: pointer; color: #121212; padding: 4px; display: flex; align-items: center; justify-content: center;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>

    <!-- Free Express Dispatch Progress Bar (Terracotta Accent) -->
    <div style="background: #F4F1EA; padding: 12px 24px; border-bottom: 1px solid #EAE5DC;">
      <div style="display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #555555; margin-bottom: 6px;">
        <span id="freeShippingText">Add ₹999 for Free Express Dispatch</span>
        <span id="freeShippingPercent" style="color: #E04F33; font-weight: 800;">0%</span>
      </div>
      <div style="width: 100%; height: 5px; background: #EAE5DC; border-radius: 999px; overflow: hidden;">
        <div id="freeShippingBar" style="width: 0%; height: 100%; background: #E04F33; transition: width 0.3s ease;"></div>
      </div>
    </div>

    <div class="cart-drawer-body" id="cartItemsContainer" style="background: #FAF8F5; flex: 1; overflow-y: auto; padding: 18px 24px;">
      <!-- Empty Bag Placeholder -->
      <div style="text-align: center; padding: 60px 20px; color: #888888;">
        <svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#D5CFC4" stroke-width="1.6" style="margin: 0 auto 14px; display: block;"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"></path><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"></path></svg>
        <h4 style="font-family: 'Cormorant Garamond', Georgia, serif; font-size: 20px; font-weight: 600; color: #121212; margin: 0 0 6px;">Your Reading Bag is Empty</h4>
        <p style="font-size: 13px; color: #666666; margin: 0 0 18px; line-height: 1.5;">Explore our 5,559-book archive from Prayagraj and add your next read.</p>
        <button type="button" class="hero-shop-btn" style="margin: 0 auto; display: inline-flex; align-items: center; justify-content: center; background: #121212; color: #FFFFFF; border-radius: 8px; padding: 10px 20px; font-size: 13px; font-weight: 700;" onclick="toggleCartDrawer(false); scrollToCatalog('all');">
          <span>Browse Archive &rarr;</span>
        </button>
      </div>
    </div>

    <!-- Cart Drawer Footer -->
    <div class="cart-drawer-footer" style="display: none; background: #FAF7F0; padding: 20px 24px; border-top: 1px solid #EAE5DC;">
      <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 14px;">
        <span style="font-size: 13px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; color: #666666;">Subtotal:</span>
        <span id="cartDrawerSubtotal" style="font-family: 'Cormorant Garamond', Georgia, serif; font-size: 26px; font-weight: 700; color: #121212; font-variant-numeric: lining-nums tabular-nums !important;">₹0.00</span>
      </div>

      <div style="display: flex; flex-direction: column; gap: 10px;">
        <button type="button" class="btn-checkout" id="CartDrawerCheckoutBtn" onclick="proceedToCheckout(); return false;" style="width: 100%; background: #121212; color: #FFFFFF; border: none; border-radius: 10px; padding: 14px; font-size: 14px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 14px rgba(18,18,18,0.2);">
          <span>Proceed to Checkout &rarr;</span>
        </button>
        <a href="mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry" class="btn-drawer-email" style="width: 100%; box-sizing: border-box; background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-radius: 10px; padding: 12px; font-size: 13.5px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; text-decoration: none; margin-top: 8px;">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #E05A47;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg>
          <span>Email Order Inquiry (info@indigobooks.com)</span>
        </a>
      </div>

      <div style="text-align: center; font-size: 11px; color: #777777; margin-top: 12px;">
        100% Genuine Publisher Editions &bull; Same-Day Prayagraj Hub Dispatch
      </div>
    </div>
  </aside>

  <div id="overviewModalOverlay" class="indigo-modal-overlay modal-overlay" onclick="if(event.target === this) window.closeAllIndigoModals()">
    <div class="overview-card-box" onclick="event.stopPropagation()">
      <button type="button" class="modal-close-btn" onclick="window.closeAllIndigoModals()" aria-label="Close Overview" style="position: absolute; top: 18px; right: 18px; background: #F1F5F9; border: none; border-radius: 50%; width: 34px; height: 34px; display: flex; align-items: center; justify-content: center; cursor: pointer; color: #475569; z-index: 10;">
        <i data-lucide="x" style="width: 18px; height: 18px;"></i>
      </button>

      <!-- Left Column: High-Res Book Cover -->
      <div class="overview-cover-col" style="width: 100%;">
        <img id="modalCover" src="" alt="Book Cover" style="width: 100%; border-radius: 8px; box-shadow: 0 12px 28px rgba(0,0,0,0.18); object-fit: cover; aspect-ratio: 2/3; display: block;" referrerpolicy="no-referrer" onerror="this.onerror=null; this.src=getFallbackCover(this.alt);"/>
      </div>

      <!-- Right Column: Solid White Content Pane -->
      <div class="overview-content-col" style="display: flex; flex-direction: column; height: 100%; box-sizing: border-box;">
        <div>
          <span id="modalBadge" style="display: inline-block; font-size: 11px; font-weight: 700; color: #B45309; background: #FEF3C7; padding: 4px 10px; border-radius: 6px; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 8px;">
            HARDCOVER &bull; FICTION : NOVEL
          </span>
          <h3 id="modalTitle" style="font-family: 'Merriweather', Georgia, serif; font-size: 24px; font-weight: 700; color: #09132C; line-height: 1.3; margin: 0 0 6px;">
            Book Title
          </h3>
          <div id="modalAuthor" onclick="openAuthorBooksPage(this.textContent)" style="font-size: 14.5px; font-weight: 600; color: #B45309; cursor: pointer; margin-bottom: 14px;">
            Author Name
          </div>

          <div style="display: flex; align-items: baseline; gap: 10px; margin-bottom: 14px;">
            <span id="modalPrice" style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 24px; font-weight: 800; color: #09132C; font-variant-numeric: lining-nums tabular-nums !important;">₹695.00</span>
            
          </div>

          <!-- 2x2 Metadata Box -->
          <div class="overview-meta-box" style="background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 14px; display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 14px 0;">
            <div>
              <strong style="color: #64748B; font-size: 11.5px; display: block; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 2px;">ISBN-13</strong>
              <span id="modalIsbn" style="font-size: 13px; font-weight: 600; color: #0F172A;">9789389742688</span>
            </div>
            <div>
              <strong style="color: #64748B; font-size: 11.5px; display: block; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 2px;">Publisher</strong>
              <span id="modalPub" style="font-size: 13px; font-weight: 600; color: #0F172A;">Lokbharti Prakashan</span>
            </div>
            <div>
              <strong style="color: #64748B; font-size: 11.5px; display: block; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 2px;">Length / Pages</strong>
              <span id="modalPages" style="font-size: 13px; font-weight: 600; color: #0F172A;">223p &bull; 300 g</span>
            </div>
            <div>
              <strong style="color: #64748B; font-size: 11.5px; display: block; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 2px;">Language &amp; Edition</strong>
              <span id="modalLang" style="font-size: 13px; font-weight: 600; color: #0F172A;">Hindi &bull; 2nd (1931)</span>
            </div>
          </div>

          <!-- Literary Synopsis -->
          <p id="modalOverview" style="font-size: 13px; color: #334155; line-height: 1.6; margin: 12px 0 20px; max-height: 140px; overflow-y: auto;">
            Overview synopsis of the selected literary edition.
          </p>
        </div>

        <!-- 2 Action Buttons -->
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: auto;">
          <button type="button" id="modalFullPageBtn" class="btn-overview" style="background: #121212; color: #FFFFFF; justify-content: center; padding: 12px 18px; font-size: 13.5px; font-weight: 700; border-radius: 8px;" onclick="window.closeAllIndigoModals(); window.openSoloBookPage(currentModalBookId)">
            <span>Open Full Book Page &rarr;</span>
          </button>
          <button type="button" id="modalAddToCartBtn" class="btn-add-cart" style="justify-content: center; padding: 12px 18px; font-size: 13.5px; font-weight: 700; border-radius: 8px;" onclick="window.addToCart(window.currentModalBook || window.currentModalBookId); window.closeAllIndigoModals();">
            <i data-lucide="shopping-bag" style="width: 16px; height: 16px;"></i>
            <span>Add to Cart</span>
          </button>
        </div>
      </div>
    </div>
  </div>

  <div id="loginModalOverlay" class="modal-overlay indigo-modal-overlay" onclick="if(event.target === this) toggleLoginModal()">
    <div class="modal-card" style="background: #FFFFFF !important; color: #0F172A !important; border-radius: 16px !important; box-shadow: 0 24px 64px rgba(0, 0, 0, 0.45) !important; max-width: 440px !important; width: 100% !important; padding: 32px 28px !important; box-sizing: border-box !important; position: relative !important;" onclick="event.stopPropagation()">
      <button type="button" class="modal-close-btn" onclick="toggleLoginModal()" aria-label="Close" style="position: absolute; top: 16px; right: 16px; width: 32px; height: 32px; border-radius: 50%; background: #F1F5F9; border: 1px solid #CBD5E1; color: #475569; display: flex; align-items: center; justify-content: center; cursor: pointer; transition: all 0.2s;">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>

      <!-- Modal Header -->
      <div style="text-align: center; margin-bottom: 20px;">
        <div style="width: 52px; height: 52px; background: #EFF6FF; border: 1px solid #BFDBFE; border-radius: 50%; display: flex; align-items: center; justify-content: center; margin: 0 auto 12px; color: #E04F33;">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>
        </div>
        <h3 id="authModalTitle" style="font-family: 'Merriweather', serif; font-size: 20px; font-weight: 700; color: #0F172A; margin: 0 0 6px;">Sign in to Indigo Books</h3>
        <p id="authModalSubtitle" style="font-size: 13px; color: #64748B; margin: 0;">Access your reading orders, wishlist, and scholar benefits.</p>
      </div>

      <!-- Tab Switcher: Sign In vs Join Book Club (Sign Up) -->
      <div style="display: flex; background: #F1F5F9; border-radius: 8px; padding: 4px; margin-bottom: 20px; gap: 4px;">
        <button type="button" id="tabAuthSignIn" onclick="switchAuthMode('signin')" style="flex: 1; padding: 8px 12px; font-size: 13px; font-weight: 700; border: none; border-radius: 6px; background: #FFFFFF; color: #0F172A; cursor: pointer; box-shadow: 0 1px 3px rgba(0,0,0,0.1); transition: all 0.2s;">Sign In</button>
        <button type="button" id="tabAuthSignUp" onclick="switchAuthMode('signup')" style="flex: 1; padding: 8px 12px; font-size: 13px; font-weight: 600; border: none; border-radius: 6px; background: transparent; color: #64748B; cursor: pointer; transition: all 0.2s;">Join Book Club (Sign Up)</button>
      </div>

      <!-- Sign In Form -->
      <form id="authSignInForm" onsubmit="event.preventDefault(); alert('Welcome back to Indigo Books India! Your session is verified.'); toggleLoginModal();">
        <div style="margin-bottom: 14px;">
          <label style="display: block; font-size: 12px; font-weight: 700; color: #334155; margin-bottom: 4px;">Email or Mobile Number</label>
          <input type="text" placeholder="name@domain.com or 10-digit mobile" required style="width: 100%; padding: 11px 14px; font-size: 13.5px; border: 1.5px solid #CBD5E1; border-radius: 8px; outline: none; box-sizing: border-box; background: #FFFFFF; color: #0F172A;" />
        </div>
        <div style="margin-bottom: 18px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <label style="font-size: 12px; font-weight: 700; color: #334155;">Password</label>
            <a href="javascript:void(0)" onclick="alert('Password reset link has been dispatched to your registered email/phone.')" style="font-size: 11.5px; color: #E04F33; text-decoration: none; font-weight: 600;">Forgot?</a>
          </div>
          <input type="password" placeholder="Enter your password" required style="width: 100%; padding: 11px 14px; font-size: 13.5px; border: 1.5px solid #CBD5E1; border-radius: 8px; outline: none; box-sizing: border-box; background: #FFFFFF; color: #0F172A;" />
        </div>
        <button type="submit" style="width: 100%; justify-content: center; margin-bottom: 14px; background: #121212; color: #FFFFFF; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 14px; border: none; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(0, 102, 179, 0.25);">
          Sign In to Your Account
        </button>
      </form>

      <!-- Sign Up Form (Initially hidden) -->
      <form id="authSignUpForm" style="display: none;" onsubmit="event.preventDefault(); alert('Welcome to Indigo Books Club! Your account has been registered with 5% scholar welcome credit.'); toggleLoginModal();">
        <div style="margin-bottom: 12px;">
          <label style="display: block; font-size: 12px; font-weight: 700; color: #334155; margin-bottom: 4px;">Full Name</label>
          <input type="text" placeholder="e.g. Anand Kumar" required style="width: 100%; padding: 10px 14px; font-size: 13.5px; border: 1.5px solid #CBD5E1; border-radius: 8px; outline: none; box-sizing: border-box; background: #FFFFFF; color: #0F172A;" />
        </div>
        <div style="margin-bottom: 12px;">
          <label style="display: block; font-size: 12px; font-weight: 700; color: #334155; margin-bottom: 4px;">Mobile Number (for WhatsApp Updates)</label>
          <input type="tel" placeholder="10-digit mobile number" required style="width: 100%; padding: 10px 14px; font-size: 13.5px; border: 1.5px solid #CBD5E1; border-radius: 8px; outline: none; box-sizing: border-box; background: #FFFFFF; color: #0F172A;" />
        </div>
        <div style="margin-bottom: 12px;">
          <label style="display: block; font-size: 12px; font-weight: 700; color: #334155; margin-bottom: 4px;">Email Address</label>
          <input type="email" placeholder="name@domain.com" required style="width: 100%; padding: 10px 14px; font-size: 13.5px; border: 1.5px solid #CBD5E1; border-radius: 8px; outline: none; box-sizing: border-box; background: #FFFFFF; color: #0F172A;" />
        </div>
        <div style="margin-bottom: 16px;">
          <label style="display: block; font-size: 12px; font-weight: 700; color: #334155; margin-bottom: 4px;">Create Password</label>
          <input type="password" placeholder="At least 6 characters" required style="width: 100%; padding: 10px 14px; font-size: 13.5px; border: 1.5px solid #CBD5E1; border-radius: 8px; outline: none; box-sizing: border-box; background: #FFFFFF; color: #0F172A;" />
        </div>
        <button type="submit" style="width: 100%; justify-content: center; margin-bottom: 14px; background: #D99B26; color: #09132C; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 14px; border: none; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(217, 155, 38, 0.35);">
          Create Free Member Account &rarr;
        </button>
      </form>

      <div style="text-align: center; font-size: 12px; color: #64748B;">
        <span id="authSwitchPrompt">Don't have an account? <span onclick="switchAuthMode('signup')" style="color: #B45309; font-weight: 700; cursor: pointer; text-decoration: underline;">Join the Book Club</span></span>
      </div>
    </div>
  </div>

  <div id="expressPhoneCheckoutModal" class="indigo-modal-overlay express-checkout-modal-backdrop" onclick="if(event.target === this) closeExpressPhoneCheckout()" style="display: none;">
    <div class="express-checkout-card" onclick="event.stopPropagation()">
      <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 18px;">
        <div>
          <div style="font-size: 11px; font-weight: 700; color: #B45309; text-transform: uppercase; letter-spacing: 0.12em;">
            INSTANT DISPATCH &bull; NO SIGN-IN NEEDED
          </div>
          <h3 style="font-family: 'Merriweather', serif; font-size: 22px; font-weight: 700; color: #0F172A; margin: 4px 0 0;">
            1-Click Express Checkout
          </h3>
        </div>
        <button type="button" onclick="closeExpressPhoneCheckout()" style="background: none; border: none; font-size: 20px; color: #94A3B8; cursor: pointer; padding: 4px;">
          <i data-lucide="x" style="width: 20px; height: 20px;"></i>
        </button>
      </div>

      <form id="expressPhoneCheckoutForm" novalidate onsubmit="return submitExpressPhoneOrder(event)">
        <!-- Book Preview (when launched from solo PDP or specific book) -->
        <div id="checkoutBookPreview" style="display: none; align-items: center; gap: 12px; padding: 10px 12px; background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; margin-bottom: 14px;">
          <img id="checkoutBookThumb" src="" alt="Book Cover" style="width: 40px; height: 56px; object-fit: cover; border-radius: 4px; box-shadow: 0 1px 4px rgba(0,0,0,0.15);" />
          <div style="flex: 1; min-width: 0;">
            <div id="checkoutBookTitle" style="font-weight: 700; font-size: 13.5px; color: #0F172A; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;"></div>
            <div id="checkoutBookMeta" style="font-size: 12px; color: #64748B; margin-top: 2px;"></div>
          </div>
        </div>

        <!-- Phone Number -->
        <div style="margin-bottom: 14px;">
          <label style="display: block; font-size: 12.5px; font-weight: 700; color: #334155; margin-bottom: 6px;">
            Mobile Number (for Courier Tracking &amp; OTP-Free Confirmation)*
          </label>
          <div style="display: flex; gap: 8px;">
            <span style="display: flex; align-items: center; padding: 0 12px; background: #F1F5F9; border: 1px solid #CBD5E1; border-radius: 6px; font-size: 13px; font-weight: 600; color: #475569;">
              +91
            </span>
            <input type="tel" id="checkoutPhone" placeholder="Enter 10-digit mobile number" required maxlength="15" inputmode="numeric" style="flex: 1; padding: 10px 14px; border: 1px solid #CBD5E1; border-radius: 6px; font-size: 14px;" />
          </div>
        </div>

        <!-- Full Name -->
        <div style="margin-bottom: 14px;">
          <label style="display: block; font-size: 12.5px; font-weight: 700; color: #334155; margin-bottom: 6px;">
            Full Delivery Name*
          </label>
          <input type="text" id="checkoutName" placeholder="Recipient's Name" required style="width: 100%; box-sizing: border-box; padding: 10px 14px; border: 1px solid #CBD5E1; border-radius: 6px; font-size: 14px;" />
        </div>

        <!-- GPS Auto-fill Address Button -->
        <div style="margin-bottom: 14px;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
            <label style="font-size: 12.5px; font-weight: 700; color: #334155;">
              Delivery Address (House / Street / Area)*
            </label>
            <button type="button" onclick="useCheckoutGpsLocation()" style="background: none; border: none; color: #E04F33; font-size: 12px; font-weight: 700; cursor: pointer; display: flex; align-items: center; gap: 4px;">
              <i data-lucide="locate" style="width: 13px; height: 13px;"></i> Auto-detect with GPS
            </button>
          </div>
          <textarea id="checkoutAddress" rows="2" placeholder="House/Flat No., Building Name, Street, Landmark" required style="width: 100%; box-sizing: border-box; padding: 10px 14px; border: 1px solid #CBD5E1; border-radius: 6px; font-size: 13.5px; resize: vertical;"></textarea>
        </div>

        <!-- City & Pincode Grid -->
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 16px;">
          <div>
            <label style="display: block; font-size: 12px; font-weight: 700; color: #334155; margin-bottom: 4px;">City / District*</label>
            <input type="text" id="checkoutCity" placeholder="City" required style="width: 100%; box-sizing: border-box; padding: 8px 12px; border: 1px solid #CBD5E1; border-radius: 6px; font-size: 13px;" />
          </div>
          <div>
            <label style="display: block; font-size: 12px; font-weight: 700; color: #334155; margin-bottom: 4px;">PIN Code*</label>
            <input type="text" id="checkoutPincode" placeholder="6-digit PIN" maxlength="10" inputmode="numeric" required style="width: 100%; box-sizing: border-box; padding: 8px 12px; border: 1px solid #CBD5E1; border-radius: 6px; font-size: 13px;" />
          </div>
        </div>

        <!-- Payment Method Toggle -->
        <div style="margin-bottom: 20px; background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 14px;">
          <div style="font-size: 12px; font-weight: 700; color: #0F172A; margin-bottom: 8px; text-transform: uppercase;">
            Payment Method
          </div>
          <div style="display: flex; flex-direction: column; gap: 8px;">
            <label style="display: flex; align-items: center; gap: 10px; font-size: 13.5px; font-weight: 600; color: #0F172A; cursor: pointer;">
              <input type="radio" name="checkoutPayment" value="cod" checked style="accent-color: #E04F33;" />
              <span>Cash on Delivery (COD) &bull; <span style="color: #16A34A; font-weight: 700;">₹0 Extra Fee</span></span>
            </label>
            <label style="display: flex; align-items: center; gap: 10px; font-size: 13.5px; font-weight: 600; color: #0F172A; cursor: pointer;">
              <input type="radio" name="checkoutPayment" value="upi" style="accent-color: #E04F33;" />
              <span>Instant UPI / QR Code / Cards &bull; <span style="color: #64748B;">Secure Gateway</span></span>
            </label>
          </div>
        </div>

        <!-- Order Summary Strip -->
        <div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 0; border-top: 1px solid #E2E8F0; margin-bottom: 16px;">
          <span style="font-size: 14px; color: #64748B;">Order Payable Total:</span>
          <span id="checkoutOrderTotal" style="font-size: 20px; font-weight: 800; color: #0F172A;">₹299.00</span>
        </div>

        <button type="submit" style="width: 100%; background: #121212; color: #FFFFFF; border: none; border-radius: 8px; padding: 14px; font-size: 15px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 14px rgba(18,18,18,0.25);">
          <span>Confirm &amp; Place Order &rarr;</span>
        </button>
      </form>
    </div>
  </div>

  <div id="orderConfirmationModal" class="indigo-modal-overlay express-checkout-modal-backdrop" onclick="if(event.target === this) closeOrderConfirmationModal()" style="display: none;">
    <div class="express-checkout-card" style="text-align: center;" onclick="event.stopPropagation()">
      <div style="width: 54px; height: 54px; border-radius: 50%; background: #DCFCE7; color: #16A34A; display: flex; align-items: center; justify-content: center; margin: 0 auto 16px;">
        <i data-lucide="check" style="width: 32px; height: 32px;"></i>
      </div>
      <div id="orderConfirmBadge" style="font-size: 11px; font-weight: 700; color: #16A34A; text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 4px;">
        ORDER CONFIRMED &bull; DISPATCH QUEUED
      </div>
      <h3 id="orderConfirmHeading" style="font-family: 'Merriweather', serif; font-size: 22px; font-weight: 700; color: #0F172A; margin: 0 0 10px;">
        Thank You for Your Order!
      </h3>
      <p id="orderConfirmText" style="font-size: 14px; color: #475569; line-height: 1.6; margin: 0 0 20px;">
        Your books are being carefully packed with protective bookstore packaging at our Prayagraj Central Hub.
      </p>

      <!-- Instant UPI Payment Action (Appears when payment is UPI / Online) -->
      <div id="orderConfirmPayActionWrap" style="display: none; background: #F0FDF4; border: 1.5px solid #86EFAC; border-radius: 10px; padding: 16px; margin-bottom: 20px; text-align: center;">
        <div style="font-size: 12px; font-weight: 700; color: #166534; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 6px;">
          INSTANT UPI PAYMENT (GPay &bull; PhonePe &bull; Paytm &bull; BHIM)
        </div>
        <div style="font-size: 13.5px; color: #14532D; margin-bottom: 12px;">
          Tap the button below to pay directly in your UPI app, or scan the QR code:
        </div>
        <a id="orderConfirmUpiBtn" href="#" style="display: inline-flex; align-items: center; justify-content: center; gap: 8px; width: 100%; box-sizing: border-box; background: #16A34A; color: #FFFFFF; text-decoration: none; padding: 13px 16px; border-radius: 8px; font-weight: 700; font-size: 14px; margin-bottom: 12px; box-shadow: 0 3px 10px rgba(22,163,74,0.3);">
          ⚡ Pay via UPI App (GPay / PhonePe / Paytm)
        </a>
        <div style="display: flex; justify-content: center; margin: 10px 0;">
          <img id="orderConfirmUpiQr" src="" alt="UPI Payment QR" style="width: 150px; height: 150px; border-radius: 8px; border: 1px solid #CBD5E1; background: #FFF; padding: 6px;" />
        </div>
        <div style="font-size: 12px; color: #166534; margin-top: 6px;">
          UPI ID: <strong style="font-family: monospace; font-size: 13px;">indigobooks@paytm</strong>
        </div>
      </div>
      <div style="background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; padding: 14px; margin-bottom: 20px; text-align: left;">
        <div style="font-size: 12px; color: #64748B;">Order Reference:</div>
        <div id="orderConfirmId" style="font-family: monospace; font-size: 16px; font-weight: 700; color: #0F172A; margin-top: 2px;">#IND-720491</div>
        <div style="font-size: 12px; color: #64748B; margin-top: 8px;">Estimated Dispatch:</div>
        <div style="font-size: 13.5px; font-weight: 600; color: #16A34A;">Same-Day via Express Pan-India Courier</div>
      </div>
      <div style="display: flex; flex-direction: column; gap: 10px;">
        <a id="orderConfirmWaLink" href="mailto:info@indigobooks.com?subject=Track%20Order" target="_blank" style="background: #1E293B; color: #FFFFFF; text-decoration: none; padding: 12px; border-radius: 8px; font-weight: 700; font-size: 13.5px; display: flex; align-items: center; justify-content: center; gap: 8px; box-shadow: 0 4px 12px rgba(30, 41, 59, 0.3);">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="color: #F59E0B;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg> <span>Track Order via Email: info@indigobooks.com</span>
        </a>
        <button type="button" onclick="closeOrderConfirmationModal()" style="background: #F1F5F9; border: 1px solid #CBD5E1; color: #0F172A; padding: 10px; border-radius: 8px; font-weight: 600; font-size: 13px; cursor: pointer;">
          Continue Browsing Bookstore
        </button>
      </div>
    </div>
  </div>'''
