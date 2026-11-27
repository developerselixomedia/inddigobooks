import zipfile
from find_liquid_errors import validate_liquid

with zipfile.ZipFile('indigo-books-theme.zip', 'r') as z:
    liquid_files = [n for n in z.namelist() if n.endswith('.liquid')]
    print(f"Total liquid files in indigo-books-theme.zip: {len(liquid_files)}")
    err_count = 0
    for name in liquid_files:
        with z.open(name) as f:
            code = f.read().decode('utf-8', errors='ignore')
            errs = validate_liquid(code, name)
            if errs:
                err_count += 1
                print(f"Error in {name}: {errs}")
    print(f"Total errors in indigo-books-theme.zip: {err_count}")
