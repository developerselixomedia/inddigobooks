import os, json

locales_dir = "locales"
files = [f for f in os.listdir(locales_dir) if f.endswith('.json')]
print(f"Total locales files: {len(files)}")

err_count = 0
for f in files:
    p = os.path.join(locales_dir, f)
    try:
        with open(p, 'r', encoding='utf-8') as fl:
            json.load(fl)
    except Exception as e:
        print(f"Error in {f}: {e}")
        err_count += 1

print(f"Total locales errors: {err_count}")
