import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace any occurrence of the aword_fix (ignoring whitespaces)
# Because it was appended before `</style>`, let's find that pattern.

pattern = re.compile(r'\s*@media\(max-width:\s*680px\)\s*\{\s*\.hero-h1\s*\.aword::after\s*\{\s*bottom:\s*0;\s*height:\s*3px;\s*\}\s*\.hero-h1\s*\.aword\s*\{\s*text-shadow:\s*0\s*0\s*15px\s*rgba\(255,\s*214,\s*10,\s*\.2\);\s*\}\s*\}\s*</style>', re.IGNORECASE)

html = pattern.sub('\n  </style>', html)

# Wait, the very last </style> shouldn't have been replaced if I meant to inject it ONCE.
# Actually, I should just remove ALL of them, then properly add it ONCE at the end of the <style> block that contains the other media queries.

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("done")
