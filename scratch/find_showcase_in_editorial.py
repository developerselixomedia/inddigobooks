with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('v2-mobile-hero-showcase')
while pos != -1:
    print(f"Match at {pos}:")
    print(text[max(0, pos-40):pos+300])
    print("-" * 50)
    pos = text.find('v2-mobile-hero-showcase', pos + 1)
