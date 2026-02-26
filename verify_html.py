# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'd:\Sendai\japan_trip_presentation.html', encoding='utf-8') as f:
    content = f.read()

checks = [
    ('Liza World', 'Liza World'),
    ('Luca World', 'Luca World (should be 0)'),
    ('Hirata Bokujo Tonkatsu', 'Hirata Bokujo card'),
    ('Misoji by Yoroniku', 'Misoji card'),
    ('Yoroniku', 'Yoroniku brand'),
    ('3/1-3/4', 'Hotel arrangement'),
    ('OMO3 Tokyo Akasaka by Hoshino Resorts', 'OMO3 hotel'),
    ('BR117', 'Return flight'),
    ('Liza World slider', 'Snow slope correct term'),
]

print('=== Final Verification ===')
for keyword, desc in checks:
    count = content.count(keyword)
    if keyword == 'Luca World':
        status = 'OK: none' if count == 0 else f'FAIL: {count} found'
    else:
        status = f'OK: {count}x' if count > 0 else 'FAIL: not found'
    print(f'{status:15} | {desc}')

# Also check for remaining garbled text
garbled_patterns = ['庤道', '坡上滑雪場', '寒知識', '燒燒肉', '尔沁', '胆清澔']
print('\n=== Garbled text check ===')
for pat in garbled_patterns:
    count = content.count(pat)
    if count > 0:
        print(f'FOUND: {pat} ({count}x)')
    else:
        print(f'clean: {pat}')
