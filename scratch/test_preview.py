with open('preview.html', 'r', encoding='utf-8') as f:
    h = f.read()

print('preview.html length:', len(h))
print('Has navbar:', '<header class="site-navbar' in h)
print('Has scatter hero:', 'id="editorial-scatter-hero"' in h)
print('Has theme.css link:', 'theme.css' in h)
