# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'd:\Sendai\japan_trip_presentation.html', encoding='utf-8') as f:
    content = f.read()

# Known typo patterns to scan
typos = [
    ('燒燒肉', '燒肉'),
    ('寒知識', '冷知識'),
    ('瞑鳳殿', '瑠鳳殿'),
    ('巴罩', '巡禮'),
    ('墒上', '坡上'),
    ('庤道', '滑道'),
    ('燒燒', '燒'),
    ('槓', '桿'),
    ('尔沁', '汁'),
    ('胆清澔', ''),
    ('肉質細若', '肉質細嫩'),
    ('遊覽260座', '遊覽260座'),
    ('牆蠣', '牡蠣'),
    ('海嘣', '海嘯'),
    ('防波堵', '防波堤'),
    ('新平線', '新幹線'),
    ('振武吮線', '仙山線'),
]

print('=== Typo Scan ===')
for old, new in typos:
    count = content.count(old)
    if count > 0:
        print(f'FOUND [{count}x]: "{old}" -> should be "{new}"')

# Also check accommodation sections
print('\n=== Accommodation sections ===')
lines = content.split('\n')
for i, line in enumerate(lines):
    if '住宿' in line and ('飯店' in line or '酒店' in line or 'Hotel' in line or 'Resorts' in line):
        print(f'L{i+1}: {line.strip()}')

# Check Day 2 accommodation
print('\n=== Day 2 section (around line 585-600) ===')
for i, line in enumerate(lines[580:600], start=581):
    if line.strip():
        print(f'L{i}: {line.strip()}')
