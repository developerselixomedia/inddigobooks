with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('id="editorial-scatter-hero"')
print(text[pos-40:pos+200])
