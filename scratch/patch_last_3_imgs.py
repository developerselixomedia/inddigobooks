# 1. In product-information.liquid:
with open('sections/product-information.liquid', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace(
    'src="{{ media | image_url: width: 200 }}"\n                    alt="{{ media.alt | default: product.title | escape }}"\n                    class="product-thumb"',
    'src="{{ media | image_url: width: 200 }}"\n                    alt="{{ media.alt | default: product.title | escape }}"\n                    class="product-thumb"\n                    width="80"\n                    height="120"'
)

with open('sections/product-information.liquid', 'w', encoding='utf-8') as f:
    f.write(c)

# 2. In main-search.liquid:
with open('sections/main-search.liquid', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace(
    'src="{{ item.featured_image | image_url: width: 600 }}"\n                          alt="{{ item.featured_image.alt | default: item.title | escape }}"\n                          class="search-card__image"\n                          loading="lazy"',
    'src="{{ item.featured_image | image_url: width: 600 }}"\n                          alt="{{ item.featured_image.alt | default: item.title | escape }}"\n                          class="search-card__image"\n                          loading="lazy"\n                          width="400"\n                          height="600"'
)
c = c.replace(
    'src="{{ item.image | image_url: width: 600 }}"\n                          alt="{{ item.image.alt | default: item.title | escape }}"\n                          class="search-card__image search-card__image--article"\n                          loading="lazy"',
    'src="{{ item.image | image_url: width: 600 }}"\n                          alt="{{ item.image.alt | default: item.title | escape }}"\n                          class="search-card__image search-card__image--article"\n                          loading="lazy"\n                          width="400"\n                          height="225"'
)

with open('sections/main-search.liquid', 'w', encoding='utf-8') as f:
    f.write(c)

print("Final 3 images patched.")
