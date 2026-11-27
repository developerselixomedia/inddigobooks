import re

# 1. sections/header-announcements.liquid
with open('sections/header-announcements.liquid', 'r', encoding='utf-8') as f:
    c1 = f.read()

# Replace broken mailto
c1_fixed = re.sub(
    r'<a href="mailto:info@indigobooks\.com settings\.whatsapp_number[^"]*"',
    '<a href="mailto:info@indigobooks.com?subject=Book%20Inquiry"',
    c1
)
with open('sections/header-announcements.liquid', 'w', encoding='utf-8') as f:
    f.write(c1_fixed)
print("1. Fixed header-announcements.liquid")

# 2. sections/header.liquid
with open('sections/header.liquid', 'r', encoding='utf-8') as f:
    c2 = f.read()

c2_fixed = re.sub(
    r'<a href="mailto:info@indigobooks\.com settings\.whatsapp_number[^"]*"',
    '<a href="mailto:info@indigobooks.com?subject=Bookstore%20Inquiry"',
    c2
)
with open('sections/header.liquid', 'w', encoding='utf-8') as f:
    f.write(c2_fixed)
print("2. Fixed header.liquid")

# 3. sections/main-cart.liquid
with open('sections/main-cart.liquid', 'r', encoding='utf-8') as f:
    c3 = f.read()

c3_fixed = re.sub(
    r'<a href="mailto:info@indigobooks\.com wa_items[^"]*"',
    '<a href="mailto:info@indigobooks.com?subject=Cart%20Order%20Inquiry"',
    c3
)
with open('sections/main-cart.liquid', 'w', encoding='utf-8') as f:
    f.write(c3_fixed)
print("3. Fixed main-cart.liquid")

# 4. sections/main-collection.liquid
with open('sections/main-collection.liquid', 'r', encoding='utf-8') as f:
    c4 = f.read()

c4_fixed = re.sub(
    r'href="mailto:info@indigobooks\.com settings\.whatsapp_number[^"]*"',
    'href="mailto:info@indigobooks.com?subject=Collection%20Inquiry"',
    c4
)
with open('sections/main-collection.liquid', 'w', encoding='utf-8') as f:
    f.write(c4_fixed)
print("4. Fixed main-collection.liquid")

# 5. sections/main-product.liquid
with open('sections/main-product.liquid', 'r', encoding='utf-8') as f:
    c5 = f.read()

c5_fixed = re.sub(
    r"onclick=\"window\.open\('mailto:info@indigobooks\.com product\.title[^']*'\)",
    "onclick=\"window.open('mailto:info@indigobooks.com?subject=Book%20Order%20Inquiry')\"",
    c5
)
with open('sections/main-product.liquid', 'w', encoding='utf-8') as f:
    f.write(c5_fixed)
print("5. Fixed main-product.liquid")

# 6. sections/main-search.liquid
with open('sections/main-search.liquid', 'r', encoding='utf-8') as f:
    c6 = f.read()

c6_fixed = re.sub(
    r'<a href="mailto:info@indigobooks\.com search\.terms[^"]*"',
    '<a href="mailto:info@indigobooks.com?subject=Search%20Inquiry"',
    c6
)
with open('sections/main-search.liquid', 'w', encoding='utf-8') as f:
    f.write(c6_fixed)
print("6. Fixed main-search.liquid")
