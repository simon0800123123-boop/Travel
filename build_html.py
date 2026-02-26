# -*- coding: utf-8 -*-
# Rebuild japan_trip_presentation.html from scratch

css = '''
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: 'Noto Sans TC', 'Microsoft JhengHei', sans-serif; background: #1a1a2e; color: #fff; }
.presentation { width: 100vw; height: 100vh; overflow: hidden; position: relative; }
.slides { display: flex; transition: transform 0.6s cubic-bezier(0.77,0,0.175,1); height: 100%; }
.slide { min-width: 100vw; height: 100%; overflow-y: auto; padding: 30px; position: relative;
  background: linear-gradient(135deg, var(--bg-start), var(--bg-end)); }
.slide::before { content:''; position:absolute; inset:0; background:rgba(0,0,0,0.35); pointer-events:none; }
.slide > * { position: relative; z-index:1; }

/* Navigation */
.nav-btn { position:fixed; top:50%; transform:translateY(-50%); z-index:100;
  background:rgba(255,255,255,0.2); border:none; color:#fff; font-size:2rem;
  width:50px; height:50px; border-radius:50%; cursor:pointer; backdrop-filter:blur(10px);
  transition:all 0.3s; }
.nav-btn:hover { background:rgba(255,255,255,0.4); }
#prevBtn { left:15px; }
#nextBtn { right:15px; }
.slide-counter { position:fixed; bottom:20px; left:50%; transform:translateX(-50%);
  background:rgba(0,0,0,0.5); padding:8px 20px; border-radius:20px; font-size:0.9rem; }
.dot-nav { position:fixed; bottom:55px; left:50%; transform:translateX(-50%);
  display:flex; gap:8px; }
.dot { width:10px; height:10px; border-radius:50%; background:rgba(255,255,255,0.4);
  cursor:pointer; transition:all 0.3s; }
.dot.active { background:#fff; transform:scale(1.3); }

/* Day Header */
.day-header { display:flex; align-items:center; gap:20px; margin-bottom:25px;
  padding-bottom:20px; border-bottom:2px solid rgba(255,255,255,0.3); }
.day-number { background:rgba(255,255,255,0.2); border-radius:16px; padding:12px 20px;
  text-align:center; min-width:80px; backdrop-filter:blur(10px); }
.day-number .day { display:block; font-size:2.5rem; font-weight:900; line-height:1; }
.day-number .weekday { font-size:0.85rem; opacity:0.8; }
.day-title { font-size:1.8rem; font-weight:700; margin-bottom:5px; }
.day-subtitle { font-size:1rem; opacity:0.85; }

/* Timeline */
.timeline { display:flex; flex-direction:column; gap:12px; margin-bottom:20px; }
.timeline-item { display:flex; align-items:flex-start; gap:15px;
  background:rgba(255,255,255,0.1); border-radius:12px; padding:14px;
  backdrop-filter:blur(5px); transition:transform 0.2s; }
.timeline-item:hover { transform:translateX(5px); }
.timeline-time { min-width:110px; font-size:0.85rem; font-weight:600; opacity:0.9;
  padding-top:2px; }
.timeline-icon { font-size:1.4rem; min-width:35px; text-align:center; }
.timeline-content h3 { font-size:1rem; font-weight:700; margin-bottom:4px; }
.timeline-content p { font-size:0.88rem; opacity:0.85; line-height:1.5; }

/* Info Cards */
.info-cards { display:flex; gap:12px; flex-wrap:wrap; margin-bottom:15px; }
.info-card { background:rgba(255,255,255,0.15); border-radius:10px; padding:12px 16px;
  flex:1; min-width:150px; backdrop-filter:blur(5px); }
.info-card .label { font-size:0.8rem; opacity:0.8; margin-bottom:4px; }
.info-card .value { font-size:0.95rem; font-weight:600; }

/* Accommodation */
.accommodation { display:flex; align-items:center; gap:10px;
  background:rgba(255,255,255,0.2); border-radius:10px; padding:12px 18px;
  backdrop-filter:blur(5px); }
.accommodation span:first-child { font-size:1.3rem; }

/* Cover slide */
.cover-slide { display:flex; flex-direction:column; justify-content:center;
  align-items:center; text-align:center; min-height:100vh; }
.cover-slide h1 { font-size:3.5rem; font-weight:900; margin-bottom:15px;
  text-shadow:0 4px 20px rgba(0,0,0,0.5); }
.cover-slide .subtitle { font-size:1.3rem; opacity:0.9; margin-bottom:30px; }
.trip-facts { display:flex; gap:20px; flex-wrap:wrap; justify-content:center; }
.fact-card { background:rgba(255,255,255,0.15); border-radius:16px; padding:20px 28px;
  text-align:center; backdrop-filter:blur(10px); min-width:120px; }
.fact-card .fact-number { font-size:2.2rem; font-weight:900; display:block; }
.fact-card .fact-label { font-size:0.85rem; opacity:0.85; }

/* Overview slide */
.overview-grid { display:grid; grid-template-columns:1fr 1fr; gap:15px; }
.overview-card { background:rgba(255,255,255,0.12); border-radius:12px; padding:15px;
  backdrop-filter:blur(5px); }
.overview-card h3 { font-size:1rem; font-weight:700; margin-bottom:10px;
  padding-bottom:8px; border-bottom:1px solid rgba(255,255,255,0.2); }
.overview-card ul { list-style:none; }
.overview-card li { font-size:0.88rem; padding:4px 0; opacity:0.9; }
.overview-card li::before { content:"• "; }

/* Fun facts slide */
.summary-grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(300px,1fr));
  gap:15px; }
.summary-card { background:rgba(255,255,255,0.1); border-radius:12px; padding:18px;
  backdrop-filter:blur(5px); }
.summary-card h3 { font-size:1rem; font-weight:700; margin-bottom:10px;
  padding-bottom:8px; border-bottom:1px solid rgba(255,255,255,0.2); }
.summary-card ul { list-style:none; }
.summary-card li { font-size:0.85rem; padding:5px 0; line-height:1.5;
  border-bottom:1px solid rgba(255,255,255,0.1); }
.summary-card li:last-child { border:none; }
.summary-card strong { opacity:1; color:#ffd700; }

@media (max-width:768px) {
  .day-title { font-size:1.3rem; }
  .overview-grid { grid-template-columns:1fr; }
  .cover-slide h1 { font-size:2.2rem; }
}
'''

