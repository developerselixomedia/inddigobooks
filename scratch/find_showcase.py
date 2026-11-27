with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    code = f.read()

pos = code.find('v2-mobile-hero-showcase')
while pos != -1:
    print(f"Match at {pos}:")
    print(code[max(0, pos-40):pos+120])
    print("-" * 40)
    pos = code.find('v2-mobile-hero-showcase', pos + 1)
