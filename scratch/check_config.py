import json

for cf in ['config/settings_schema.json', 'config/settings_data.json']:
    try:
        with open(cf, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"{cf}: VALID JSON ({len(data)} items)")
    except Exception as e:
        print(f"ERROR in {cf}: {e}")