js = '''
let currentSlide = 0;
const slides = document.querySelectorAll('.slide');
const dots = document.querySelectorAll('.dot');
const counter = document.getElementById('slideCounter');

function goTo(n) {
  currentSlide = Math.max(0, Math.min(n, slides.length - 1));
  document.querySelector('.slides').style.transform = `translateX(-${currentSlide * 100}vw)`;
  dots.forEach((d,i) => d.classList.toggle('active', i === currentSlide));
  counter.textContent = `${currentSlide + 1} / ${slides.length}`;
}
document.getElementById('prevBtn').onclick = () => goTo(currentSlide - 1);
document.getElementById('nextBtn').onclick = () => goTo(currentSlide + 1);
dots.forEach((d,i) => d.onclick = () => goTo(i));
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight') goTo(currentSlide + 1);
  if (e.key === 'ArrowLeft') goTo(currentSlide - 1);
});
goTo(0);
'''

def slide(id_num, bg_start, bg_end, content):
    return f'''
    <section class="slide day-slide" id="slide-{id_num}" style="--bg-start: {bg_start}; --bg-end: {bg_end};">
{content}
    </section>'''

def day_header(day_num, weekday, title, subtitle):
    return f'''        <div class="day-header">
            <div class="day-number">
                <span class="day">{day_num}</span>
                <span class="weekday">{weekday}</span>
            </div>
            <div>
                <h2 class="day-title">{title}</h2>
                <p class="day-subtitle">{subtitle}</p>
            </div>
        </div>'''

def timeline_item(time, icon, title, desc):
    return f'''            <div class="timeline-item">
                <span class="timeline-time">{time}</span>
                <div class="timeline-icon">{icon}</div>
                <div class="timeline-content">
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
            </div>'''

