import os, re

root_dir = r'd:\Games\indigo books'
subdirs = ['sections', 'snippets', 'layout', 'templates']

valid_tags = {
    'if', 'elsif', 'else', 'endif',
    'unless', 'endunless',
    'case', 'when', 'endcase',
    'for', 'break', 'continue', 'endfor',
    'tablerow', 'endtablerow',
    'cycle',
    'assign',
    'capture', 'endcapture',
    'increment', 'decrement',
    'echo',
    'render', 'include',
    'section', 'sections',
    'form', 'endform',
    'paginate', 'endpaginate',
    'schema', 'endschema',
    'javascript', 'endjavascript',
    'style', 'endstyle',
    'stylesheet', 'endstylesheet',
    'layout',
    'raw', 'endraw',
    'comment', 'endcomment',
    'liquid',
    'content_for'
}

unknown_tags = {}

for sd in subdirs:
    p = os.path.join(root_dir, sd)
    for root, dirs, files in os.walk(p):
        for f in files:
            if not f.endswith('.liquid'):
                continue
            fpath = os.path.join(root, f)
            with open(fpath, 'r', encoding='utf-8') as fp:
                c = fp.read()
            # strip comments and raw
            c_clean = re.sub(r'\{%\s*comment\s*%\}.*?\{%\s*endcomment\s*%\}', '', c, flags=re.DOTALL)
            c_clean = re.sub(r'\{%\s*raw\s*%\}.*?\{%\s*endraw\s*%\}', '', c_clean, flags=re.DOTALL)
            # Find all tag names
            matches = re.findall(r'\{%-?\s*([a-zA-Z_0-9]+)', c_clean)
            for m in matches:
                if m not in valid_tags:
                    if m not in unknown_tags:
                        unknown_tags[m] = []
                    unknown_tags[m].append(f)

print('Unknown tags found:')
for ut, flist in unknown_tags.items():
    print(f'  Tag "{ut}" in: {flist[:5]} (total {len(flist)})')
