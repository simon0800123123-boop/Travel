# -*- coding: utf-8 -*-

css = '''* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: 'Noto Sans TC', 'Microsoft JhengHei', sans-serif; background: #1a1a2e; color: #fff; }
.presentation { width: 100vw; height: 100vh; overflow: hidden; position: relative; }
.slides { display: flex; transition: transform 0.6s cubic-bezier(0.77,0,0.175,1); height: 100%; }
.slide { min-width: 100vw; height: 100%; overflow-y: auto; padding: 30px; position: relative;
  background: linear-gradient(135deg, var(--bg-start), var(--bg-end)); }
.slide::before { content:""; position:absolute; inset:0; background:rgba(0,0,0,0.35); pointer-events:none; }
.slide > * { position: relative; z-index:1; }
.nav-btn { position:fixed; top:50%; transform:translateY(-50%); z-index:100;
  background:rgba(255,255,255,0.2); border:none; color:#fff; font-size:2rem;
  width:50px; height:50px; border-radius:50%; cursor:pointer; backdrop-filter:blur(10px); transition:all 0.3s; }
.nav-btn:hover { background:rgba(255,255,255,0.4); }
#prevBtn { left:15px; } #nextBtn { right:15px; }
.slide-counter { position:fixed; bottom:20px; left:50%; transform:translateX(-50%);
  background:rgba(0,0,0,0.5); padding:8px 20px; border-radius:20px; font-size:0.9rem; }
.dot-nav { position:fixed; bottom:55px; left:50%; transform:translateX(-50%); display:flex; gap:8px; }
.dot { width:10px; height:10px; border-radius:50%; background:rgba(255,255,255,0.4); cursor:pointer; transition:all 0.3s; }
.dot.active { background:#fff; transform:scale(1.3); }
.day-header { display:flex; align-items:center; gap:20px; margin-bottom:25px;
  padding-bottom:20px; border-bottom:2px solid rgba(255,255,255,0.3); }
.day-number { background:rgba(255,255,255,0.2); border-radius:16px; padding:12px 20px;
  text-align:center; min-width:80px; backdrop-filter:blur(10px); }
.day-number .day { display:block; font-size:2.5rem; font-weight:900; line-height:1; }
.day-number .weekday { font-size:0.85rem; opacity:0.8; }
.day-title { font-size:1.8rem; font-weight:700; margin-bottom:5px; }
.day-subtitle { font-size:1rem; opacity:0.85; }
.timeline { display:flex; flex-direction:column; gap:12px; margin-bottom:20px; }
.timeline-item { display:flex; align-items:flex-start; gap:15px;
  background:rgba(255,255,255,0.1); border-radius:12px; padding:14px;
  backdrop-filter:blur(5px); transition:transform 0.2s; }
.timeline-item:hover { transform:translateX(5px); }
.timeline-time { min-width:115px; font-size:0.85rem; font-weight:600; opacity:0.9; padding-top:2px; }
.timeline-icon { font-size:1.4rem; min-width:35px; text-align:center; }
.timeline-content h3 { font-size:1rem; font-weight:700; margin-bottom:4px; }
.timeline-content p { font-size:0.88rem; opacity:0.85; line-height:1.5; }
.info-cards { display:flex; gap:12px; flex-wrap:wrap; margin-bottom:15px; }
.info-card { background:rgba(255,255,255,0.15); border-radius:10px; padding:12px 16px;
  flex:1; min-width:150px; backdrop-filter:blur(5px); }
.info-card .label { font-size:0.8rem; opacity:0.8; margin-bottom:4px; }
.info-card .value { font-size:0.95rem; font-weight:600; }
.accommodation { display:flex; align-items:center; gap:10px;
  background:rgba(255,255,255,0.2); border-radius:10px; padding:12px 18px;
  backdrop-filter:blur(5px); margin-top:8px; }
.accommodation span:first-child { font-size:1.3rem; }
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
.overview-grid { display:grid; grid-template-columns:1fr 1fr; gap:15px; }
.overview-card { background:rgba(255,255,255,0.12); border-radius:12px; padding:15px; backdrop-filter:blur(5px); }
.overview-card h3 { font-size:1rem; font-weight:700; margin-bottom:10px;
  padding-bottom:8px; border-bottom:1px solid rgba(255,255,255,0.2); }
.overview-card ul { list-style:none; }
.overview-card li { font-size:0.88rem; padding:4px 0; opacity:0.9; }
.overview-card li::before { content:"• "; }
.summary-grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(300px,1fr)); gap:15px; }
.summary-card { background:rgba(255,255,255,0.1); border-radius:12px; padding:18px; backdrop-filter:blur(5px); }
.summary-card h3 { font-size:1rem; font-weight:700; margin-bottom:10px;
  padding-bottom:8px; border-bottom:1px solid rgba(255,255,255,0.2); }
.summary-card ul { list-style:none; }
.summary-card li { font-size:0.85rem; padding:5px 0; line-height:1.5;
  border-bottom:1px solid rgba(255,255,255,0.1); }
.summary-card li:last-child { border:none; }
.summary-card strong { color:#ffd700; }
@media (max-width:768px) {
  .day-title { font-size:1.3rem; }
  .overview-grid { grid-template-columns:1fr; }
  .cover-slide h1 { font-size:2.2rem; }
}'''