def accommodation(icon, text):
    return f'''        <div class="accommodation">
            <span>{icon}</span>
            <span>{text}</span>
        </div>'''

def info_card(label, value):
    return f'''            <div class="info-card">
                <div class="label">{label}</div>
                <div class="value">{value}</div>
            </div>'''

# Build slides
slides_html = []

# Slide 1: Cover
cover = '''        <div class="cover-slide">
            <h1>🇯🇵 日本東北 + 東京之旅</h1>
            <p class="subtitle">2026年 2月28日 – 3月8日 ✈️</p>
            <div class="trip-facts">
                <div class="fact-card"><span class="fact-number">9</span><span class="fact-label">天</span></div>
                <div class="fact-card"><span class="fact-number">3</span><span class="fact-label">大主題</span></div>
                <div class="fact-card"><span class="fact-number">4</span><span class="fact-label">住宿酒店</span></div>
                <div class="fact-card"><span class="fact-number">1</span><span class="fact-label">場棒球賽</span></div>
            </div>
        </div>'''
slides_html.append(f'    <section class="slide" id="slide-0" style="--bg-start: #0f0c29; --bg-end: #302b63;">\n{cover}\n    </section>')

# Slide 2: Day 1 (2/28)
d1_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('全天', '✈️', '抵達仙台', '桃園 TPE → 仙台 SDJ，入境日本'),
    timeline_item('抵達後', '🚃', '機場 → 仙台市區', 'リムジンバス或地鐵前往市區'),
    timeline_item('傍晚', '🍜', '仙台牛舌初體驗', '新宿やまと仙台站前店——大塊炭烤牛舌，鮮嫩多汁！'),
    timeline_item('晚間', '🏨', 'Check-in 飯店', 'Hotel Metropolitan Sendai 東大都會飯店'),
]) + '\n        </div>'
slides_html.append(slide(1, '#1a1a2e', '#16213e',
    day_header(0,'週六','Day 1 - 抵達仙台','2月28日 (六) • 桃園 → 仙台') + '\n' + d1_tl + '\n' +
    accommodation('🏨','住宿：仙台東大都會飯店 (Hotel Metropolitan Sendai)')))

# Slide 3: Day 2 (3/1) - Zao Juhyo
d2_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('07:14-08:41', '🚄', 'JR 仙台站 → 山形站', '搭乘 JR 山形新幹線，約87分鐘抵達山形站'),
    timeline_item('09:00-09:45', '🚌', '山形站 → 蔵王温泉站', '搭乘山形巴士或蔵王温泉直通巴士，約45分鐘'),
    timeline_item('10:00-10:15', '🚡', '蔵王温泉站 → 樹冰高原站（山麓線）', '蔵王纜車第一段，樹木逐漸被雪全包覆，形狀越來越像雪怪物🎉'),
    timeline_item('10:15-10:30', '🚡', '樹冰高原站 → 地藏山頂站（山頂線）', '第二段纜車，樹冰群落越來越壯觀，海拔約 1,661 公尺'),
    timeline_item('10:30-12:30', '❄️', '⛄ 蔵王樹冰鑑賞！', '在山頂層層疊疊的雪怪物【Snow Monsters】，如外星球般超現實的奇幻景觀 ❤️'),
    timeline_item('12:30-13:00', '🍜', '山頂小賣屋午餐', '蔵王名物「山菜蕎麥」超香！在地藏山頂享用熱呼呼的蕎麥，冰天裡吹著冷風吃最給力 🍜❤️'),
    timeline_item('13:00-13:30', '🚡', '下山 — 纜車返回山麓站', '纜車下山，返回蔵王温泉站'),
    timeline_item('14:00-15:30', '🥩', '🍽️ Hirata Bokujo Tonkatsu Restaurant', '平田牧場頂級豚排定食，山形品牌豚三元豚！'),
    timeline_item('15:30-17:00', '🚃', '山形駅 → 返回仙台', '攜帶滿滿印象返回仙台，Check in 東日本飯店'),
]) + '\n        </div>'
slides_html.append(slide(2, '#667eea', '#764ba2',
    day_header(1,'週日','Day 2 - 蔵王樹冰 ⛄ Snow Monsters','3月1日 (日) • 仙台 → 山形 → 蔵王温泉 → 樹冰鑑賞') + '\n' + d2_tl + '\n' +
    accommodation('🏨','住宿：東日本飯店 (Hotel East Nihon Sendai)')))

