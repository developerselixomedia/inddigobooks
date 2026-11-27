import re

test_html = '<img src="assets/indigo-books-logo.png" onerror="this.src=\'assets/logo.png\'" />'
print("Input:", test_html)

def replace_onerror(m):
    fname = m.group(1)
    return f"this.src='{{{{ '{fname}' | asset_url }}}}'"

c = re.sub(r"this\.src=['\"]assets/([^'\"]+)['\"]", replace_onerror, test_html)
print("Output:", c)
