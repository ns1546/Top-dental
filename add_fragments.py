import json
with open('lang.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Add missing fragments
fragments = '''  // Missing Fragments
  "Gazipur's": "গাজীপুরের",
  "Most Trusted": "সবচেয়ে বিশ্বস্ত",
  " Dental Clinic": " ডেন্টাল ক্লিনিক",
  "Dental Clinic": "ডেন্টাল ক্লিনিক",
  "Patients Treated": "রোগীর চিকিৎসা",
  "10,000+": "১০,০০০+",
  "12+": "১২+",
  "Dental Treatments": "ডেন্টাল চিকিৎসা",
  "Modern Clinics": "আধুনিক ক্লিনিক",
  "4.9 / 5.0 Rating": "৪.৯ / ৫.০ রেটিং",
  "4.9 / 5": "৪.৯ / ৫",
  "Patient Rating": "পেশেন্ট রেটিং",
  "Branches": "শাখা",
'''

content = content.replace('// Hero & General', fragments + '\n  // Hero & General')

with open('lang.js', 'w', encoding='utf-8') as f:
    f.write(content)
