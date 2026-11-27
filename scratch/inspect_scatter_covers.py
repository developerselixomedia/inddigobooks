with open('editorial_video_theme.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('<div class="scatter-book-cover"')
print("First scatter book cover:")
print(text[pos:pos+300])