def ti(time, icon, title, desc=''):
    d = f'\n                    <p>{desc}</p>' if desc else ''
    return f'''            <div class="timeline-item">
                <span class="timeline-time">{time}</span>
                <div class="timeline-icon">{icon}</div>
                <div class="timeline-content">
                    <h3>{title}</h3>{d}
                </div>
            </div>'''

def hotel(text):
    return f'''        <div class="accommodation"><span>🏨</span><span>住宿：{text}</span></div>'''

slides = []

# ─── Slide 0: Cover ───
slides.append(('slide-0','#0f0c29','#302b63', '''        <div class="cover-slide">
            <h1>🇯🇵 日本東北 + 東京之旅</h1>
            <p class="subtitle">2026年 2月28日 – 3月8日 ✈️</p>
            <div class="trip-facts">
                <div class="fact-card"><span class="fact-number">9</span><span class="fact-label">天</span></div>
                <div class="fact-card"><span class="fact-number">2</span><span class="fact-label">場棒球賽</span></div>
                <div class="fact-card"><span class="fact-number">2</span><span class="fact-label">天滑雪</span></div>
                <div class="fact-card"><span class="fact-number">1</span><span class="fact-label">蔵王樹冰</span></div>
            </div>
        </div>'''))

# ─── Slide 1: Day 1 (2/28 六) 抵達仙台 ───
d1 = '\n'.join([
    ti('07:00','✈️','CI111 桃園 → 仙台（SDJ）','Eva Air，約3.5小時飛行'),
    ti('10:30','🛬','抵達仙台機場','入境日本，換行程交通卡'),
    ti('11:30','🚌','利木津巴士 機場 → 仙台站','リムジンバス 約40分，¥1,000/人'),
    ti('傍晚','🥩','🍽️ 善治郎 牛たん（仙台站附近）','仙台名物牛舌！厚切炭烤，Q彈鮮嫩。推薦：牛たん定食（附麥飯+尾湯）'),
    ti('晚間','🏨','Check-in Hotel Metropolitan Sendai','JR 仙台站連通，地點絕佳'),
])
slides.append(('slide-1','#1a1a2e','#16213e',
    '''        <div class="day-header"><div class="day-number"><span class="day">1</span><span class="weekday">週六</span></div>
            <div><h2 class="day-title">Day 1 - 抵達仙台 🛬</h2>
            <p class="day-subtitle">2月28日 (六) • 桃園 TPE → 仙台 SDJ</p></div></div>
        <div class="timeline">''' + d1 + '''
        </div>''' + hotel('Hotel Metropolitan Sendai 仙台大都會飯店')))

# ─── Slide 2: Day 2 (3/1 日) 蔵王樹冰 ───
d2 = '\n'.join([
    ti('07:14-08:41','🚄','JR 仙台站 → 山形站','山形新幹線「つばさ」 / 在來線，約87分鐘'),
    ti('09:00-09:45','🚌','山形站 → 蔵王温泉','山形交通バス「蔵王温泉行」，約45分鐘，¥900/人'),
    ti('10:00-10:15','🚡','山麓線纜車：蔵王温泉站 → 樹冰高原站','第一段纜車，樹木逐漸被雪覆蓋，慢慢變成雪怪物形狀！'),
    ti('10:15-10:30','🚡','山頂線纜車：樹冰高原站 → 地藏山頂站','第二段，海拔1,661m，眼前全是巨大 Snow Monsters！'),
    ti('10:30-12:30','❄️','⛄ 蔵王樹冰鑑賞！Snow Monsters！','層層疊疊如外星球的奇幻景觀，冬季氣溫 -15°C，請穿最厚！'),
    ti('12:30-13:00','🍜','山頂小屋午餐','蔵王名物「山菜蕎麥麵」，冰天雪地吃最暖心 🍜'),
    ti('13:00-13:30','🚡','纜車下山 → 蔵王温泉站',''),
    ti('14:00-15:30','🥩','🍖 Hirata Bokujo Tonkatsu Restaurant','平田牧場三元豚炸豬排，山形縣頂級豬肉品牌！'),
    ti('15:50-17:22','🚄','山形站 → JR 仙山線 → 仙台站',''),
    ti('17:30','🏨','Check-in Hotel Metropolitan Sendai East',''),
])
slides.append(('slide-2','#667eea','#764ba2',
    '''        <div class="day-header"><div class="day-number"><span class="day">2</span><span class="weekday">週日</span></div>
            <div><h2 class="day-title">Day 2 - 蔵王樹冰 ⛄ Snow Monsters</h2>
            <p class="day-subtitle">3月1日 (日) • 仙台 → 山形 → 蔵王温泉 → 樹冰鑑賞</p></div></div>
        <div class="timeline">''' + d2 + '''
        </div>''' + hotel('Hotel Metropolitan Sendai East 仙台東大都會飯店')))

