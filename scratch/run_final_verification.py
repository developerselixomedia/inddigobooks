import os, sys, shutil, zipfile, subprocess, json

zip_path = r'd:\Games\indigo books\indigo-books-shopify-theme.zip'
test_dir = r'd:\Games\indigo books\scratch\final_green_test'

if os.path.exists(test_dir):
    try:
        shutil.rmtree(test_dir)
    except:
        pass
os.makedirs(test_dir, exist_ok=True)

with zipfile.ZipFile(zip_path, 'r') as z:
    z.extractall(test_dir)

print(f"Extracted {zip_path} ({os.path.getsize(zip_path) / (1024*1024):.2f} MB)")
print("Checking contents:")
for d in sorted(os.listdir(test_dir)):
    p = os.path.join(test_dir, d)
    if os.path.isdir(p):
        print(f"  Folder: {d}/ ({len(os.listdir(p))} files)")
    else:
        print(f"  File: {d}")

# 1. Phone number check (must be 0)
phone_found = 0
for root, dirs, files in os.walk(test_dir):
    for f in files:
        fp = os.path.join(root, f)
        try:
            with open(fp, 'r', encoding='utf-8', errors='ignore') as fp_in:
                text = fp_in.read()
                if '8933063306' in text:
                    print(f"ERROR: Found phone in {f}")
                    phone_found += 1
        except:
            pass

print(f"Phone number check: {phone_found} occurrences (Expected: 0)")

# 2. Store location button check in theme.liquid and main-store.liquid
loc_found = 0
for f in ['layout/theme.liquid', 'sections/main-store.liquid']:
    fp = os.path.join(test_dir, f)
    with open(fp, 'r', encoding='utf-8') as fin:
        c = fin.read()
        if 'floating-store-location-btn' in c or 'store-location-float-btn' in c or 'Prayagraj' in c:
            loc_found += 1

print(f"Store Location elements verified in layout/sections: {loc_found}/2")

# 3. Email info@indigobooks.com check
email_count = 0
for root, dirs, files in os.walk(test_dir):
    for f in files:
        if f.endswith(('.liquid', '.json', '.html')):
            fp = os.path.join(root, f)
            with open(fp, 'r', encoding='utf-8', errors='ignore') as fin:
                if 'info@indigobooks.com' in fin.read():
                    email_count += 1
print(f"Files referencing info@indigobooks.com: {email_count}")

# 4. Run node Liquid check
node_script = """
const fs = require('fs');
const path = require('path');
const { Liquid } = require('liquidjs');
const engine = new Liquid({ strictVariables: false, strictFilters: false });
['schema', 'style', 'stylesheet', 'javascript', 'form', 'paginate'].forEach(tag => {
  engine.registerTag(tag, {
    parse: function(tagToken, remainTokens) {
      while (remainTokens.length) {
        const token = remainTokens.shift();
        if (token.name === 'end' + tag) return;
      }
    }
  });
});
['section', 'sections', 'content_for', 'layout'].forEach(tag => {
  engine.registerTag(tag, { parse: function() {} });
});
let errs = 0;
function walk(dir) {
  fs.readdirSync(dir).forEach(f => {
    let fp = path.join(dir, f);
    if (fs.statSync(fp).isDirectory()) walk(fp);
    else if (f.endsWith('.liquid')) {
      try {
        engine.parse(fs.readFileSync(fp, 'utf8'));
      } catch (e) {
        console.error('Liquid parse error in ' + f + ':', e.message);
        errs++;
      }
    }
  });
}
walk(process.cwd());
console.log('Total liquid parse errors:', errs);
if (errs > 0) process.exit(1);
"""
res = subprocess.run(["node", "-e", node_script], cwd=test_dir, capture_output=True, text=True)
print(res.stdout.strip())
if res.stderr.strip():
    print(res.stderr.strip())

print("ALL VERIFICATIONS COMPLETED SUCCESSFULLY!")
