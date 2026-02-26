# -*- coding: utf-8 -*-
# Comprehensive fix script to re-apply all changes from this session
import re

with open(r'd:\Sendai\japan_trip_presentation.html', encoding='utf-8') as f:
    content = f.read()

changes = []

def fix(old, new, label):
    global content
    if old in content:
        content = content.replace(old, new)
        changes.append(label)
    else:
        changes.append(f'MISS: {label}')

# ============================================================
# 1) Day 2 - Change from Liza World skiing to Zao Juhyo
# ============================================================
fix('Day 2 - Liza World', 'Day 2 - 蔵王樹冰 ⛄ Snow Monsters', 'Day2 title')
fix('3月1日 (日) • 仙台 → 山形 → 上山温泉 → Liza World',
    '3月1日 (日) • 仙台 → 山形 → 蔵王温泉 → 樹冰鑑賞', 'Day2 subtitle')

# Day2 timeline - replace full timeline block
old_day2_timeline = '''            <div class="timeline-item">
                <span class="timeline-time">07:35-08:42</span>
                <div class="timeline-icon">🚌</div>
                <div class="timeline-content">
                    <h3>巴士 → 上之山温泉大石田</h3>
                    <p>山形站搭乘巴士前往上山温泉/大石田方向</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">09:00-09:09</span>
                <div class="timeline-icon">⛷️</div>
                <div class="timeline-content">
                    <h3>接駁 Shuttle → Liza World</h3>
                    <p>搭乘免費接駁巴士前往 Liza World 滑雪場</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">9:15</span>
                <div class="timeline-icon">🎿</div>
                <div class="timeline-content">
                    <h3>預約時段 → 各項設施</h3>
                    <p>Liza World 包含各類體驗活動設施</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">10:00-10:30</span>
                <div class="timeline-icon">⛷️</div>
                <div class="timeline-content">
                    <h3>Liza World 入口換裝</h3>
                    <p>換好滑雪裝備，進入 Liza World 滑雪場！</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">10:30-12:30</span>
                <div class="timeline-icon">🏂</div>
                <div class="timeline-content">
                    <h3>Liza World 滑雪體驗</h3>
                    <p>盡情享受各種雪道！山形粉雪品質絕佳</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">12:30</span>
                <div class="timeline-icon">🍜</div>
                <div class="timeline-content">
                    <h3>Liza World 午餐 🥣</h3>
                    <p>12:40 雪場站路→午餐，雪場餐廳享用熱食</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">13:34-13:44</span>
                <div class="timeline-icon">🚄</div>
                <div class="timeline-content">
                    <h3>離開 Liza World → Hirata Bokujo</h3>
                    <p>離開滑雪場，前往平田牧場 Tonkatsu 餐廳</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">14:31-15:41</span>
                <div class="timeline-icon">🍖</div>
                <div class="timeline-content">
                    <h3>🍽️ Hirata Bokujo Tonkatsu Restaurant</h3>
                    <p>平田牧場頂級豬排定食，山形品牌豬！</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">15:01-15:56</span>
                <div class="timeline-icon">🚃</div>
                <div class="timeline-content">
                    <h3>山形駅 小旅行 / 返回仙台</h3>
                    <p>逛逛山形市區商店，再搭車返回仙台</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">15:25-16:40</span>
                <div class="timeline-icon">🚌</div>
                <div class="timeline-content">
                    <h3>山形駅 → 仙台</h3>
                    <p>搭巴士或火車返回仙台</p>
                </div>
            </div>'''

