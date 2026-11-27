# -*- coding: utf-8 -*-
import zipfile

with zipfile.ZipFile('indigo-books-shopify-theme.zip', 'r') as zf:
    for info in zf.infolist():
        if 'theme.liquid' in info.filename:
            print(info.filename, "file size:", info.file_size, "compress size:", info.compress_size)
