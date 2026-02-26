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
.dot-nav { position:fixed; bottom:55px; left:50%; transform:translateX(-50%); display:flex; gap:8px; flex-wrap:wrap; justify-content:center; max-width:90vw; }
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
.masamune-banner { background:rgba(255,255,255,0.15); border-radius:16px; padding:20px;
  margin-bottom:20px; backdrop-filter:blur(10px); border-left:4px solid #ffd700; }
.masamune-banner h3 { font-size:1.2rem; font-weight:900; color:#ffd700; margin-bottom:8px; }
.masamune-banner p { font-size:0.9rem; line-height:1.7; opacity:0.95; }
.timeline-badge { display:inline-block; background:#ffd700; color:#000; font-size:0.75rem;
  font-weight:700; padding:2px 8px; border-radius:20px; margin-left:8px; vertical-align:middle; }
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

# Slide 0
slides.append(('slide-0','#0f0c29','#302b63', '''        <div class="cover-slide">
            <h1>🇯🇵 日本東北 + 東京之旅</h1>
            <p class="subtitle">2026年 2月28日 – 3月8日 ✈️</p>
            <div class="trip-facts">
                <div class="fact-card"><span class="fact-number">9</span><span class="fact-label">天 8 夜</span></div>
                <div class="fact-card"><span class="fact-number">2</span><span class="fact-label">場棒球賽</span></div>
                <div class="fact-card"><span class="fact-number">2</span><span class="fact-label">天滑雪</span></div>
                <div class="fact-card"><span class="fact-number">1</span><span class="fact-label">藏王雪地健行</span></div>
            </div>
        </div>'''))

# Slide 1
d1 = '\n'.join([
    ti('10:15-14:25','✈️','長榮 BR118 桃園 TPE → 仙台 SDJ','抵達仙台機場，領取行李'),
    ti('15:08-15:33','🚆','仙台機場線 → 仙台車站','(備案 15:26-15:53)'),
    ti('下午','🏨','Check-in Hotel Metropolitan Sendai East','仙台車站東口，交通極便！'),
    ti('傍晚/晚餐','🥩','市區逛街，晚餐隨意','註：洗衣準備3/2帶去用使用。免去排善治郎，先拍照走走。'),
])
slides.append(('slide-1','#1a1a2e','#16213e',
    '''        <div class="day-header"><div class="day-number"><span class="day">1</span><span class="weekday">2/28 六</span></div>
            <div><h2 class="day-title">Day 1 - 抵達仙台 🛬</h2>
            <p class="day-subtitle">桃園 TPE → 仙台 SDJ</p></div></div>
        <div class="timeline">''' + d1 + '\n        </div>\n' +
    hotel('Hotel Metropolitan Sendai East (仙台東大都會飯店)')))

# Slide 2
d2 = '\n'.join([
    ti('07:14-08:41','🚄','JR仙山線 仙台站 → 山形站','(備案：若來不及搭 07:35-08:42 巴士由仙台站西口至山形站)'),
    ti('09:00-09:08','🚄','JR新幹線 山形站 → 上山溫泉站','短短8分鐘極速抵達'),
    ti('09:15-09:55','🚐','接駁車 上山溫泉觀光案內所 → 藏王 Liza World',''),
    ti('10:00-12:30','❄️','藏王 Liza World 雪地健行','10:00 於餐廳入口左側集合與嚮導會合，享受絕美的雪鞋探險！'),
    ti('12:30-12:40','🍽️','Liza World 餐廳休息','短暫停留後準備搭車'),
    ti('12:40-13:20','🚐','接駁車 藏王 Liza World → JR上山溫泉站前',''),
    ti('13:34-13:44','🚄','JR新幹線 上山溫泉站 → 山形站',''),
    ti('14:00','🍱','📍 平田牧場 (Hirata Bokujo Tonkatsu)','午餐享用頂級三元豚炸豬排！'),
    ti('14:31-15:41','🚌','巴士 山形站西口 → 仙台車站','(備案: 14:40 或 15:01 班次)'),
])
slides.append(('slide-2','#667eea','#764ba2',
    '''        <div class="day-header"><div class="day-number"><span class="day">2</span><span class="weekday">3/1 日</span></div>
            <div><h2 class="day-title">Day 2 - 藏王雪地健行 ⛄</h2>
            <p class="day-subtitle">山形 → 上山溫泉 → 藏王 Liza World → 平田牧場</p></div></div>
        <div class="timeline">''' + d2 + '\n        </div>\n' +
    hotel('Hotel Metropolitan Sendai East (仙台東大都會飯店)')))

# Slide 3
d3 = '\n'.join([
    ti('早上','🎒','Check-out 寄放行李','準備歷史文化巡禮'),
    ti('08:50/09:30','🥐','早餐時光','🚌 08:50 左右仙台站前搭公車(るーぷる仙台)；或 09:30 至 HEY 吃早餐'),
    ti('10:00-11:30','⛩️','瑞鳳殿 (Zuihōden)','伊達政宗靈廟。感受「獨眼龍」政宗公華麗的桃山建築美學！'),
    ti('11:30-13:00','🏯','仙台城跡 (青葉城跡)','搭巡迴巴士前往。與政宗騎馬銅像合照，遙想他當年俯瞰仙臺平原的霸氣。'),
    ti('14:25-15:05','🚄','JR新幹線 仙台站 → 郡山站','揮別仙台，前往福島'),
    ti('15:25-16:40','🚌','接駁巴士 郡山站(西口) → 星野磐梯山溫泉酒店',''),
    ti('17:00','🏨','Check-in 星野磐梯山溫泉酒店','抵達飯店，準備泡「美肌之湯」！'),
])
slides.append(('slide-3','#00c6fb','#005bea',
    '''        <div class="day-header"><div class="day-number"><span class="day">3</span><span class="weekday">3/2 一</span></div>
            <div><h2 class="day-title">Day 3 - 仙台歷史巡禮 & 前進磐梯山</h2>
            <p class="day-subtitle">瑞鳳殿 (政宗公靈廟) → 仙台城跡大將軍風範 → 星野飯店</p></div></div>
        <div class="timeline">''' + d3 + '\n        </div>\n' +
    hotel('星野磐梯山溫泉酒店 (Hoshino Resorts Bandaisan Onsen)')))

# Slide 4
d4 = '\n'.join([
    ti('早上','🍳','星野早餐','(需預約 6:30 AM - 7:15 AM 或 7:45 AM - 8:30 AM) 可考慮更換成午餐餐盒'),
    ti('全天','⛷️','磐梯山滑雪 Day 1！','享受東北優質乾燥粉雪天堂，挑戰精彩雪道'),
    ti('下午/晚上','♨️','滑雪後泡湯 + 晚餐',''),
])
slides.append(('slide-4','#f7971e','#ffd200',
    '''        <div class="day-header"><div class="day-number"><span class="day">4</span><span class="weekday">3/3 二</span></div>
            <div><h2 class="day-title">Day 4 - 磐梯山 滑雪 Day 1 ⛷️</h2>
            <p class="day-subtitle">磐梯山スキー場</p></div></div>
        <div class="timeline">''' + d4 + '\n        </div>\n' +
    hotel('星野磐梯山溫泉酒店')))

# Slide 5
d5 = '\n'.join([
    ti('全天','⛷️','磐梯山滑雪 Day 2！','繼續滑雪，盡情奔馳山林間'),
    ti('晚上','♨️','最後一晚星野溫泉','好好放鬆全身肌肉'),
])
slides.append(('slide-5','#11998e','#38ef7d',
    '''        <div class="day-header"><div class="day-number"><span class="day">5</span><span class="weekday">3/4 三</span></div>
            <div><h2 class="day-title">Day 5 - 磐梯山 滑雪 Day 2 ⛷️</h2>
            <p class="day-subtitle">繼續享受粉雪天堂</p></div></div>
        <div class="timeline">''' + d5 + '\n        </div>\n' +
    hotel('星野磐梯山溫泉酒店')))

# Slide 6
d6 = '\n'.join([
    ti('早上','🍳','最後14:00退房','享用早餐，悠閒整理'),
    ti('10:45-12:00','🚌','接駁巴士 星野磐梯山 → 郡山站(西口)',''),
    ti('12:30-13:23','🚄','JR新幹線 郡山站 → 大宮站',''),
    ti('13:29-14:15','🚄','JR新幹線 大宮站 → 輕井澤','(備案: 12:30-13:48 郡山直達東京車站，不進輕井澤)'),
    ti('下午','🛍️','逛街：Karuizawa Prince Shopping Plaza','展開極致血拼！'),
    ti('18:09-19:12','🚄','JR新幹線 輕井澤 → 東京車站','準備回到大都會'),
    ti('19:30','🏨','Check-in OMO3 Tokyo Akasaka by Hoshino Resorts','星野都會觀光概念飯店'),
    ti('20:15','🥩','晚餐：Misuzi by Yoroniku 燒肉','OMO3 館內名店！必吃極品山形和牛 (務必準時)'),
])
slides.append(('slide-6','#f857a6','#ff5858',
    '''        <div class="day-header"><div class="day-number"><span class="day">6</span><span class="weekday">3/5 四</span></div>
            <div><h2 class="day-title">Day 6 - 輕井澤逛街 & 東京赤坂和牛 🛍️</h2>
            <p class="day-subtitle">磐梯山 → 輕井澤 → 東京赤坂</p></div></div>
        <div class="timeline">''' + d6 + '\n        </div>\n' +
    hotel('OMO3 Tokyo Akasaka by Hoshino Resorts')))

# Slide 7
d7 = '\n'.join([
    ti('11:00','🍔','排隊：極味屋 (Kiwamiya)','11:00 開門前去排！超人氣100%黑毛和牛手工漢堡排'),
    ti('下午','🏙️','東京自由活動','原宿、表參道、或市區逛街'),
    ti('17:00','🏟️','抵達賽場 (17:00 開賣入場)','不可帶瓶裝/玻璃罐飲料(超過1公升)進場'),
    ti('18:00','⚾','WBC熱身賽：台灣 vs 日本！','台日對決，熱血應援！🔥 放聲吶喊！'),
])
slides.append(('slide-7','#4facfe','#00f2fe',
    '''        <div class="day-header"><div class="day-number"><span class="day">7</span><span class="weekday">3/6 五</span></div>
            <div><h2 class="day-title">Day 7 - 極味屋 + 台日棒球大戰 ⚾</h2>
            <p class="day-subtitle">日台熱戰 應援日</p></div></div>
        <div class="timeline">''' + d7 + '\n        </div>\n' +
    hotel('OMO3 Tokyo Akasaka by Hoshino Resorts')))

# Slide 8
d8 = '\n'.join([
    ti('早上','🎒','自由觀光購物 + Check-out寄行李','把握東京的時間！'),
    ti('中午','⚾','WBC熱身賽：台灣 vs 捷克','連續兩天進場力挺中華隊！'),
    ti('16:20-17:51','🚄','JR新幹線 東京站 → 仙台站','回到旅程起點 (はやぶさ 新幹線)'),
    ti('傍晚','🏨','Check-in Hotel Metropolitan Sendai East',''),
    ti('20:00','🍖','晚餐：閣 (Kaku) 牛舌','超人氣牛舌名店！用極致炭烤牛舌為旅程慶功！'),
])
slides.append(('slide-8','#f093fb','#f5576c',
    '''        <div class="day-header"><div class="day-number"><span class="day">8</span><span class="weekday">3/7 六</span></div>
            <div><h2 class="day-title">Day 8 - 台捷大戰 & 仙台牛舌閣慶功 ⚾🍖</h2>
            <p class="day-subtitle">東京台捷戰 → 回歸仙台 → 牛舌「閣」</p></div></div>
        <div class="timeline">''' + d8 + '\n        </div>\n' +
    hotel('Hotel Metropolitan Sendai East (仙台東大都會飯店)')))

# Slide 9
d9 = '\n'.join([
    ti('早上','🛍️','自由活動、買東西','最後補齊伴手禮 + 退房'),
    ti('13:10-13:37','🚆','仙台機場線：仙台站 → 仙台機場',''),
    ti('16:15-19:30','✈️','長榮 BR117：仙台 SDJ → 桃園 TPE','平安歸國！'),
])
slides.append(('slide-9','#a18cd1','#fbc2eb',
    '''        <div class="day-header"><div class="day-number"><span class="day">9</span><span class="weekday">3/8 日</span></div>
            <div><h2 class="day-title">Day 9 - 滿載而歸 ✈️</h2>
            <p class="day-subtitle">仙台 SDJ → 桃園 TPE</p></div></div>
        <div class="timeline">''' + d9 + '\n        </div>'))

# Slide 10: 伊達政宗生平與景點連結
slides.append(('slide-10','#2d1b69','#11998e', '''        <div class="day-header">
            <div><h2 class="day-title">⚔️ 伊達政宗 — 戰國獨眼龍與仙台藩祖</h2>
            <p class="day-subtitle">造就今日仙台市繁榮的關鍵歷史人物 (1567-1636)</p></div>
        </div>
        <div class="masamune-banner">
            <h3>🐉 誰是伊達政宗？</h3>
            <p>1567年出生，幼年因天花失去右眼，得名「獨眼龍」。22歲便統一奧羽(東北)大半！
            雖野心勃勃，但因出生稍晚錯過與信長、秀吉同期爭雄的時機。<br>
            最終他選擇臣服於德川幕府，將稱霸天下的野心轉化為領地建設。他建立仙台藩，開拓城下町、推廣貿易，奠定了今日仙台成為東北第一大城的基石。</p>
        </div>
        <div class="summary-grid">
            <div class="summary-card"><h3>🏯 景點連結 — Day 3 巡禮</h3><ul>
                <li><strong>瑞鳳殿 (Day 3 上午)</strong>：政宗1636年逝世後，次子忠宗於隔年建造的華麗靈室。建築採用金漆與絢爛雕刻，展現政宗獨特華麗的美學 (伊達者 だてもの)。</li>
                <li><strong>仙台城跡 / 青葉城 (Day 3 中午)</strong>：1601年政宗所建的居城。為防德川家猜忌，刻意拒絕建造天守閣。如今山上的「政宗騎馬像」是仙台最著名的象徵，他依然在這裡俯視著整個市區。</li>
            </ul></div>
            <div class="summary-card"><h3>💡 關於政宗的傳奇小知識</h3><ul>
                <li><strong>死裝甲覲見</strong>：曾因遲遲不臣服豐臣秀吉惹來殺機，他竟穿著象徵赴死的「死裝甲」(全白裝束) 登城覲見，以絕大的膽識與氣場撿回一命。</li>
                <li><strong>「伊達者 (Datemono)」</strong>：政宗部隊的軍裝極具設計感，本人也喜好華服。日文中「伊達者」便成了「穿著華麗、愛耍帥、具美學品味之人」的代名詞。</li>
                <li><strong>美食家與外交官</strong>：他發明了著名的「仙台味噌」作為軍糧保存；同時早在1613年就派遣「支倉常長」率團橫渡太平洋、大西洋到達歐洲(慶長遣歐使節)，極具世界觀！</li>
                <li><strong>名言</strong>：「仁義過頭變軟弱，禮節過頭成諂媚。」("仁に過ぐれば弱くなる。礼に過ぐれば諂いとなる。") 展現了冷酷與現實的生存哲學。</li>
            </ul></div>
        </div>'''))

# Slide 11: 行程總覽
slides.append(('slide-11','#2c3e50','#4ca1af', '''        <div class="day-header">
            <div><h2 class="day-title">📋 行程總覽</h2><p class="day-subtitle">9天8夜 • 東北 + 東京精華路線</p></div>
        </div>
        <div class="overview-grid">
            <div class="overview-card"><h3>🗓️ 每日行程</h3><ul>
                <li>Day 1 (2/28 六)：抵達仙台 · 仙台市區逛逛</li>
                <li>Day 2 (3/1 日)：藏王雪地健行 ⛄ · 平田牧場炸豬排</li>
                <li>Day 3 (3/2 一)：仙台歷史巡禮 → 磐梯山</li>
                <li>Day 4 (3/3 二)：磐梯山滑雪 Day 1 ⛷️</li>
                <li>Day 5 (3/4 三)：磐梯山滑雪 Day 2 ⛷️</li>
                <li>Day 6 (3/5 四)：輕井澤逛街 → 東京赤坂和牛</li>
                <li>Day 7 (3/6 五)：極味屋 + 台灣 vs 日本 ⚾</li>
                <li>Day 8 (3/7 六)：台灣 vs 捷克 → 仙台 → 牛舌「閣」🍖</li>
                <li>Day 9 (3/8 日)：返台</li>
            </ul></div>
            <div class="overview-card"><h3>🏨 住宿安排</h3><ul>
                <li>2/28 - 3/1：Hotel Metropolitan Sendai East（2晚）</li>
                <li>3/2 - 3/4：星野磐梯山溫泉酒店（3晚）</li>
                <li>3/5 - 3/6：OMO3 Tokyo Akasaka（2晚）</li>
                <li>3/7：Hotel Metropolitan Sendai East（1晚）</li>
            </ul></div>
            <div class="overview-card"><h3>🍽️ 餐廳預約清單</h3><ul>
                <li>✅ 平田牧場 (山形豚排)</li>
                <li>✅ Misoji by Yoroniku (東京和牛) ★★ 必須預約，千萬別遲到</li>
                <li>✅ 極味屋 Kiwamiya (東京漢堡排) ★ 提早排隊</li>
                <li>✅ 牛舌閣 (仙台牛舌) ★ 建議預約</li>
            </ul></div>
            <div class="overview-card"><h3>⚠️ 注意事項</h3><ul>
                <li>請確認 TPE-SDJ 班機實際時刻</li>
                <li>星野磐梯山 → 郡山接駁巴士需預約</li>
                <li>藏王氣候有時會變，請注意嚮導資訊</li>
                <li>棒球賽票務請提前確認入場方式與攜帶物規定</li>
            </ul></div>
        </div>'''))

# Slide 12: 美食 & 購物推薦
slides.append(('slide-12','#134e5e','#71b280', '''        <div class="day-header">
            <div><h2 class="day-title">🍽️ 美食 & 購物推薦</h2><p class="day-subtitle">各地精選必吃必買</p></div>
        </div>
        <div class="summary-grid" style="margin-top:20px;">
            <div class="summary-card"><h3>🥩 仙台 - 必吃美食（Day 1 & Day 8）</h3><ul>
                <li><strong>善治郎（Day 1）</strong>仙台知名牛舌老店，炭火慢烤厚切牛舌，麥飯+牛尾湯，Q彈鮮甜</li>
                <li><strong>牛舌閣（Day 8）</strong>仙台人氣牛舌名店，旅程最後一頓大滿足！</li>
                <li><strong>毛豆泥 (ずんだ)</strong> 枝豆（毛豆）搗碎加糖，仙台代表甜點，ずんだ茶寮 (Zunda Saryo) 毛豆奶昔必喝</li>
                <li><strong>魚板 (笹かまぼこ)</strong> 烤魚板，形狀像竹葉，鮮甜無比，仙台車站就買得到</li>
                <li><strong>伴手禮</strong>牛たん生ソーセージ（真空）、萩の月、ずんだ餅、笹かまぼこ</li>
            </ul></div>
            <div class="summary-card"><h3>🐷 山形 - 必吃美食（Day 2）</h3><ul>
                <li><strong>Hirata Bokujo Tonkatsu</strong>平田牧場三元豚，厚切炸豬排外酥內嫩！山形縣品牌豬肉</li>
                <li><strong>山形牛</strong>四大和牛之一，油脂適中細嫩，米澤牛最頂級</li>
                <li><strong>山菜蕎麥麵 (山頂小屋)</strong> 藏王雪地裡吃上一碗熱呼呼的蕎麥麵，超級暖心！</li>
                <li><strong>蒟蒻丸子 (玉こんにゃく)</strong> 山形名物，煮到入味的圓形蒟蒻，冷天吃特別棒</li>
            </ul></div>
            <div class="summary-card"><h3>🥩 東京美食與和牛（Day 6 & Day 7）</h3><ul>
                <li><strong>Misoji by Yoroniku（Day 6 赤坂）</strong>OMO3 館內，山形和牛燒肉，Yoroniku 系列精選，入口即化 ⭐⭐ 必須提前1週預約</li>
                <li><strong>極味屋 Kiwamiya（Day 7）</strong>黑毛和牛100%漢堡排，特上ハンバーグ爆漿外酥，東京近赤坂</li>
                <li><strong>阿夫利 AFURI (拉麵)</strong> 必吃柚子鹽拉麵，清爽解膩，原宿等處有分店</li>
                <li><strong>麵創房 無敵家 (拉麵)</strong> 池袋超人氣豚骨拉麵，肉厚湯濃，排隊名店</li>
                <li><strong>根室花丸 (迴轉壽司)</strong> 來自北海道的超高平價迴轉壽司，銀座/丸之內皆有分店，新鮮度爆表！</li>
            </ul></div>
            <div class="summary-card"><h3>🛍️ 輕井澤必買（Day 6）</h3><ul>
                <li><strong>DESCENTE ⭐ 水澤羽絨</strong>MIZUSAWA DOWN，防水輕量，台灣貴30%+</li>
                <li><strong>Arc'teryx</strong>機能外套 Outlet 折扣，通常6-7折</li>
                <li><strong>精品</strong>PRADA・GUCCI・COACH・BURBERRY，約3-6折</li>
                <li><strong>廚具</strong>LE CREUSET・ZWILLING 雙人刀具</li>
                <li><strong>在地伴手禮</strong>Sawaya（沢屋）輕井澤果醬，50種以上口味</li>
            </ul></div>
            <div class="summary-card"><h3>🗼 東京購物（Day 7）</h3><ul>
                <li><strong>表參道</strong>CHANEL・LV・Hermès 旗艦店</li>
                <li><strong>原宿 竹下通り</strong>原宿潮流・藥妝</li>
                <li><strong>澀谷 SCRAMBLE SQUARE</strong>展望台 + 百貨</li>
                <li><strong>藥妝</strong>マツキヨ・ドン・キホーテ，護膚・零食・OTC藥</li>
            </ul></div>
            <div class="summary-card"><h3>🌲 磐梯山・仙台冷知識（Day 3-5）</h3><ul>
                <li><strong>磐梯山溫泉</strong>含碳酸氫鈉，泡後皮膚滑嫩，稱「美肌の湯」</li>
                <li><strong>裏磐梯形成</strong>1888年磐梯山大噴發，形成五色沼・桧原湖等神秘湖沼群</li>
                <li><strong>仙台味噌</strong>伊達政宗推廣，東北代表口味，軍中糧食演變而來</li>
            </ul></div>
        </div>'''))

# Slide 13: 景點冷知識
slides.append(('slide-13','#1d2671','#c33764', '''        <div class="day-header">
            <div><h2 class="day-title">🧊 景點冷知識</h2><p class="day-subtitle">好玩又漲知識的旅遊小百科</p></div>
        </div>
        <div class="summary-grid" style="margin-top:20px;">
            <div class="summary-card"><h3>❄️ 藏王雪地健行</h3><ul>
                <li><strong>特殊體驗</strong>穿著寬大的雪鞋踏入深雪中，享受平時無法步行的銀白森林祕境。</li>
                <li><strong>保暖注意</strong>雖然活動會讓人發熱，但山上氣溫仍低，需多層次洋蔥式穿法，且要帶防風層、毛帽和墨鏡。</li>
            </ul></div>
            <div class="summary-card"><h3>⛷️ 磐梯山スキー場</h3><ul>
                <li><strong>雪質</strong>福島縣裏磐梯，東北內陸乾燥粉雪，品質媲美北海道！</li>
                <li><strong>地形</strong>火山地形多變，初中上級道全備</li>
                <li><strong>配套</strong>星野磐梯山溫泉就在旁邊，滑完直接泡湯最爽</li>
                <li><strong>五色沼</strong>磐梯山1888年噴發後，礦物質溶入水中導致光散射，形成翠・青・赤・黃多色湖景</li>
            </ul></div>
            <div class="summary-card"><h3>🛍️ 輕井澤冷知識</h3><ul>
                <li><strong>歷史</strong>明治時代外國傳教士發現的避暑聖地，後成日本皇室度假聚集地</li>
                <li><strong>地價驚人</strong>輕井澤夏季地價比東京市中心還貴！</li>
                <li><strong>DESCENTE</strong>水澤羽絨防水輕量，是日本機能羽絨外套的天花板，輕井澤買最划算</li>
                <li><strong>Prince Shopping Plaza</strong>緊鄰新幹線輕井澤駅步行3分，約240家品牌</li>
            </ul></div>
            <div class="summary-card"><h3>⚾ 東京巨蛋 (Tokyo Dome)</h3><ul>
                <li><strong>稱號：</strong>「BIG EGG」，日本第一座巨蛋球場，啟用於1988年</li>
                <li><strong>容納人數：</strong>棒球賽時可容納約 43,500 人</li>
                <li><strong>充氣式屋頂：</strong>屋頂是利用充氣原理支撐的！因此進出場時會感受到明顯風壓</li>
                <li><strong>演唱會聖地：</strong>對日本歌手來說，能在東京巨蛋開唱是最高榮譽指標！</li>
            </ul></div>
            <div class="summary-card"><h3>⚾ WBC 熱身賽台日台捷</h3><ul>
                <li><strong>Day 7 台灣 vs 日本</strong>在地熱血！對上地主日本，氣氛超沸騰！</li>
                <li><strong>Day 8 台灣 vs 捷克</strong>連兩天棒球，為中華隊連續應援挑戰！</li>
                <li><strong>觀戰秘技</strong>帶台灣旗、穿中華隊球衣，和日本球迷互動超友善</li>
                <li><strong>WBC特色</strong>世界棒球經典賽，賽制嚴謹，小組賽每場都是生死鬥</li>
            </ul></div>
            <div class="summary-card"><h3>⛩️ 瑞鳳殿 & 仙台城跡（Day 3）</h3><ul>
                <li><strong>瑞鳳殿（1637）</strong>政宗逝世後次子忠宗建造，戰後重建，桃山建築金箔絢爛</li>
                <li><strong>仙台城（1601）</strong>政宗刻意不建天守閣，避免成攻擊目標（超有智慧！）</li>
                <li><strong>必拍</strong>騎馬銅像，仙台最代表地標，天晴時可遠眺太平洋</li>
                <li><strong>青葉山含義</strong>因山上青葉繁茂而得名「青葉城」，春天櫻花盛開絕美</li>
            </ul></div>
        </div>'''))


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

print('Success: Generated japan_trip_presentation.html with revised itinerary.')