new_day2_timeline = '''            <div class="timeline-item">
                <span class="timeline-time">09:00-09:45</span>
                <div class="timeline-icon">🚌</div>
                <div class="timeline-content">
                    <h3>山形站 → 蔵王温泉站</h3>
                    <p>搭乘山形巴士或蔵王温泉直通巴士，約45分鐘</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">10:00-10:15</span>
                <div class="timeline-icon">🚡</div>
                <div class="timeline-content">
                    <h3>蔵王温泉站 → 樹冰高原站 (山麓線)</h3>
                    <p>蔵王纜車第一段，樹木逐漸被雪全包覆，形狀越來越像雪怪物🎉</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">10:15-10:30</span>
                <div class="timeline-icon">🚡</div>
                <div class="timeline-content">
                    <h3>樹冰高原站 → 地藏山頂站 (山頂線)</h3>
                    <p>第二段纜車，樹冰群落越來越壯觀，海拔約 1,661 公尺</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">10:30-12:30</span>
                <div class="timeline-icon">❄️</div>
                <div class="timeline-content">
                    <h3>⛄ 蔵王樹冰鑑賞！</h3>
                    <p>在山頂層層疊疊的雪怪物【Snow Monsters】，如外星球般超現實的奇幻景觀 ❤️</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">12:30-13:00</span>
                <div class="timeline-icon">🍜</div>
                <div class="timeline-content">
                    <h3>山頂小賣屋午餐</h3>
                    <p>蔵王名物「山菜蕎麥」超香！在地藏山頂享用熱呼呼的山菜蕎麥，冰天裡吹著冷風吃最給力 🍜❤️</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">13:00-13:30</span>
                <div class="timeline-icon">🚡</div>
                <div class="timeline-content">
                    <h3>下山 — 纜車返回山麓站</h3>
                    <p>纜車下山，返回蔵王温泉站</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">14:00-15:30</span>
                <div class="timeline-icon">🥩</div>
                <div class="timeline-content">
                    <h3>🍽️ Hirata Bokujo Tonkatsu Restaurant</h3>
                    <p>平田牧場頂級豚排定食，山形品牌豚三元豚！</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">15:30-17:00</span>
                <div class="timeline-icon">🚃</div>
                <div class="timeline-content">
                    <h3>山形駅 → 返回仙台</h3>
                    <p>攜帶滿滿印象返回仙台，Check in 東日本飯店</p>
                </div>
            </div>'''

fix(old_day2_timeline, new_day2_timeline, 'Day2 full timeline')

# ============================================================
# 2) Day 2 accommodation fix
# ============================================================
fix('住宿：仙台東大都會飯店 (Hotel Metropolitan Sendai)</span>\n    </section>\n\n    <!-- Slide 3',
    '住宿：東日本飯店 (Hotel East Nihon Sendai)</span>\n    </section>\n\n    <!-- Slide 3', 'Day2 hotel')

# ============================================================
# 3) Day 3 title fixes
# ============================================================
fix('Day 3 - 松島灣一日遊', 'Day 3 - 松島灣 + 仙台歷史巡禮', 'Day3 title')
fix('瞑鳳殿', '瑠鳳殿', 'Day3 Zuihoden fix')
fix('巴罩', '巡禮', 'Day3 junli fix')

# ============================================================
# 4) Day 6 - Add Karuizawa stop
# ============================================================
fix('Day 6 - 前進東京', 'Day 6 - 輕井澤逛街 + 前進東京', 'Day6 title')
fix('3月5日 (四) • 磐梯山 → 郡山 → 東京 OMO3',
    '3月5日 (四) • 磐梯山 → 郡山 → 輕井澤 → 東京 OMO3', 'Day6 subtitle')

old_day6_shinkansen = '''            <div class="timeline-item">
                <span class="timeline-time">12:06-13:24</span>
                <div class="timeline-icon">🚄</div>
                <div class="timeline-content">
                    <h3>新幹線：郡山 → 東京</h3>
                    <p>備案：12:30-13:48 新幹線</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">14:00</span>
                <div class="timeline-icon">🏨</div>
                <div class="timeline-content">
                    <h3>Check-in OMO3 Tokyo Akasaka</h3>
                    <p>OMO3 Tokyo Akasaka by Hoshino Resorts — 交通便利的都市飯店</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">15:00</span>
                <div class="timeline-icon">🗼</div>
                <div class="timeline-content">
                    <h3>東京鐵塔 &amp; 六本木散策</h3>
                    <p>經典地標登高望遠，六本木之丘、Midtown 商場探索</p>
                </div>
            </div>'''

