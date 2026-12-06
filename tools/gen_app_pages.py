#!/usr/bin/env python3
"""ほかのアプリの紹介ページ（英語・日本語）を作る。usage: gen.py <site dir>"""
import html, os, shutil, sys
from PIL import Image

SITE = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
WATCH_SHOTS = '/Users/user/CAPTIVES-OF-THE-MAZE-Watch/appstore/screenshots'
BASE = 'https://toramaru-yasumi.github.io'
CSS_V = 2

APPS = [
  {
    'slug': 'captives-of-the-maze-watch', 'id': '6820051219', 'icon': 'captives-watch',
    'theme': 'watch', 'shot_kind': 'watch',
    'shots': {
      'ja': [f'{WATCH_SHOTS}/ja/{f}' for f in ['1_battle.png', '2_explore.png', '3_chest.png', '4_party.png', '5_map.png']],
      'en': [f'{WATCH_SHOTS}/en/{f}' for f in ['1_battle.png', '2_explore.png', '3_battle2.png', '4_party.png', '5_map.png']],
    },
    'ja': {
      'name': '幽囚の迷宮 外伝',
      'tagline': '「幽囚の迷宮」の外伝。Apple Watch だけで動く、自動探索のダンジョンRPG',
      'note': 'Apple Watch 用',
      'lead': ['最大6人のパーティが3Dの迷宮を自分で歩き、戦い、宝箱を開けます。あなたは腕元で様子を見守り、ときどき指示を出すだけ。'],
      'features': [
        ('自動で潜る3Dダンジョン', ['一歩ずつ進む昔ながらの3D迷宮。歩いたところが地図に残ります', '地下100階のボスを倒してアミュレットを持ち帰ればクリア。その先は9999階まで続きます', '見つけたエレベーターで深い階へ一気に下りられます']),
        ('選べる2つのAI', ['簡易AI：方針（どんどん下りる／パーティのLvで決まる階でレベル上げ）と戦い方を選ぶだけ。瀕死になったら帰る、移動中に薬草を使う、などはスイッチひとつで', 'カスタマイズAI：「HPが50%以下なら撤退」「ボスの前では聞く」など、探索と戦闘の行動を条件の組み合わせで決められます。戦闘はキャラクターごとに組めます。プリセットは3つまで']),
        ('仲間を育てる', ['戦士・盗賊・僧侶・魔術師、そして侍・忍者・君主・司祭の8つの職業', '酒場で毎日訪ねてくる冒険者をスカウト。素質の高い仲間ほど大きく育ちます', 'レア敵が落とす証で上級職へ。転職しても前の職の呪文とHPの一部を引き継げます']),
        ('歩くと少し得をする', ['100歩で1ポイント。歩数交換所で回復アイテムや装備、冒険者と交換できます', 'アクティビティのリングを閉じた日はボーナスポイント', '歩かなくても遊べます']),
        ('Apple Watch のための作り', ['文字盤のコンプリケーションに、階とパーティのHPを表示します', '探索が止まったときに通知します。探索AIが指示を待っているときは、通知のボタンからそのまま答えられます', 'アプリを開いているあいだ、出来事の種類ごとに決まった振動で知らせます（設定で切れます）', '日本語・英語・スペイン語・韓国語・中国語（簡体字・繁体字）・ベトナム語に対応']),
      ],
      'closing': '課金や広告はありません。',
      'credit': 'モンスター画像：氏家まさら（素材屋『氏』）',
    },
    'en': {
      'name': 'Captives of the Maze: Watch',
      'tagline': 'A side story to “Captives of the Maze”: an auto-exploring dungeon RPG that runs entirely on Apple Watch.',
      'note': 'For Apple Watch',
      'lead': ['Your party of up to six walks a 3D maze, fights monsters and opens chests on its own. You watch from your wrist and give orders now and then.'],
      'features': [
        ('An auto-exploring 3D dungeon', ['A classic step-by-step 3D maze. Every cell you walk is drawn on your map', 'Defeat the boss on B100 and bring the amulet back to clear the game, then keep going down to B9999', 'Ride the elevators you find to reach deep floors fast']),
        ('Two ways to run your party', ['Quick AI: just pick a plan (keep diving, or level up on a floor set by your party’s level) and a battle style. Retreating near death, using herbs on the move and more are one switch each', 'Custom AI: set exploration and battle behavior with rules like “Retreat when party HP is 50% or less” or “Ask me at the boss’s door”. Battle rules are set per character. Save up to three presets']),
        ('Raise your party', ['Eight classes: Fighter, Thief, Priest, Mage, plus Samurai, Ninja, Lord and Bishop', 'Scout the adventurers who visit the tavern each day. Higher aptitude means bigger growth', 'Rare monsters drop proofs that open the advanced classes. Change classes and keep your spells and part of your HP']),
        ('Walk a little, gain a little', ['100 steps = 1 point. Trade points for healing items, gear and adventurers', 'Bonus points on days you close your Activity rings', 'You can play without walking']),
        ('Made for Apple Watch', ['Complications show your floor and party HP', 'You get notified when exploration stops. You can answer the exploration AI’s question right from the notification', 'While the app is open, the watch vibrates with a pattern for each kind of event (can be turned off in Settings)', 'Available in English, Japanese, Spanish, Korean, Simplified Chinese, Traditional Chinese and Vietnamese']),
      ],
      'closing': 'No in-app purchases. No ads.',
      'credit': 'Monster art: Masara Ujiie (Sozaiya “Uji”)',
    },
  },
  {
    'slug': 'memories-of-the-maze', 'id': '6799565823', 'icon': 'memories-of-the-maze',
    'theme': 'memories', 'shot_kind': 'phone', 'video': True,
    'shots': {l: [f'{HERE}/shots/memories-of-the-maze_{l}_{i}.jpg' for i in range(1, 6)] for l in ['ja', 'en']},
    'ja': {
      'name': '追憶の迷宮',
      'tagline': '迷宮は覚えている――冒険者の、勝利も消失も。',
      'note': 'iPhone・iPad',
      'lead': ['『追憶の迷宮』は、クラシックな3DダンジョンRPGの世界観を、手軽な自動探索とテキストログで楽しめる「放置系ハクスラRPG」です。', '常に死と隣り合わせの緊張感。蘇生の失敗による「灰」、そしてキャラクターを失う「消失（ロスト）」の恐怖。'],
      'features': [
        ('手軽で奥深い自動探索', '探索は自動で進行。忙しい時でも、放置するだけで経験値と強力な武具がザクザク集まります。迷宮は第1000階まで続きます。'),
        ('やり込み度MAXのハクスラ要素', '敵がドロップする武具には「一般」「業物」「秘宝」「伝説」のレアリティがあり、同じ武器でも付与されるステータスが異なります。最強の装備を求めるトレハン（トレジャーハンティング）が止まりません。手に入れた武具は「地上の蔵」へ安全に保管できます。'),
        ('多彩な職業と育成ビルド', '初期職の戦士・魔術師・僧侶・盗賊からスタートし、条件を満たすとギルドで司祭・侍・君主・忍者・魔剣士・英雄へ転職できます。職業レベルを極めた先には「転生」も。積み重ねた冒険が、次の生へと受け継がれます。'),
        ('緊迫の「蘇生」システム', '迷宮でHPが尽きた時、通りすがりの僧侶に祈祷を依頼できます。祈りが届かず灰となり、最悪の場合はすべてを失う「消失」へ。再祈祷のチャンスを活かし、運命を覆せるか？'),
        ('懐かしの商店と自動化機能', '冒険の準備は「ボッタクル商店」で。指定したレアリティの自動売却や、回復アイテムの自動購入＆自動使用で、ハクスラのテンポを快適にしました。'),
        ('酒場『エンキドゥ』', '地上の酒場では、主人や客がさまざまな噂を聞かせてくれます。冒険者どうしで「書き置き」を残し合うこともできます。'),
        ('選べる世界観と言語', '4つの世界観トーンで、職業名や戦闘ログの雰囲気が変わります。日本語・英語・スペイン語・韓国語・中国語（簡体）・ベトナム語に対応。'),
      ],
      'closing': 'さあ、タップして深淵なる迷宮へ踏み入ろう。',
      'credit': '',
    },
    'en': {
      'name': 'Memories of the Maze',
      'tagline': 'The Maze remembers—every victory, and every adventurer lost.',
      'note': 'iPhone and iPad',
      'lead': ['“Memories of the Maze” is an idle hack-and-slash RPG that brings the world of classic 3D dungeon RPGs to life through effortless auto-exploration and text-based combat logs.', 'Death is always one step away. Fail a resurrection and you turn to “Ashes”; in the worst case your character is “Lost.”'],
      'features': [
        ('Effortless yet deep auto-exploration', 'Exploration runs automatically. Even when you’re busy, you can gather heaps of EXP and powerful gear just by leaving it idle. The maze goes down to floor 1000.'),
        ('Hardcore hack-and-slash', 'Gear dropped by enemies comes in rarities—Common, Fine, Treasure and Legendary—and even the same weapon rolls different stats. The hunt for the best gear never stops. Keep your finds safe in the “Surface Vault.”'),
        ('Diverse classes and builds', 'Start as a Fighter, Mage, Priest or Thief. Meet the conditions and change class at the Adventurers’ Guild to Bishop, Samurai, Lord, Ninja, Spellblade or Hero. Master a class, and “Reincarnation” awaits—your adventures carry over into your next life.'),
        ('The tense “Resurrection” system', 'When your HP hits zero in the maze, you can ask a passing priest to pray for you. If the prayer fails, you turn to ashes, and in the worst case you are “Lost,” losing everything. Use your chances to pray again and overturn fate!'),
        ('Nostalgic shop and automation', 'Prepare at the “Bottakul Emporium.” Auto-sell by rarity, plus auto-buy and auto-use of recovery items, keep the hack-and-slash tempo smooth.'),
        ('Tavern Enkidu', 'At the tavern on the surface, the keeper and the guests share all kinds of rumors. Adventurers can also leave “notes” for one another.'),
        ('Choose your tone and language', 'Four world tones change the feel of class names and combat logs. Available in Japanese, English, Spanish, Korean, Chinese (Simplified) and Vietnamese.'),
      ],
      'closing': 'Now, tap to step into the abyssal maze.',
      'credit': '',
    },
  },
  {
    'slug': 'inpeider', 'id': '6800791481', 'icon': 'inpeider',
    'theme': 'inpeider', 'shot_kind': 'phone',
    'shots': {l: [f'{HERE}/shots/inpeider_{l}_{i}.jpg' for i in range(1, 6)] for l in ['ja', 'en']},
    'ja': {
      'name': 'インペイダー',
      'tagline': '隠蔽は、最先端の企業努力。',
      'note': 'iPhone・iPad',
      'lead': ['『インペイダー』は、ブラック企業の不祥事をあらゆる手段で隠蔽していく、スワイプ・タップ操作の社畜ブラックコメディ＆アクションゲームです。', 'あなたは「インペイ・コーポレーション」の危機管理部・特命係長である印平（いんぺい）となり、上司の誤爆から社長の横領まで、次々と巻き起こる絶望的なトラブルを物理的に解決（隠蔽）しなければなりません。'],
      'features': [
        ('多彩で理不尽な隠蔽アクション（全16種以上！）', ['限界シュレッダー：紙詰まりを起こしたシュレッダーを腕力で粉砕！', '衝撃波ドゲザ：怒り狂う株主総会を、床を叩き割る「土下座の衝撃波」で制圧！', '熱湯お茶出しスナイプ：突入してきた特捜部を避け、司法取引しようとする常務の顔面へ熱湯を命中させろ！', '物理クラッシュ：ネオジム磁石をこすりつけ、裏帳簿データが入ったHDDを物理破壊！', 'その他、SNS炎上の上書き、言い訳フリック、カメラ破壊など、ブラックユーモア溢れるミニゲームがあなたを待っています。']),
        ('ストーリーモード', ['1日目から5日目までの過酷な勤務を生き延びろ！', '同僚の白石、保身に走る黒川常務など、個性的なキャラクターとのチャットや会話パートで進むサスペンスストーリー。', '一日の終わりには「泊まる」か「退勤する」かの究極の選択。タイムカードには「炎上」「特捜」「逃亡」といった不穏な打刻が刻まれます。']),
        ('チャレンジモード（無限隠蔽サバイバル）', ['ライフが尽きるまで、次々と出題されるランダムなミニゲームをクリアし続けろ！', '成功するたびにゲームスピードが加速。限界まで隠蔽し続け、あなたの社畜力を証明してください。']),
      ],
      'closing': '',
      'credit': '※本作はフィクションであり、実在の人物・団体・事件（および犯罪行為）とは一切関係ありません。コンプライアンスはゲームの中だけで破りましょう。',
    },
    'en': {
      'name': 'Cover-Up Corp.',
      'tagline': '“Hiding the truth is our top priority.”',
      'note': 'iPhone and iPad',
      'lead': ['Inpeider is a hilarious dark corporate comedy action-adventure game where you erase evidence and cover up scandals using intuitive tap and swipe controls!', 'You play as Ian Page, Special Agent of the Crisis Management Department at Cover-Up Corp. Your daily job is to physically clean up hopeless corporate disasters—ranging from executive tweet leaks to full-scale embezzlement by the CEO.'],
      'features': [
        ('Over-the-top cover-up actions (16+ mini-games!)', ['Extreme Shredder: Crush paper jams in shredders with pure arm strength!', 'Shockwave Dogeza: Shatter floorboards with a powerful bow (Dogeza) to suppress furious shareholder riots!', 'Hot Tea Sniper: Bank boiling tea cups off walls to strike executives in the face before they leak secrets to prosecutors!', 'HDD Magnetic Wipe: Scrub neodymium magnets over hard drives to physically destroy secret ledger data!', 'Enjoy a wide variety of comedy mini-games, including overwriting viral scandals with pet memes, flicking corporate jargon excuses, and smashing reporter cameras!']),
        ('Story Mode', ['Survive 5 grueling workdays!', 'Experience a suspenseful narrative through internal chat and dialogues with unique characters like your colleague Shiraishi and self-preserving Vice President Kurokawa.', 'Face the ultimate choice at the end of each day: stay overnight at the office or clock out. Watch your time card get stamped with chaotic notes like “Escaped” or “Under Investigation”!']),
        ('Challenge Mode (Infinite Cover-Up)', ['Test your survival skills in endless mini-game rounds with 3 lives!', 'Game speed increases as you succeed. Cover up as much as possible and prove your ultimate corporate resilience!']),
      ],
      'closing': '',
      'credit': '*This game is a work of fiction. Any resemblance to actual persons, corporate entities, or criminal acts is purely coincidental. Please break compliance only within the game!',
    },
  },
]