# Slide 4: Day 3 (3/2)
d3_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('07:00', '🍳', '飯店早餐', '享用東大都會飯店自助早餐'),
    timeline_item('09:00-09:09', '🚃', '仙台 → 松島海岸', 'JR 仙石線約40分鐘抵達松島海岸站'),
    timeline_item('09:30-11:00', '⛩️', '松島海岸散策', '瑞巖寺參拜，五大堂、福浦橋等松島地標'),
    timeline_item('11:00-12:00', '🦪', '松島午餐：牡蠣料理', '新鮮現烤牡蠣、牡蠣丼飯，松島必吃特產❤️'),
    timeline_item('12:30-13:48', '🚃', '松島海岸 → 仙台', '搭 JR 返回仙台'),
    timeline_item('14:00-15:00', '⛩️', '瑠鳳殿（ずいほうでん）', '伊達政宗靈廟，桃山建築絕美金漆工藝'),
    timeline_item('15:00-16:00', '🏯', '仙台城跡（青葉城）', '伊達政宗騎馬像，俯瞰仙台市景'),
    timeline_item('16:30', '🚌', '仙台 → 郡山 → 磐梯山', '搭巴士或新幹線前往磐梯山，Check in 星野'),
]) + '\n        </div>'
slides_html.append(slide(3, '#00c6fb', '#005bea',
    day_header(2,'週一','Day 3 - 松島灣 + 仙台歷史巡禮','3月2日 (一) • 松島灣 → 瑠鳳殿 → 仙台城跡') + '\n' + d3_tl + '\n' +
    accommodation('🏨','住宿：星野磐梯山溫泉酒店 (Hoshino Resorts Bandaisan Onsen Hotel)')))

# Slide 5: Day 4 (3/3)
d4_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('07:00', '🍳', '飯店早餐', '享用星野溫泉飯店豐盛早餐'),
    timeline_item('09:00-12:00', '🌲', '磐梯山周邊散策', '裏磐梯自然探索，雪地健行體驗'),
    timeline_item('12:00', '🍽️', '午餐', '飯店餐廳或周邊在地料理'),
    timeline_item('14:00-16:00', '♨️', '溫泉體驗', '星野磐梯山溫泉——在白雪映景中泡湯'),
    timeline_item('19:00', '🍶', '晚餐', '飯店精緻懷石料理'),
]) + '\n        </div>'
slides_html.append(slide(4, '#f7971e', '#ffd200',
    day_header(3,'週二','Day 4 - 磐梯山悠閒日','3月3日 (二) • 磐梯山裏磐梯 • 溫泉 • 自然') + '\n' + d4_tl + '\n' +
    accommodation('🏨','住宿：星野磐梯山溫泉酒店')))

# Slide 6: Day 5 (3/4)
d5_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('08:00', '🍳', '飯店早餐', ''),
    timeline_item('09:30-11:30', '🌅', '五色沼自然探勝路', '翠、青、赤、黃、白——每座沼澤各有神秘色彩'),
    timeline_item('11:30-12:30', '🍜', '五色沼附近午餐', '在地山形料理'),
    timeline_item('13:00-15:00', '🚶', '桧原湖畔散策', '廣闊湖景，冬季雪景如詩如畫'),
    timeline_item('15:00-17:00', '♨️', '溫泉＆Relax', '最後一晚好好享受磐梯山溫泉'),
    timeline_item('19:00', '🍶', '晚餐', '飯店特選料理，明日出發前的最後盛宴'),
]) + '\n        </div>'
slides_html.append(slide(5, '#11998e', '#38ef7d',
    day_header(4,'週三','Day 5 - 五色沼 + 裏磐梯','3月4日 (三) • 五色沼 • 桧原湖 • 溫泉') + '\n' + d5_tl + '\n' +
    accommodation('🏨','住宿：星野磐梯山溫泉酒店')))