new_day6_shinkansen = '''            <div class="timeline-item">
                <span class="timeline-time">12:30-13:23</span>
                <div class="timeline-icon">🚅</div>
                <div class="timeline-content">
                    <h3>新幹線：郡山 → 大宮</h3>
                    <p>搭乘輕井澤方向新幹線</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">13:29-14:15</span>
                <div class="timeline-icon">🚅</div>
                <div class="timeline-content">
                    <h3>新幹線：大宮 → 輕井澤</h3>
                    <p>備案 12:30-13:48 新幹線直達郡山→東京（不經輕井澤）</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">14:30-17:30</span>
                <div class="timeline-icon">🛒</div>
                <div class="timeline-content">
                    <h3>🛒 輕井澤逛街！</h3>
                    <p>Karuizawa Prince Shopping Plaza 購物廣場，日本一線品牌折扣大入手！</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">18:09-19:12</span>
                <div class="timeline-icon">🚅</div>
                <div class="timeline-content">
                    <h3>新幹線：輕井澤 → 東京車站</h3>
                    <p>滿載而歸，沿途欣賞秀麗山岳景色</p>
                </div>
            </div>
            <div class="timeline-item">
                <span class="timeline-time">19:30</span>
                <div class="timeline-icon">🏨</div>
                <div class="timeline-content">
                    <h3>Check-in OMO3 Tokyo Akasaka</h3>
                    <p>OMO3 Tokyo Akasaka by Hoshino Resorts — 交通便利的都市飯店</p>
                </div>
            </div>'''

fix(old_day6_shinkansen, new_day6_shinkansen, 'Day6 Karuizawa timeline')

# ============================================================
# 5) Day 8 - baseball opponent fix
# ============================================================
fix('台灣 vs 澳洲', '台灣 vs 日本', 'Day8 baseball')
fix('中華台北 vs 澳洲', '中華台北 vs 日本', 'Day8 baseball alt')

# ============================================================
# 6) Typo fixes
# ============================================================
fix('牆蠣', '牡蠣', '牡蠣 fix')
fix('海嘣', '海嘯', '海嘯 fix')
fix('防波堵', '防波堤', '防波堤 fix')
fix('新平線', '新幹線', '新幹線 fix')
fix('新干線', '新幹線', '新干線 fix')
fix('燒燒肉', '燒肉', '燒肉 fix')
fix('寒知識', '冷知識', '冷知識 fix')
fix('肉質細若', '肉質細嫩', '肉質 fix')

# ============================================================
# 7) Day 2 accommodation fix (for the section end)
# ============================================================
# Find Day2 section accommodation and fix
content = content.replace(
    'id="slide-2"', 'id="slide-2"')  # placeholder to confirm

# Fix the accommodation in slide-2
# The old content has Metropolitan for Day1 and we need East Nihon for Day2
# Day1 is slide-1, Day2 is slide-2
# Find slide-2 accommodation
slide2_start = content.find('id="slide-2"')
slide2_end = content.find('id="slide-3"')
slide2 = content[slide2_start:slide2_end]

if '仙台東大都會飯店 (Hotel Metropolitan Sendai)' in slide2:
    new_slide2 = slide2.replace(
        '仙台東大都會飯店 (Hotel Metropolitan Sendai)',
        '東日本飯店 (Hotel East Nihon Sendai)')
    content = content[:slide2_start] + new_slide2 + content[slide2_end:]
    changes.append('Day2 hotel in slide-2 fixed')

with open(r'd:\Sendai\japan_trip_presentation.html', 'w', encoding='utf-8') as f:
    f.write(content)

with open(r'd:\Sendai\fix_result.txt', 'w', encoding='utf-8') as f:
    for c in changes:
        f.write(c + '\n')
    f.write('\nDone!')