UI = {
  'ja': {'features': '特徴', 'screens': '画面', 'more': '同じ制作者のアプリ', 'badge_alt': 'App Store からダウンロード', 'other': ('English', '日本語')},
  'en': {'features': 'Features', 'screens': 'Screens', 'more': 'More from N&K Factory', 'badge_alt': 'Download on the App Store', 'other': ('English', '日本語')},
}

e = html.escape


def write_images():
  os.makedirs(f'{SITE}/img/badges', exist_ok=True)
  for l in ['en', 'ja']:
    shutil.copy(f'{SITE}/captives-of-the-maze/img/app-store-badge-{l}.svg', f'{SITE}/img/badges/app-store-{l}.svg')
  sizes = {}
  for a in APPS:
    d = f'{SITE}/{a["slug"]}/img'
    os.makedirs(d, exist_ok=True)
    for l, files in a['shots'].items():
      for i, f in enumerate(files, 1):
        out = f'{d}/shot_{l}_{i}.webp'
        if not os.path.exists(f):
          sizes[(a['slug'], l, i)] = Image.open(out).size
          continue
        im = Image.open(f).convert('RGB')
        w = 416 if a['shot_kind'] == 'watch' else 480
        if im.width != w:
          im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(out, quality=84)
        sizes[(a['slug'], l, i)] = im.size
    ic = Image.open(f'{SITE}/img/apps/{a["icon"]}.webp').convert('RGB')
    ic.resize((180, 180), Image.LANCZOS).save(f'{SITE}/{a["slug"]}/apple-touch-icon.png')
    ic.resize((64, 64), Image.LANCZOS).save(f'{SITE}/{a["slug"]}/favicon.png')
  return sizes


