import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

blocks = re.findall(r'<style>.*?</style>', html, re.DOTALL)
if len(blocks) == 5:
    # Remove block 3 and block 4 entirely
    html = html.replace(blocks[3], '')
    html = html.replace(blocks[4], '')
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("Removed duplicate styles.")
else:
    print("Not 5 blocks.")
