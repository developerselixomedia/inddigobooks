# Fix product-information.liquid line 50
with open('sections/product-information.liquid', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace(
    '<img src="{{ media | image_url: width: 140 }}" alt="{{ media.alt | default: product.title | escape }}" loading="lazy">',
    '<img src="{{ media | image_url: width: 140 }}" alt="{{ media.alt | default: product.title | escape }}" loading="lazy" width="70" height="105">'
)

with open('sections/product-information.liquid', 'w', encoding='utf-8') as f:
    f.write(c)

# Fix main-search.liquid lines 68-81
with open('sections/main-search.liquid', 'r', encoding='utf-8') as f:
    c = f.read()

old_block = """                      {%- if product.featured_image -%}
                        <img
                          src="{{ product.featured_image | image_url: width: 600 }}"
                          alt="{{ product.title | escape }}"
                          loading="lazy"
                          style="width: 100%; height: 100%; object-fit: cover; display: block;"
                        >
                      {%- else -%}
                        <img
                          src="{{ 'hero-godan.jpg' | asset_url }}"
                          alt="{{ product.title | escape }}"
                          loading="lazy"
                          style="width: 100%; height: 100%; object-fit: cover; display: block;"
                        >
                      {%- endif -%}"""

new_block = """                      {%- if product.featured_image -%}
                        <img
                          src="{{ product.featured_image | image_url: width: 600 }}"
                          alt="{{ product.title | escape }}"
                          loading="lazy"
                          width="400"
                          height="600"
                          style="width: 100%; height: 100%; object-fit: cover; display: block;"
                        >
                      {%- else -%}
                        <img
                          src="{{ 'hero-godan.jpg' | asset_url }}"
                          alt="{{ product.title | escape }}"
                          loading="lazy"
                          width="400"
                          height="600"
                          style="width: 100%; height: 100%; object-fit: cover; display: block;"
                        >
                      {%- endif -%}"""

c = c.replace(old_block, new_block)
with open('sections/main-search.liquid', 'w', encoding='utf-8') as f:
    f.write(c)

print("Both files patched successfully.")