# ─── Slide 3: Day 3 (3/2 一) 松島 ───
d3 = '\n'.join([
    ti('07:35-08:42','🚄','JR 仙台站 → 山形站（再確認時刻表）','或搭仙石線'),
    ti('09:00-09:30','🚃','仙台站 → 松島海岸站','JR 仙石線，約40分鐘，¥420/人'),
    ti('09:30-10:00','🌊','松島灣散策','日本三景之一，約260座島嶼'),
    ti('10:00-11:00','⛩️','瑞巖寺（ずいがんじ）','松島最古老寺廟，洞窟雕刻奇特'),
    ti('11:00-11:30','🌉','五大堂 + 福浦橋','松島代表性地標，必拍！'),
    ti('11:30-12:30','🦪','午餐：松島牡蠣料理','松尾芭蕉也讚嘆的牡蠣！現烤牡蠣 + 牡蠣丼。推薦：さんとり茶屋'),
    ti('13:30-14:48','🚃','松島海岸 → 仙台','JR 回程'),
    ti('14:00-15:00','⛩️','瑠鳳殿（ずいほうでん）','伊達政宗靈廟，桃山建築金箔絢爛'),
    ti('15:00-16:00','🏯','仙台城跡（青葉城）','伊達政宗騎馬像，俯瞰仙台全景'),
    ti('16:30-18:00','🚅/🚌','仙台 → 郡山 → 磐梯山 Hoshino','新幹線或高速バス，Check in 星野リゾート'),
])
slides.append(('slide-3','#00c6fb','#005bea',
    '''        <div class="day-header"><div class="day-number"><span class="day">3</span><span class="weekday">週一</span></div>
            <div><h2 class="day-title">Day 3 - 松島灣 + 仙台歷史巡禮</h2>
            <p class="day-subtitle">3月2日 (一) • 松島灣（日本三景）→ 瑠鳳殿 → 仙台城跡</p></div></div>
        <div class="timeline">''' + d3 + '''
        </div>''' + hotel('Hoshino Resorts Bandaisan Onsen Hotel 星野磐梯山溫泉酒店')))

# ─── Slide 4: Day 4 (3/3 二) 滑雪 ───
d4 = '\n'.join([
    ti('07:30','🍳','飯店早餐','星野リゾート豐盛早餐'),
    ti('09:00-09:30','🚌','飯店接駁巴士 → 磐梯山スキー場',''),
    ti('09:30-12:00','⛷️','午前滑雪！','磐梯山ゴールドラインスキー場，雪質粉雪絕佳'),
    ti('12:00-13:00','🍜','山頂レストラン 午餐','滑雪場內餐廳，暖呼呼的拉麵/咖哩飯'),
    ti('13:00-16:30','⛷️','午後滑雪！','繼續征服雪道，挑戰更多路線！'),
    ti('17:00','♨️','返回飯店 + 溫泉','泡磐梯山溫泉，消除滑雪疲勞'),
    ti('19:00','🍶','晚餐','飯店懷石料理'),
])
slides.append(('slide-4','#f7971e','#ffd200',
    '''        <div class="day-header"><div class="day-number"><span class="day">4</span><span class="weekday">週二</span></div>
            <div><h2 class="day-title">Day 4 - 磐梯山 滑雪 Day 1 ⛷️</h2>
            <p class="day-subtitle">3月3日 (二) • 磐梯山スキー場 • 粉雪天堂</p></div></div>
        <div class="timeline">''' + d4 + '''
        </div>''' + hotel('Hoshino Resorts Bandaisan Onsen Hotel 星野磐梯山溫泉酒店')))

