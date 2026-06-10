import os
import re

files = ['index.html', 'appointment.html', 'doctors.html', 'services.html']

map_html = """
        <div style="margin-top: 24px; border-radius: 16px; overflow: hidden; border: 1px solid var(--border, #e2e8f0); box-shadow: var(--sh-sm, 0 4px 12px rgba(0,0,0,0.05));">
          <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3647.785311244465!2d90.4137254!3d24.0034293!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3755da909cbf2c8f%3A0xb35a0f8b88cb4310!2sTop%20Dental!5e0!3m2!1sen!2sbd!4v1716540321200!5m2!1sen!2sbd" width="100%" height="250" style="border:0; display: block;" allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
          <a href="https://maps.app.goo.gl/affHcr2Z6HupQkfi6" target="_blank" style="display: block; background: #f8fafc; text-align: center; padding: 12px; font-weight: 600; color: var(--navy, #0f172a); text-decoration: none; border-top: 1px solid var(--border, #e2e8f0); transition: background 0.2s;">
            <i class="fa-solid fa-map-location-dot" style="color: var(--blue, #2563eb); margin-right: 6px;"></i> Get Directions on Google Maps
          </a>
        </div>
"""

for f in files:
    if not os.path.exists(f): continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # 1. Update Facebook link
    content = re.sub(r'<a href="#"([^>]*)><i class="fa-brands fa-facebook-f"></i></a>', r'<a href="https://web.facebook.com/topdentalbd" target="_blank"\1><i class="fa-brands fa-facebook-f"></i></a>', content)
    
    # 2. Update Footer branding
    if 'EvoRise Solutions' not in content:
        content = re.sub(r'(© 2025 Top Dental Clinic, Gazipur.*?</p>)', r'\1\n    <p style="color: var(--mist); font-family: var(--font); font-size: 13.5px; margin-top: 8px;">Developed by <a href="https://web.facebook.com/EvoRiseSolutions" target="_blank" style="color: var(--blue, #2563eb); text-decoration: none; font-weight: 700;">EvoRise Solutions</a></p>', content, flags=re.DOTALL)

    # 3. Add Google Map
    if f == 'appointment.html' and 'Get Directions on Google Maps' not in content:
        content = content.replace('          <div class="info-row">\n            <i class="fa-solid fa-hourglass-half"></i>\n            <div><strong>Hours</strong><p>4:00 PM – 9:30 PM Daily</p></div>\n          </div>\n        </div>', '          <div class="info-row">\n            <i class="fa-solid fa-hourglass-half"></i>\n            <div><strong>Hours</strong><p>4:00 PM – 9:30 PM Daily</p></div>\n          </div>\n        </div>' + '\n' + map_html)

    if f == 'index.html' and 'Get Directions on Google Maps' not in content:
        content = content.replace('            <div class="footer-contact-row"><i class="fa-solid fa-location-dot"></i>\n              <div><strong>Clinic Location</strong>\n                <p>434, Habib Complex, Shimultali, Gazipur-1703</p>\n              </div>\n            </div>', '            <div class="footer-contact-row"><i class="fa-solid fa-location-dot"></i>\n              <div><strong>Clinic Location</strong>\n                <p>434, Habib Complex, Shimultali, Gazipur-1703</p>\n              </div>\n            </div>\n' + map_html)


    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
print('Done!')
