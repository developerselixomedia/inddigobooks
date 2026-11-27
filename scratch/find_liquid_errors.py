import os, sys, re, zipfile

# Let's inspect all liquid files in the workspace and in the zip
with zipfile.ZipFile('indigo-books-shopify-theme.zip', 'r') as z:
    liquid_files = [n for n in z.namelist() if n.endswith('.liquid')]
    print(f"Total liquid files in zip: {len(liquid_files)}")

# Shopify uses Ruby Liquid parser. Common Liquid parser errors:
# 1. Unknown tag or malformed tag syntax {% ... %}
# 2. Unclosed {% if %}, {% unless %}, {% for %}, {% case %}, {% form %}, {% paginate %}, {% capture %}, {% comment %}, {% style %}, {% javascript %}
# 3. Unclosed quotes inside tags
# 4. Filter syntax error {{ foo | }} or unbalanced braces {{ or }}
# 5. Invalid characters in tag names

def validate_liquid(content, filename):
    errors = []
    
    # Check for unmatched {{ and }}
    # Remove {{ ... }}
    clean_prints = content
    # Find all occurrences of {{
    double_opens = [m.start() for m in re.finditer(r'\{\{', content)]
    double_closes = [m.start() for m in re.finditer(r'\}\}', content)]
    if len(double_opens) != len(double_closes):
        errors.append(f"Unmatched {{{{ count ({len(double_opens)}) vs }}}} count ({len(double_closes)})")
        
    tag_opens = [m.start() for m in re.finditer(r'\{%', content)]
    tag_closes = [m.start() for m in re.finditer(r'%\}', content)]
    if len(tag_opens) != len(tag_closes):
        errors.append(f"Unmatched {{% count ({len(tag_opens)}) vs %}} count ({len(tag_closes)})")

    # Check nesting of tags
    # Tags that need endtag:
    block_tags = {
        'if': 'endif',
        'unless': 'endunless',
        'for': 'endfor',
        'case': 'endcase',
        'form': 'endform',
        'paginate': 'endpaginate',
        'capture': 'endcapture',
        'comment': 'endcomment',
        'style': 'endstyle',
        'javascript': 'endjavascript',
        'schema': 'endschema'
    }
    
    closing_tags = {v: k for k, v in block_tags.items()}
    
    # Parse tags in order
    tags = re.findall(r'\{%-?\s*([a-zA-Z_0-9]+)\b([^%]*)-?%\}', content)
    stack = []
    for tag_name, rest in tags:
        if tag_name in block_tags:
            stack.append((tag_name, rest))
        elif tag_name in closing_tags:
            expected_open = closing_tags[tag_name]
            if not stack:
                errors.append(f"Unexpected closing tag {{% {tag_name} %}} with no open block")
            else:
                last_open, _ = stack.pop()
                if last_open != expected_open:
                    errors.append(f"Mismatched closing tag: expected end{last_open}, got {{% {tag_name} %}}")
                    
    for unclosed, _ in stack:
        errors.append(f"Unclosed tag: {{% {unclosed} %}}")
        
    # Check for schema tag validity (Shopify requires schema JSON to be valid JSON)
    schemas = re.findall(r'\{%-?\s*schema\s*-?%\}(.*?)\{%-?\s*endschema\s*-?%\}', content, re.DOTALL)
    for s in schemas:
        s_clean = s.strip()
        if s_clean:
            import json
            try:
                json.loads(s_clean)
            except Exception as e:
                errors.append(f"Invalid JSON in schema: {e}")

    return errors

# Check all files in zip
with zipfile.ZipFile('indigo-books-shopify-theme.zip', 'r') as z:
    for name in liquid_files:
        with z.open(name) as f:
            code = f.read().decode('utf-8', errors='ignore')
            errs = validate_liquid(code, name)
            if errs:
                print(f"\n--- ERRORS in {name} ---")
                for e in errs:
                    print("  ", e)