# ─── Slide 5: Day 5 (3/4 三) 滑雪 ───
d5 = '\n'.join([
    ti('07:30','🍳','飯店早餐',''),
    ti('09:00-12:00','⛷️','午前滑雪！','第二天滑雪，技術更上手！'),
    ti('12:00-13:00','🍱','山頂餐廳午餐',''),
    ti('13:00-16:30','⛷️','午後滑雪 / 自由活動','也可選擇五色沼附近散策（需包車或計程車）'),
    ti('17:00','♨️','溫泉 & Relax','磐梯山最後一晚，好好泡湯'),
    ti('19:00','🍷','晚餐','飯店特選料理，明日出發前最後盛宴'),
])
slides.append(('slide-5','#11998e','#38ef7d',
    '''        <div class="day-header"><div class="day-number"><span class="day">5</span><span class="weekday">週三</span></div>
            <div><h2 class="day-title">Day 5 - 磐梯山 滑雪 Day 2 ⛷️</h2>
            <p class="day-subtitle">3月4日 (三) • 磐梯山スキー場 • 最後一日滑雪</p></div></div>
        <div class="timeline">''' + d5 + '''
        </div>''' + hotel('Hoshino Resorts Bandaisan Onsen Hotel 星野磐梯山溫泉酒店')))

# ─── Slide 6: Day 6 (3/5 四) 輕井澤 + 東京 ───
d6 = '\n'.join([
    ti('07:00','🍳','飯店早餐 & 退房',''),
    ti('10:45-12:00','🚌','星野接駁巴士：磐梯山 → 郡山站','⚠️ 需提前預約！'),
    ti('12:30-13:23','🚅','新幹線：郡山 → 大宮',''),
    ti('13:29-14:15','🚅','新幹線：大宮 → 輕井澤','備案：郡山→東京（不停輕井澤）'),
    ti('14:30-17:30','🛒','🛍️ 輕井澤 Prince Shopping Plaza','約240家品牌 Outlet！DESCENTE水澤羽絨、Arc\'teryx、PRADA、COACH、LE CREUSET'),
    ti('18:09-19:12','🚅','新幹線：輕井澤 → 東京駅','¥6,000 左右'),
    ti('19:30','🏨','Check-in OMO3 Tokyo Akasaka by Hoshino','赤坂，地鐵交通便利'),
    ti('20:15','🥩','⭐ Misoji by Yoroniku','OMO3 館內，山形和牛燒肉，六本木 Yoroniku 系列！需提前預約'),
])
slides.append(('slide-6','#f857a6','#ff5858',
    '''        <div class="day-header"><div class="day-number"><span class="day">6</span><span class="weekday">週四</span></div>
            <div><h2 class="day-title">Day 6 - 輕井澤逛街 + 前進東京 🛍️</h2>
            <p class="day-subtitle">3月5日 (四) • 磐梯山 → 郡山 → 輕井澤 → 東京</p></div></div>
        <div class="timeline">''' + d6 + '''
        </div>''' + hotel('OMO3 Tokyo Akasaka by Hoshino Resorts')))

# ─── Slide 7: Day 7 (3/6 五) 東京 + 台日戰 ───
d7 = '\n'.join([
    ti('09:00','🍳','OMO3 早餐',''),
    ti('10:00-11:00','🚇','前往 極味屋 (Kiwamiya)','搭地鐵前往餐廳（赤坂近鄰區）'),
    ti('11:00-13:00','🍔','⭐ 極味屋 (Kiwamiya) ランチ','日本人氣漢堡排名店！黑毛和牛100%，外酥內嫩爆漿！推薦：特上ハンバーグ'),
    ti('13:00-16:00','🛍️','東京自由購物','表參道・原宿・澀谷，東京最潮流行區'),
    ti('16:30-17:00','🚇','前往球場','搭地鐵或タクシー前往比賽場館'),
    ti('17:00-21:00','⚾','⭐⭐ 台灣 vs 日本！','WBC 熱身賽！為中華隊拼命加油！激盪台日棒球對決！🔥'),
    ti('賽後','🍻','賽後慶功宴','東京居酒屋，不管輸贏都痛快喝一杯！'),
])
slides.append(('slide-7','#4facfe','#00f2fe',
    '''        <div class="day-header"><div class="day-number"><span class="day">7</span><span class="weekday">週五</span></div>
            <div><h2 class="day-title">Day 7 - 東京 極味屋 + 台日棒球 ⚾</h2>
            <p class="day-subtitle">3月6日 (五) • 東京 • 極味屋和牛 • 台灣 vs 日本</p></div></div>
        <div class="timeline">''' + d7 + '''
        </div>''' + hotel('OMO3 Tokyo Akasaka by Hoshino Resorts')))