# Slide 7: Day 6 (3/5) - Karuizawa + Tokyo
d6_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('07:00', '🍳', '飯店早餐 & 退房', '享用最後一頓磐梯山早餐'),
    timeline_item('10:45-12:00', '🚌', '接駁巴士：磐梯山 → 郡山', '星野接駁巴士（需預約）'),
    timeline_item('12:30-13:23', '🚅', '新幹線：郡山 → 大宮', '搭乘輕井澤方向新幹線'),
    timeline_item('13:29-14:15', '🚅', '新幹線：大宮 → 輕井澤', '備案 12:30-13:48 新幹線直達郡山→東京（不經輕井澤）'),
    timeline_item('14:30-17:30', '🛒', '🛒 輕井澤逛街！', 'Karuizawa Prince Shopping Plaza 購物廣場，日本一線品牌折扣大入手！'),
    timeline_item('18:09-19:12', '🚅', '新幹線：輕井澤 → 東京車站', '滿載而歸，沿途欣賞秀麗山岳景色'),
    timeline_item('19:30', '🏨', 'Check-in OMO3 Tokyo Akasaka', 'OMO3 Tokyo Akasaka by Hoshino Resorts — 交通便利的都市飯店'),
    timeline_item('20:15', '🍽️', '⭐ Misoji by Yoroniku', 'OMO3 館內頂級山形和牛燒肉餐廳，順著日本和牛美味旅程的完美句點！'),
]) + '\n        </div>'
slides_html.append(slide(6, '#f857a6', '#ff5858',
    day_header(5,'週四','Day 6 - 輕井澤逛街 + 前進東京','3月5日 (四) • 磐梯山 → 郡山 → 輕井澤 → 東京 OMO3') + '\n' + d6_tl + '\n' +
    '        <div class="info-cards">\n' + info_card('📝 重要提醒','需預約星野到郡山接駁巴士') + '\n        </div>\n' +
    accommodation('🏨','住宿：OMO3 Tokyo Akasaka by Hoshino Resorts')))

# Slide 8: Day 7 (3/6)
d7_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('09:00', '🍳', 'OMO3 早餐', ''),
    timeline_item('10:00-12:00', '🗼', '東京鐵塔', '登頂俯瞰東京全景'),
    timeline_item('12:00-13:00', '🍽️', '六本木午餐', '六本木之丘餐廳區'),
    timeline_item('13:00-16:00', '🛍️', '東京購物', '表參道、原宿、澀谷'),
    timeline_item('18:00', '🍣', '晚餐', '東京美食探索'),
]) + '\n        </div>'
slides_html.append(slide(7, '#4facfe', '#00f2fe',
    day_header(6,'週五','Day 7 - 東京深度遊','3月6日 (五) • 東京鐵塔 • 六本木 • 表參道') + '\n' + d7_tl + '\n' +
    accommodation('🏨','住宿：OMO3 Tokyo Akasaka by Hoshino Resorts')))

# Slide 9: Day 8 (3/7) - Baseball
d8_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('早上', '🚅', '東京 → 仙台', '新幹線返回仙台'),
    timeline_item('抵達後', '🏨', 'Check-in 仙台東大都會飯店', '安頓行李'),
    timeline_item('下午', '⚾', '前進 Rakuten Mobile Park', '搭仙台地鐵前往球場'),
    timeline_item('18:00', '⚾', '⭐ WBC 熱身賽：台灣 vs 日本', '為中華隊加油！全力吶喊！'),
    timeline_item('賽後', '🍻', '賽後慶功宴', '仙台市區熱鬧居酒屋'),
]) + '\n        </div>'
slides_html.append(slide(8, '#f093fb', '#f5576c',
    day_header(7,'週六','Day 8 - 棒球賽 ⚾','3月7日 (六) • 東京 → 仙台 • 台灣 vs 日本') + '\n' + d8_tl + '\n' +
    accommodation('🏨','住宿：仙台東大都會飯店 (Hotel Metropolitan Sendai)')))

