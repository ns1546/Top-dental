import glob

files = ['index.html', 'services.html', 'doctors.html', 'appointment.html']
lang_toggle_html = '\n        <div class="lang-toggle" onclick="toggleLanguage()">\n          <span class="lang-bn-btn">বাং</span> | <span class="lang-en-btn">EN</span>\n        </div>'

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Insert lang toggle if not present
    if 'lang-toggle' not in content:
        content = content.replace('>BM&DC Registered</span>', f'>BM&DC Registered</span>{lang_toggle_html}')
        
    # Insert lang.js script if not present
    if '<script src="lang.js"></script>' not in content:
        content = content.replace('</body>', '<script src="lang.js"></script>\n</body>')
        
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)

print('Updated all HTML files successfully!')