# ─── Slide 8: Day 8 (3/7 六) 台捷戰 + 返仙台 + 牛舌閣 ───
d8 = '\n'.join([
    ti('早上','🍳','OMO3 早餐 & 退房','最晚 check-out'),
    ti('10:15-10:30','🚅','前往東京發車準備',''),
    ti('10:30-12:37','🚅','新幹線：東京 → 仙台','はやぶさ號約90分'),
    ti('12:00（現地）','⚾','⭐⭐ 台灣 vs 捷克！','WBC 熱身賽第二場，拼命應援！'),
    ti('13:10-13:37（備案）','🚅','仙台到達','回到仙台 Hotel Metropolitan Sendai East'),
    ti('13:30','🏨','Check-in Hotel Metropolitan Sendai East','放下行李，輕裝去看球！'),
    ti('下午','⚾','前往 Rakuten Mobile Park 仙台','搭地鐵東西線「宮城野通」站步行約5分'),
    ti('18:00−+','⚾','台灣 vs 捷克！加油！','在地主隊主場聲援中華隊！完全不同於東京球場氛圍！'),
    ti('賽後','🍖','⭐ 晚餐：牛舌閣 (Gyutankaku)','仙台知名牛舌餐廳，炭烤厚切牛舌 + 麥飯 + 牛尾湯！旅程最後的美味！❤️'),
])
slides.append(('slide-8','#f093fb','#f5576c',
    '''        <div class="day-header"><div class="day-number"><span class="day">8</span><span class="weekday">週六</span></div>
            <div><h2 class="day-title">Day 8 - 台捷棒球 + 返仙台 + 牛舌閣 ⚾🍖</h2>
            <p class="day-subtitle">3月7日 (六) • 東京 → 仙台 • 台灣 vs 捷克 • 牛舌閣</p></div></div>
        <div class="timeline">''' + d8 + '''
        </div>''' + hotel('Hotel Metropolitan Sendai East 仙台東大都會飯店')))

# ─── Slide 9: Day 9 (3/8 日) 返台 ───
d9 = '\n'.join([
    ti('早餐','🍳','最後早餐，買伴手禮','萩の月、ずんだ餅、支倉焼、牛舌生ソーセージ 全部帶走！'),
    ti('最晚14:00','🧳','退房',''),
    ti('14:25-15:05','🚌','利木津巴士：仙台站 → 仙台機場','¥1,000/人'),
    ti('16:20','✈️','CI112 仙台 SDJ → 桃園 TPE','帶著滿滿回憶上機！'),
    ti('20:00（台灣時間）','🏠','抵達桃園國際機場','旅程圓滿結束！✨'),
])
slides.append(('slide-9','#a18cd1','#fbc2eb',
    '''        <div class="day-header"><div class="day-number"><span class="day">9</span><span class="weekday">週日</span></div>
            <div><h2 class="day-title">Day 9 - 買伴手禮 + 返台 ✈️</h2>
            <p class="day-subtitle">3月8日 (日) • 仙台 → 桃園 CI112</p></div></div>
        <div class="timeline">''' + d9 + '''
        </div>'''))