def feature(title, body):
  if isinstance(body, list):
    inner = '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in body) + '</ul>'
  else:
    inner = f'<p>{e(body)}</p>'
  return f'      <div class="feature">\n        <h3>{e(title)}</h3>\n        {inner}\n      </div>'


def page(a, l, sizes):
  t = a[l]
  u = UI[l]
  up = '../' if l == 'ja' else ''          # アプリのフォルダまで
  root = up + '../'                        # サイトのいちばん上まで
  store = f'https://apps.apple.com/{"jp/" if l == "ja" else ""}app/id{a["id"]}'
  url = f'{BASE}/{a["slug"]}/' + ('ja/' if l == 'ja' else '')
  lang = (f'<a href="../" hreflang="en">English</a><span>日本語</span>' if l == 'ja'
          else '<span>English</span><a href="ja/" hreflang="ja">日本語</a>')
  badge = (f'<a class="store-badge" href="{store}"><img src="{root}img/badges/app-store-{l}.svg" '
           f'alt="{u["badge_alt"]}" width="163" height="54"></a>')
  shots = '\n'.join(
    f'      <img src="{up}img/shot_{l}_{i}.webp" alt="" width="{sizes[(a["slug"], l, i)][0]}" '
    f'height="{sizes[(a["slug"], l, i)][1]}" loading="lazy">'
    for i in range(1, len(a['shots'][l]) + 1))
  lead = '\n'.join(f'    <p>{e(p)}</p>' for p in t['lead'])
  if a.get('video'):
    lead = (f'    <video src="{up}img/promo_{l}.mp4" poster="{up}img/promo_{l}.jpg" autoplay muted loop playsinline controls preload="metadata" width="540" height="960"></video>\n'
            f'    <div>\n{lead}\n    </div>')
  feats = '\n'.join(feature(*f) for f in t['features'])
  closing = f'    <p>{e(t["closing"])}</p>\n' if t['closing'] else ''
  credit = f'  <p>{e(t["credit"])}</p>\n' if t['credit'] else ''
  more = f'{root}ja/' if l == 'ja' else root
  return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["name"])} — {e(t["tagline"])}</title>