# Slide 10: Day 9 (3/8) - Return
d9_tl = '''        <div class="timeline">
''' + '\n'.join([
    timeline_item('早餐', '🍳', '早餐 最晚 14:00 退房', ''),
    timeline_item('下午', '✈️', '仙台 → 桃園', '帶著滿滿回憶平安返台！'),
]) + '\n        </div>'
slides_html.append(slide(9, '#a18cd1', '#fbc2eb',
    day_header(8,'週日','Day 9 - 返台','3月8日 (日) • 仙台 → 桃園 ✈️') + '\n' + d9_tl))

# Slide 11: Overview
overview = '''        <div class="day-header">
            <div><h2 class="day-title">📋 行程總覽</h2><p class="day-subtitle">9天8夜 • 東北 + 東京精華路線</p></div>
        </div>
        <div class="overview-grid">
            <div class="overview-card"><h3>🗓️ 每日行程</h3><ul>
                <li>Day 1 (2/28)：抵達仙台</li>
                <li>Day 2 (3/1)：蔵王樹冰 Snow Monsters</li>
                <li>Day 3 (3/2)：松島灣 + 仙台歷史巡禮</li>
                <li>Day 4 (3/3)：磐梯山悠閒日</li>
                <li>Day 5 (3/4)：五色沼 + 裏磐梯</li>
                <li>Day 6 (3/5)：輕井澤逛街 + 前進東京</li>
                <li>Day 7 (3/6)：東京深度遊</li>
                <li>Day 8 (3/7)：棒球賽 台灣 vs 日本</li>
                <li>Day 9 (3/8)：返台</li>
            </ul></div>
            <div class="overview-card"><h3>🏨 住宿安排</h3><ul>
                <li>3/1：東日本飯店（1晚）</li>
                <li>3/2-3/4：星野磐梯山溫泉酒店（3晚）</li>
                <li>3/5-3/6：OMO3 Tokyo Akasaka（2晚）</li>
                <li>3/7：仙台東大都會飯店（1晚）</li>
            </ul></div>
            <div class="overview-card"><h3>⭐ 重點行程</h3><ul>
                <li>蔵王樹冰 Snow Monsters</li>
                <li>松島灣（日本三景）</li>
                <li>五色沼自然探勝路</li>
                <li>輕井澤 Prince Shopping Plaza</li>
                <li>Misoji by Yoroniku 和牛燒肉</li>
                <li>WBC 棒球賽 台灣 vs 日本</li>
            </ul></div>
            <div class="overview-card"><h3>🎿 主題特色</h3><ul>
                <li>❄️ 雪國奇景：蔵王樹冰</li>
                <li>♨️ 溫泉度假：星野磐梯山</li>
                <li>🛍️ 購物天堂：輕井澤 + 東京</li>
                <li>⚾ 棒球熱血：台日對決</li>
            </ul></div>
        </div>'''
slides_html.append(f'    <section class="slide" id="slide-10" style="--bg-start: #2c3e50; --bg-end: #4ca1af;">\n{overview}\n    </section>')