# ─── Slide 10: Overview ───
slides.append(('slide-10','#2c3e50','#4ca1af', '''        <div class="day-header">
            <div><h2 class="day-title">📋 行程總覽</h2><p class="day-subtitle">9天8夜 • 東北 + 東京精華路線</p></div>
        </div>
        <div class="overview-grid">
            <div class="overview-card"><h3>🗓️ 每日行程</h3><ul>
                <li>Day 1 (2/28 六)：CI111 抵達仙台 · 善治郎牛舌</li>
                <li>Day 2 (3/1 日)：蔵王樹冰 Snow Monsters ⛄</li>
                <li>Day 3 (3/2 一)：松島灣 + 瑠鳳殿 + 仙台城跡</li>
                <li>Day 4 (3/3 二)：磐梯山滑雪 Day 1 ⛷️</li>
                <li>Day 5 (3/4 三)：磐梯山滑雪 Day 2 ⛷️</li>
                <li>Day 6 (3/5 四)：輕井澤逛街 + 前進東京</li>
                <li>Day 7 (3/6 五)：極味屋 + 台灣 vs 日本 ⚾</li>
                <li>Day 8 (3/7 六)：台灣 vs 捷克 + 仙台牛舌閣 ⚾🍖</li>
                <li>Day 9 (3/8 日)：CI112 返台</li>
            </ul></div>
            <div class="overview-card"><h3>🏨 住宿安排</h3><ul>
                <li>2/28：Hotel Metropolitan Sendai（1晚）</li>
                <li>3/1：Hotel Metropolitan Sendai East（1晚）</li>
                <li>3/2-3/4：星野磐梯山溫泉酒店（3晚）</li>
                <li>3/5-3/6：OMO3 Tokyo Akasaka（2晚）</li>
                <li>3/7：Hotel Metropolitan Sendai East（1晚）</li>
            </ul></div>
            <div class="overview-card"><h3>⭐ 餐廳預約清單</h3><ul>
                <li>善治郎（仙台，牛舌）★ 建議預約</li>
                <li>Hirata Bokujo Tonkatsu（山形，豚排）</li>
                <li>Misoji by Yoroniku（東京赤坂，和牛燒肉）★★ 必須預約</li>
                <li>極味屋 Kiwamiya（東京，漢堡排）</li>
                <li>牛舌閣（仙台，牛舌）★ 建議預約</li>
            </ul></div>
            <div class="overview-card"><h3>🎌 主題特色</h3><ul>
                <li>❄️ 雪國奇景：蔵王樹冰 Snow Monsters</li>
                <li>⛷️ 滑雪天堂：磐梯山スキー場 2天</li>
                <li>♨️ 溫泉度假：星野磐梯山溫泉</li>
                <li>🛍️ 購物天堂：輕井澤 Outlet + 東京</li>
                <li>⚾ 棒球熱血：台日 + 台捷連兩場！</li>
                <li>🥩 美食之旅：牛舌 · 豚排 · 和牛 · 燒肉</li>
            </ul></div>
        </div>'''))

# ─── Slide 11: Food & Shopping Recommendations ───
slides.append(('slide-11','#134e5e','#71b280', '''        <div class="day-header">
            <div><h2 class="day-title">🍽️ 美食 & 購物推薦</h2><p class="day-subtitle">各地精選必吃必買清單</p></div>
        </div>
        <div class="summary-grid" style="margin-top:20px;">
            <div class="summary-card"><h3>🥩 仙台 - 牛舌</h3><ul>
                <li><strong>善治郎（Day 1）</strong>仙台牛舌老字號，炭火慢烤厚切牛舌，附麥飯+尾湯套餐，JR仙台站旁</li>
                <li><strong>牛舌閣（Day 8）</strong>仙台人氣牛舌名店，旅程最後一頓大滿足！</li>
                <li><strong>伴手禮</strong>牛たん生ソーセージ（真空包）、牛たんせんべい、萩の月（名菓）、ずんだ餅</li>
            </ul></div>
            <div class="summary-card"><h3>🐷 山形 - 豚排 & 名物</h3><ul>
                <li><strong>Hirata Bokujo Tonkatsu（Day 2）</strong>平田牧場三元豚，厚切炸豬排，外酥內嫩，山形縣品牌豬！</li>
                <li><strong>山菜蕎麥麵（Day 2 山頂）</strong>蔵王地藏山頂小屋，-15°C 吹風吃最暖！</li>
                <li><strong>山形牛</strong>日本四大和牛之一，與神戶牛齊名，有機會必點！</li>
            </ul></div>
            <div class="summary-card"><h3>🦪 松島 - 海鮮</h3><ul>
                <li><strong>松島牡蠣（Day 3）</strong>現烤牡蠣、牡蠣丼、牡蠣フライ，松島灣畜養，肥美鮮甜</li>
                <li><strong>推薦餐廳</strong>さんとり茶屋、海岸沿い松島観光協会推薦店</li>
                <li><strong>松島土產</strong>紅葉饅頭、笹かまぼこ（讚岐蒲鉾）</li>
            </ul></div>
            <div class="summary-card"><h3>🥩 東京 - 和牛 & 漢堡排</h3><ul>
                <li><strong>Misoji by Yoroniku（Day 6）</strong>OMO3 館內，Yoroniku 系列，山形和牛燒肉，入口即化 ⭐⭐ 必須提前1週以上預約</li>
                <li><strong>極味屋 Kiwamiya（Day 7）</strong>日本人氣漢堡排名店，黑毛和牛100%，特上ハンバーグ超推薦！東京赤坂附近</li>
            </ul></div>
            <div class="summary-card"><h3>🛍️ 輕井澤 必買清單（Day 6）</h3><ul>
                <li><strong>DESCENTE ⭐</strong>水澤羽絨（MIZUSAWA DOWN），防水輕量，台灣貴30%以上</li>
                <li><strong>Arc'teryx</strong>機能外套 Outlet 折扣，通常6-7折</li>
                <li><strong>精品</strong>PRADA · GUCCI · COACH · BURBERRY，約3-6折</li>
                <li><strong>廚具</strong>LE CREUSET 鑄鐵鍋、ZWILLING 雙人刀具</li>
                <li><strong>在地伴手禮</strong>Sawaya（沢屋）輕井澤果醬50種，¥700起</li>
            </ul></div>
            <div class="summary-card"><h3>🗼 東京 購物推薦（Day 7）</h3><ul>
                <li><strong>表參道</strong>高端品牌旗艦店，CHANEL・LOUIS VUITTON・Hermès</li>
                <li><strong>竹下通り（原宿）</strong>原宿藥妝、潮流小店</li>
                <li><strong>澀谷 SCRAMBLE SQUARE</strong>頂樓展望台 + 購物</li>
                <li><strong>東急 PLAZA 表參道 原宿</strong>日系品牌百貨</li>
                <li><strong>藥妝</strong>マツキヨ・ドン・キホーテ，護膚品、藥品、零食</li>
            </ul></div>
        </div>'''))