<meta name="description" content="{e(t["lead"][0])}">
<meta name="apple-itunes-app" content="app-id={a["id"]}">
<link rel="alternate" hreflang="en" href="{BASE}/{a["slug"]}/">
<link rel="alternate" hreflang="ja" href="{BASE}/{a["slug"]}/ja/">
<link rel="icon" href="{up}favicon.png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t["name"])}">
<meta property="og:description" content="{e(t["tagline"])}">
<meta property="og:image" content="{BASE}/img/apps/{a["icon"]}.webp">
<meta property="og:url" content="{url}">
<link rel="stylesheet" href="{root}app.css?v={CSS_V}">
</head>
<body class="theme-{a["theme"]}">
<div class="lang">{lang}</div>

<header class="hero">
  <img class="app-icon" src="{root}img/apps/{a["icon"]}.webp" alt="" width="256" height="256">
  <h1>{e(t["name"])}</h1>
  <p class="tagline">{e(t["tagline"])}</p>
  {badge}
  <p class="store-note">{e(t["note"])}</p>
</header>

<main>
  <section class="lead{' with-video' if a.get('video') else ''}">
{lead}
  </section>

  <section>
    <h2>{u["features"]}</h2>
    <div class="features">
{feats}
    </div>
  </section>

  <section>
    <h2>{u["screens"]}</h2>
    <div class="shots shots-{a["shot_kind"]}">
{shots}
    </div>
  </section>

  <section class="closing">
{closing}    {badge}
  </section>
</main>

<footer>
  <nav><a href="{more}">{u["more"]}</a></nav>
{credit}  <p>© 2026 N&amp;K Factory</p>
</footer>
</body>
</html>
'''


sizes = write_images()
for a in APPS:
  for l in ['en', 'ja']:
    d = f'{SITE}/{a["slug"]}' + ('/ja' if l == 'ja' else '')
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(page(a, l, sizes))
print('ok')