# Slide 12: Fun Facts
facts = '''        <div class="day-header">
            <div><h2 class="day-title">🧊 景點冷知識</h2><p class="day-subtitle">好玩又漲知識的旅遊小百科</p></div>
        </div>
        <div class="summary-grid" style="margin-top: 20px;">
            <div class="summary-card"><h3>❄️ 蔵王樹冰 (Zao Juhyo)</h3><ul>
                <li><strong>什麼是樹冰？</strong>冷濕氣遇上倒根山毛樹（鷹柏 fir）吹香雪、結冰後形成的巨大冰雪形態，被對比為「雪怪物 Snow Monsters」</li>
                <li><strong>最佳鑑賞期：</strong>1月下旬～3月中旬，3月1日正是黃金期！</li>
                <li><strong>海拔：</strong>地藏山頂站 1,661 公尺，冬季氣溫可達 -15°C，記得穿好保暖</li>
                <li><strong>纜車時間：</strong>山麓線 8:30～17:00，山頂線 8:45～16:45</li>
                <li><strong>冷知識：</strong>蔵王樹冰需要「冷濕氣 + 雨 + 風」三項條件同時滿足才能形成，是大自然的奇蹟！完全形成需數週時間</li>
                <li><strong>山形蔵王温泉：</strong>縣內數一數二的温泉鄉，欣賞樹冰後可以下山泡湯，完美收官！</li>
            </ul></div>
            <div class="summary-card"><h3>⛷️ Liza World 滑雪場</h3><ul>
                <li><strong>位置：</strong>山形縣 Kaminoyama（上山市）附近，日本東北知名滑雪場</li>
                <li><strong>特色：</strong>多樣化雪道適合各級滑雪者，家庭同樂首選</li>
                <li><strong>雪質：</strong>山形東北粉雪品質絕佳，乾燥鬆軟</li>
                <li><strong>設施：</strong>滑雪、雪橇、溫泉全齊備</li>
                <li><strong>冷知識：</strong>山形縣年降雪量驚人，是日本最佳粉雪產地之一</li>
            </ul></div>
            <div class="summary-card"><h3>🍖 Hirata Bokujo Tonkatsu</h3><ul>
                <li><strong>品牌：</strong>平田牧場——山形縣老字號養豬品牌，三元豚（三品種交配）頂級豬種</li>
                <li><strong>特色：</strong>厚切豚排、低溫慢炸工藝，外脆內嫩令人難忘</li>
                <li><strong>必吃：</strong>山形豚三元豚黃金炸豬排定食</li>
                <li><strong>地點：</strong>山形市區多家分店，交通便利</li>
            </ul></div>
            <div class="summary-card"><h3>🥩 Misoji by Yoroniku</h3><ul>
                <li><strong>起源：</strong>Yoroniku（よろにく）是東京知名頂級燒肉餐廳，六本木本店一位難求</li>
                <li><strong>Misoji：</strong>OMO3 Tokyo Akasaka 館內分店，「Misoji」即日文「三十」之意，象徵精心呈現的得意之作</li>
                <li><strong>和牛：</strong>主打山形和牛，油脂量適中、肉質細嫩，入口即化又不失嚼勁</li>
                <li><strong>冷知識：</strong>食材嚴選自日本各地當季和牛，店內有專屬燒肉師傅細心服務</li>
                <li><strong>預約：</strong>極為熱門，強烈建議提前至少一週預約！</li>
            </ul></div>
            <div class="summary-card"><h3>🛍️ 輕井澤 Prince Shopping Plaza 必買指南</h3><ul>
                <li><strong>規模：</strong>關東最大 Outlet 之一，約 240 家店鋪，緊鄰輕井澤車站步行即達</li>
                <li><strong>精品折扣：</strong>PRADA、GUCCI、BALENCIAGA、COACH、BURBERRY、BOTTEGA VENETA，約 3–6 折</li>
                <li><strong>戶外必買⭐：</strong>DESCENTE「水澤羽絨（MIZUSAWA DOWN）」是日本最強機能羽絨外套，防水輕量</li>
                <li><strong>更多戶外品牌：</strong>Arc'teryx、THE NORTH FACE、Columbia、adidas、Nike、New Balance</li>
                <li><strong>廚具好物：</strong>LE CREUSET 鑄鐵鍋、ZWILLING 德國雙人刀具，比台灣便宜 30–50%</li>
                <li><strong>在地伴手禮：</strong>Sawaya（沢屋）輕井澤果醬，口味多達 50 種以上</li>
                <li><strong>冷知識：</strong>輕井澤是明治時代外國人夏都，日本皇室度假地，夏季地價比東京市中心還貴！</li>
            </ul></div>
            <div class="summary-card"><h3>🥟 仙台美食冷知識</h3><ul>
                <li><strong>牛舌：</strong>二戰後因駐日美軍不吃牛舌，成為廉價食材發展成名物</li>
                <li><strong>炭火燒烤：</strong>仙台牛舌用炭火燒烤，外酥內嫩是特色</li>
                <li><strong>毛豆泥：</strong>仙台名物「ずんだ茶」（毛豆奶昔）超人氣</li>
                <li><strong>萩之月：</strong>仙台代表伴手禮，蛋糕外皮包裹奶油內餡</li>
            </ul></div>
            <div class="summary-card"><h3>⛩️ 瑠鳳殿 (ずいほうでん)</h3><ul>
                <li><strong>建造年代：</strong>1637年，伊達政宗死後由其子忠宗建造</li>
                <li><strong>歷史意義：</strong>伊達政宗的靈廟，展現桃山時代絢爛的建築風格</li>
                <li><strong>冷知識：</strong>原建築在二戰期間被燒毀，現在看到的是1979年重建的複製品</li>
                <li><strong>特色：</strong>金箔裝飾、豪華的黑漆塗裝，被指定為國寶</li>
                <li><strong>必看：</strong>三代藩主的感仙殿、善應殿也在同一區域</li>
            </ul></div>
            <div class="summary-card"><h3>🏯 仙台城跡 (青葉城)</h3><ul>
                <li><strong>建造年代：</strong>1601年，由伊達政宗建造</li>
                <li><strong>别稱：</strong>「青葉城」，因山上青葉繁茂而得名</li>
                <li><strong>政治智慧：</strong>政宗刻意不建天守閣，避免成為攻擊目標</li>
                <li><strong>歷史：</strong>明治維新後廢城，僅存石牆與城跡</li>
                <li><strong>必拍：</strong>伊達政宗騎馬像，仙台市最具代表性地標</li>
                <li><strong>景觀：</strong>天氣晴朗時可看見太平洋！</li>
            </ul></div>
            <div class="summary-card"><h3>🌊 松島灣 (日本三景)</h3><ul>
                <li><strong>地位：</strong>與宮島、天橋立並列為「日本三景」</li>
                <li><strong>島嶼數量：</strong>約260座大小島嶼散布灣內</li>
                <li><strong>冷知識：</strong>俳聖松尾芭蕉曾造訪，但留下「松島之美讓人失語」不作俳句</li>
                <li><strong>冷知識：</strong>3.11海嘯時，島嶼群成為天然防波堤，保護了沿岸</li>
                <li><strong>特產：</strong>松島牡蠣全國聞名，必吃！</li>
            </ul></div>
            <div class="summary-card"><h3>🌈 五色沼</h3><ul>
                <li><strong>位置：</strong>福島縣裏磐梯，磐梯山麓的神秘湖沼群</li>
                <li><strong>五色之謎：</strong>因火山噴發後的礦物質（硫、鐵、鋁）溶於水中，導致光散射不同而呈現翠、青、赤、黃、白等色</li>
                <li><strong>青沼（毘沙門沼）：</strong>最具代表性，含鋁離子使湛藍如寶石</li>
                <li><strong>冷知識：</strong>每座沼澤的顏色會隨季節、天氣、時間略有變化</li>
            </ul></div>
        </div>'''
slides_html.append(f'    <section class="slide" id="slide-11" style="--bg-start: #1d2671; --bg-end: #c33764;">\n{facts}\n    </section>')

# Count total slides
total = len(slides_html)
dots_html = '\n'.join(f'    <div class="dot" onclick="goTo({i})"></div>' for i in range(total))

html = f'''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🇯🇵 日本東北 + 東京之旅 2026</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;600;700;900&display=swap" rel="stylesheet">
    <style>{css}</style>
</head>
<body>
<div class="presentation">
    <button class="nav-btn" id="prevBtn">‹</button>
    <button class="nav-btn" id="nextBtn">›</button>
    <div class="dot-nav">
{dots_html}
    </div>
    <span class="slide-counter" id="slideCounter">1 / {total}</span>
    <div class="slides">
{''.join(slides_html)}
    </div>
</div>
<script>{js}</script>
</body>
</html>'''

with open(r'd:\Sendai\japan_trip_presentation.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f'Done! {len(html)} chars, {total} slides')