# ─── Slide 12: 景點冷知識 ───
slides.append(('slide-12','#1d2671','#c33764', '''        <div class="day-header">
            <div><h2 class="day-title">🧊 景點冷知識</h2><p class="day-subtitle">好玩又漲知識的旅遊小百科</p></div>
        </div>
        <div class="summary-grid" style="margin-top:20px;">
            <div class="summary-card"><h3>❄️ 蔵王樹冰 Snow Monsters</h3><ul>
                <li><strong>形成機制</strong>冷濕氣（-15°C）遇上 Aomori fir 冷杉，雲霧附著結冰層層堆積，需數週才能長成「雪怪物」形態</li>
                <li><strong>最佳鑑賞期</strong>1月下旬～3月中旬。3月1日正是黃金期！</li>
                <li><strong>海拔</strong>地藏山頂站 1,661m，冬季可達 -15°C，千萬穿好保暖</li>
                <li><strong>纜車時間</strong>山麓線 8:30-17:00，山頂線 8:45-16:45</li>
                <li><strong>冷知識</strong>每年樹冰大小和形狀都不同，取決於當年降雪量和溫度，沒有完全一樣的 Snow Monster！</li>
            </ul></div>
            <div class="summary-card"><h3>🌊 松島灣（日本三景）</h3><ul>
                <li><strong>地位</strong>與宮島、天橋立並列「日本三景」，約260座島嶼</li>
                <li><strong>文學冷知識</strong>俳聖松尾芭蕉造訪後感動到「失語」，反而沒有留下俳句</li>
                <li><strong>311奇蹟</strong>3.11海嘯時，島嶼群如天然防波堤，大幅減輕沿岸受災</li>
                <li><strong>牡蠣</strong>松島灣因潮汐和養分豐富，牡蠣比廣島牡蠣更肥、更甜</li>
            </ul></div>
            <div class="summary-card"><h3>⛩️ 瑠鳳殿 & 仙台城跡</h3><ul>
                <li><strong>瑠鳳殿（1637）</strong>伊達政宗靈廟，二戰燒毀後1979年重建，桃山建築金箔絢爛</li>
                <li><strong>仙台城（1601）</strong>政宗刻意不建天守閣，避免成攻擊目標（超聰明！）</li>
                <li><strong>必拍</strong>伊達政宗騎馬像，天晴時可遙望太平洋</li>
                <li><strong>伊達政宗</strong>「獨眼龍」，江戶時代東北最強大名，若無幕府制衡可能一統天下</li>
            </ul></div>
            <div class="summary-card"><h3>⛷️ 磐梯山スキー場</h3><ul>
                <li><strong>雪質</strong>福島縣裏磐梯，東北內陸乾燥粉雪，品質媲美北海道</li>
                <li><strong>磐梯山</strong>活火山，1888年曾大噴發，形成五色沼、桧原湖等神秘湖沼群</li>
                <li><strong>星野溫泉</strong>磐梯山温泉，含碳酸氫鈉，泡後皮膚滑嫩，俗稱「美肌の湯」</li>
                <li><strong>五色沼</strong>火山礦物質（硫・鐵・鋁）使湖水呈現翠・青・赤・黃不同色彩</li>
            </ul></div>
            <div class="summary-card"><h3>🥩 平田牧場 & 山形縣畜牧</h3><ul>
                <li><strong>三元豚</strong>三品種豬交配，肉質細緻、油花均勻，低膽固醇高鮮甜</li>
                <li><strong>山形牛</strong>日本四大和牛（松阪・神戶・米澤・近江），山形米澤牛最頂級</li>
                <li><strong>山形地力</strong>盆地地形、溫差大，農產品品質超高（如山形さくらんぼ櫻桃）</li>
            </ul></div>
            <div class="summary-card"><h3>⚾ WBC 熱身賽 台日台捷</h3><ul>
                <li><strong>球場</strong>日本場館，正式棒球殿堂級賽事，氣氛超級热烈</li>
                <li><strong>台灣加油文化</strong>帶台灣旗、中華隊球衣去，和日本球迷互動！</li>
                <li><strong>仙台 vs 東京</strong>兩場在不同城市，高鐵移動剛好配合行程</li>
                <li><strong>冷知識</strong>Rakuten Eagles 樂天鷹（仙台主場），球迷文化超熱情</li>
            </ul></div>
            <div class="summary-card"><h3>🛍️ 輕井澤冷知識</h3><ul>
                <li><strong>歷史</strong>明治時代外國傳教士發現的避暑勝地，日本皇室度假地</li>
                <li><strong>夏季地價</strong>輕井澤夏季地價比東京市中心還貴！</li>
                <li><strong>DESCENTE 水澤羽絨</strong>日本自行研發，防水 DWR、羽絨填充、超輕量，是日本機能外套天花板</li>
                <li><strong>Prince Shopping Plaza</strong>緊鄰新幹線軽井沢駅，步行3分鐘，240家店鋪</li>
            </ul></div>
            <div class="summary-card"><h3>🏨 星野リゾート & OMO3</h3><ul>
                <li><strong>星野集團</strong>日本最頂級度假村品牌，星野磐梯山以溫泉＋自然聞名</li>
                <li><strong>OMO3 赤坂</strong>星野旗下城市飯店，設計感強，地鐵赤坂站徒步1分</li>
                <li><strong>Misoji by Yoroniku</strong>Yoroniku（万惚く）六本木頂級燒肉 OMO3 分店，「Misoji」=三十，象徵精選30道</li>
                <li><strong>極味屋 Kiwamiya</strong>福岡發跡，100%黑毛和牛漢堡排，現點現做，特上ハンバーグ爆漿！</li>
            </ul></div>
        </div>'''))

