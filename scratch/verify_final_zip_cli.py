import subprocess, json

res = subprocess.run(['npx', '@shopify/cli', 'theme', 'check', '--output=json'], cwd=r'scratch/final_zip_test', capture_output=True, text=True, shell=True)
idx = res.stdout.find('{')
if idx != -1:
    data = json.loads(res.stdout[idx:])
    errors = [i for i in data['issues'] if i['severity'] == 'error']
    warnings = [i for i in data['issues'] if i['severity'] == 'warning']
    print(f'Theme Check Errors: {len(errors)}')
    for e in errors:
        print(' ', e['check'], e['filePath'], e['message'])
    print(f'Theme Check Warnings: {len(warnings)}')
else:
    print('Raw stdout:', res.stdout[:300])
    print('Raw stderr:', res.stderr[:300])
