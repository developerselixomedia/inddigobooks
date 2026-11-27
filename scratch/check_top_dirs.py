import zipfile

with zipfile.ZipFile('indigo-books-shopify-theme.zip', 'r') as z:
    for name in z.namelist():
        # Check files that are not in standard shopify theme directories:
        # assets, config, layout, locales, sections, snippets, templates
        parts = name.split('/')
        top = parts[0]
        if top not in ['assets', 'config', 'layout', 'locales', 'sections', 'snippets', 'templates']:
            print(f"Non-standard top-level folder: {top} ({name})")