# Build HTML
total = len(slides)
dots_html = '\n    '.join(f'<div class="dot" onclick="goTo({i})"></div>' for i in range(total))
slides_html = ''
for sid, bg1, bg2, content in slides:
    slides_html += f'    <section class="slide" id="{sid}" style="--bg-start: {bg1}; --bg-end: {bg2};">\n{content}\n    </section>\n'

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
    <button class="nav-btn" id="prevBtn">&#8249;</button>
    <button class="nav-btn" id="nextBtn">&#8250;</button>
    <div class="dot-nav">
    {dots_html}
    </div>
    <span class="slide-counter" id="slideCounter">1 / {total}</span>
    <div class="slides">
{slides_html}    </div>
</div>
<script>
let cur = 0;
const slides = document.querySelectorAll('.slide');
const dots = document.querySelectorAll('.dot');
const counter = document.getElementById('slideCounter');
function goTo(n) {{
  cur = Math.max(0, Math.min(n, slides.length - 1));
  document.querySelector('.slides').style.transform = `translateX(-${{cur * 100}}vw)`;
  dots.forEach((d,i) => d.classList.toggle('active', i === cur));
  counter.textContent = `${{cur + 1}} / ${{slides.length}}`;
}}
document.getElementById('prevBtn').onclick = () => goTo(cur - 1);
document.getElementById('nextBtn').onclick = () => goTo(cur + 1);
dots.forEach((d,i) => d.onclick = () => goTo(i));
document.addEventListener('keydown', e => {{
  if (e.key === 'ArrowRight') goTo(cur + 1);
  if (e.key === 'ArrowLeft') goTo(cur - 1);
}});
goTo(0);
</script>
</body>
</html>'''

with open(r'd:\Sendai\japan_trip_presentation.html', 'w', encoding='utf-8') as f:
    f.write(html)

kb = len(html) / 1024
print(f'Done! {kb:.1f} KB, {total} slides')
