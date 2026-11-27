# -*- coding: utf-8 -*-
import zipfile

for zname in ['indigo-books-shopify-theme.zip', 'indigo-books-theme.zip']:
    with zipfile.ZipFile(zname, 'r') as zf:
        nl = zf.namelist()
        print(f"=== {zname} ===")
        print(f"Total entries: {len(nl)}")
        print("First 5 entries:")
        for e in nl[:5]:
            print("  ", e)
        print("Root level items:")
        roots = set(e.split('/')[0] for e in nl)
        print("  ", roots)
