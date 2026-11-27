with open('sections/main-store.liquid', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("--- main-store.liquid line 44 ---")
print(lines[43])

print("\n--- main-store.liquid lines 160-175 ---")
for i in range(159, 175):
    print(f"Line {i+1}: {lines[i].strip()}")

print("\n--- main-store.liquid lines 185-195 ---")
for i in range(184, 195):
    print(f"Line {i+1}: {lines[i].strip()}")

with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    t_lines = f.readlines()

print("\n--- theme.liquid line 341 ---")
print(t_lines[340])
