import os, re

files_to_patch = [
    'sections/main-blog-post.liquid',
    'sections/main-blog.liquid',
    'sections/main-cart.liquid',
    'sections/main-collection-list.liquid',
    'sections/product-information.liquid',
    'sections/main-search.liquid'
]

for fp in files_to_patch:
    if not os.path.exists(fp):
        continue
    with open(fp, 'r', encoding='utf-8') as f:
        c = f.read()

    # In main-blog-post.liquid
    if 'main-blog-post.liquid' in fp:
        c = re.sub(r'(<img\s+src="[^"]+"\s+alt="[^"]*")', r'\1 width="1200" height="675"', c)

    # In main-blog.liquid
    if 'main-blog.liquid' in fp:
        c = re.sub(r'(<img\s+src="[^"]+"\s+alt="[^"]*"\s+loading="lazy")', r'\1 width="600" height="338"', c)

    # In main-cart.liquid
    if 'main-cart.liquid' in fp:
        c = re.sub(r'(<img\s+src="[^"]+"\s+alt="[^"]*"\s+class="indigo-cart-item-thumb")', r'\1 width="72" height="104"', c)

    # In main-collection-list.liquid
    if 'main-collection-list.liquid' in fp:
        c = re.sub(r'(<img\s+src="[^"]+"\s+alt="[^"]*")', r'\1 width="400" height="400"', c)

    # In product-information.liquid
    if 'product-information.liquid' in fp:
        c = c.replace(
            'id="ProductMainImage"\n              loading="eager"\n            >',
            'id="ProductMainImage"\n              loading="eager"\n              width="800"\n              height="1200"\n            >'
        )
        c = re.sub(r'(<img\s+src="[^"]+"\s+alt="[^"]*"\s+class="product-thumb")', r'\1 width="80" height="120"', c)

    # In main-search.liquid
    if 'main-search.liquid' in fp:
        c = c.replace(
            'class="search-card__image"\n                          loading="lazy"\n                        >',
            'class="search-card__image"\n                          loading="lazy"\n                          width="400"\n                          height="600"\n                        >'
        )
        c = c.replace(
            'class="search-card__image search-card__image--article"\n                          loading="lazy"\n                        >',
            'class="search-card__image search-card__image--article"\n                          loading="lazy"\n                          width="400"\n                          height="225"\n                        >'
        )

    with open(fp, 'w', encoding='utf-8') as f:
        f.write(c)
    print(f"Patched {fp}")

print("All image attributes patched.")
