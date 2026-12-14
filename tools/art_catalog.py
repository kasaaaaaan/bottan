"""え（がぞう）の いちらん。ここを なおしたら `python3 tools/art_catalog.py` で art.js と art/PROMPTS.md を つくりなおす。

カテゴリごとに (アプリでの なまえ, ファイルID, えいごの せつめい) を ならべる。
ファイルIDが ほかと おなじ ときは、その がぞうを つかいまわす（せつめいは None）。
PILOT は さいしょに ためす もの。
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

STYLE = ("Cute chunky 3D toy-like render, soft puffy rounded shapes like a squishy vinyl toy, "
         "smooth slightly glossy surface, bright friendly pastel colors, soft studio lighting, "
         "simple and instantly recognizable for a 3-year-old child, one single object centered, "
         "3/4 front view, filling about 80% of the frame, no text, no letters, no numbers, no logo, "
         "no background objects, no ground shadow, isolated on a plain pure white background, square 1:1")

CATALOG = {
  'home': [  # ホームの 8つの ボタン（アプリでは テーマの id で よぶ）
    ('reji', 'home-reji', 'a toy cash register with a small shopping basket next to it'),
    ('ping', 'home-ping', 'a round doorbell intercom panel with one big button'),
    ('bus', 'home-bus', 'a city bus'),
    ('elev', 'home-elev', 'closed elevator doors with up and down call buttons'),
    ('sig', 'home-sig', 'a pedestrian traffic light showing a green walking person'),
    ('mw', 'home-mw', 'a microwave oven'),
    ('vm', 'home-vm', 'a drink vending machine'),
    ('gacha', 'home-gacha', 'a capsule toy machine with a clear round dome full of colorful capsules and a turning handle'),
  ],
  'goods': [  # レジの しょうひん
    ('りんご', 'goods-apple', 'a red apple'), ('バナナ', 'goods-banana', 'a bunch of bananas'),
    ('いちご', 'goods-strawberry', 'a strawberry'), ('ぶどう', 'goods-grapes', 'a bunch of purple grapes'),
    ('もも', 'goods-peach', 'a peach'), ('みかん', 'goods-mandarin', 'a mandarin orange with a leaf'),
    ('メロン', 'goods-melon', 'a green muskmelon'), ('すいか', 'goods-watermelon', 'a slice of watermelon'),
    ('さくらんぼ', 'goods-cherries', 'a pair of cherries'), ('パイナップル', 'goods-pineapple', 'a pineapple'),
    ('レモン', 'goods-lemon', 'a lemon'), ('キウイ', 'goods-kiwi', 'a kiwi fruit cut in half'),
    ('なし', 'goods-pear', 'a round Japanese nashi pear'), ('にんじん', 'goods-carrot', 'a carrot'),
    ('トマト', 'goods-tomato', 'a tomato'), ('とうもろこし', 'goods-corn', 'a corn cob'),
    ('ブロッコリー', 'goods-broccoli', 'a broccoli'), ('きゅうり', 'goods-cucumber', 'a cucumber'),
    ('なす', 'goods-eggplant', 'an eggplant'), ('じゃがいも', 'goods-potato', 'a potato'),
    ('きのこ', 'goods-mushroom', 'a mushroom'), ('かぼちゃ', 'goods-pumpkin', 'a green Japanese pumpkin'),
    ('パン', 'goods-bread', 'a loaf of bread'), ('クロワッサン', 'goods-croissant', 'a croissant'),
    ('ドーナツ', 'goods-donut', 'a donut with pink icing and sprinkles'), ('クッキー', 'goods-cookie', 'a chocolate chip cookie'),
    ('ケーキ', 'goods-cake', 'a slice of strawberry shortcake'), ('プリン', 'goods-pudding', 'a custard pudding with caramel on top'),
    ('アイス', 'goods-icecream', 'a soft serve ice cream cone'), ('チョコ', 'goods-chocolate', 'a chocolate bar'),
    ('あめ', 'goods-candy', 'a wrapped candy'), ('ペロペロキャンディ', 'goods-lollipop', 'a rainbow swirl lollipop'),
    ('カップケーキ', 'goods-cupcake', 'a cupcake'), ('おだんご', 'goods-dango', 'three-colored Japanese dango on a skewer'),
    ('ぎゅうにゅう', 'goods-milk', 'a milk carton'), ('たまご', 'goods-egg', 'two white eggs'),
    ('チーズ', 'goods-cheese', 'a wedge of cheese with holes'), ('おにぎり', 'goods-onigiri', 'a rice ball wrapped with nori seaweed'),
    ('おすし', 'goods-sushi', 'a salmon nigiri sushi'), ('ハンバーガー', 'goods-hamburger', 'a hamburger'),
    ('ピザ', 'goods-pizza', 'a whole pizza'), ('ホットドッグ', 'goods-hotdog', 'a hot dog'),
    ('えびフライ', 'goods-friedshrimp', 'a fried shrimp'), ('ぎょうざ', 'goods-gyoza', 'three gyoza dumplings'),
  ],
  'food': [  # でんしレンジの たべもの
    ('ピザ', 'goods-pizza', None), ('おにぎり', 'goods-onigiri', None),
    ('ラーメン', 'food-ramen', 'a bowl of ramen noodles'), ('チキン', 'food-chicken', 'a fried chicken drumstick'),
    ('ぎょうざ', 'goods-gyoza', None), ('カレー', 'food-curry', 'a plate of Japanese curry rice'),
    ('スパゲッティ', 'food-spaghetti', 'a plate of spaghetti with tomato sauce'), ('ハンバーガー', 'goods-hamburger', None),
    ('ホットドッグ', 'goods-hotdog', None), ('ごはん', 'food-rice', 'a bowl of white rice'),
    ('おでん', 'food-oden', 'an oden skewer'), ('やきいも', 'food-yakiimo', 'a roasted sweet potato'),
    ('ホットミルク', 'food-hotmilk', 'a mug of hot milk'), ('スープ', 'food-soup', 'a bowl of corn soup'),
    ('パン', 'goods-bread', None), ('おべんとう', 'food-bento', 'a bento lunch box'),
    ('シチュー', 'food-stew', 'a bowl of cream stew'), ('ポップコーン', 'food-popcorn', 'a box of popcorn'),
    ('めだまやき', 'food-friedegg', 'a sunny side up fried egg'), ('グラタン', 'food-gratin', 'a macaroni gratin in a dish'),
    ('えびフライ', 'goods-friedshrimp', None), ('タコス', 'food-taco', 'a taco'),
  ],
  'drink': [  # じはんきの のみもの（ちいさい ボトルや かんに そろえる）
    ('りんごジュース', 'drink-apple', 'a small bottle of apple juice'), ('ぎゅうにゅう', 'goods-milk', None),
    ('おちゃ', 'drink-tea', 'a small bottle of green tea'), ('オレンジジュース', 'drink-orange', 'a small bottle of orange juice'),
    ('いちごミルク', 'drink-strawberrymilk', 'a small bottle of pink strawberry milk'), ('おみず', 'drink-water', 'a small bottle of water'),
    ('ぶどうジュース', 'drink-grape', 'a small bottle of grape juice'), ('ももジュース', 'drink-peach', 'a small bottle of peach juice'),
    ('メロンソーダ', 'drink-melonsoda', 'a small bottle of green melon soda'), ('バナナミルク', 'drink-bananamilk', 'a small bottle of banana milk'),
    ('レモネード', 'drink-lemonade', 'a small bottle of lemonade'), ('パイナップルジュース', 'drink-pineapple', 'a small bottle of pineapple juice'),
    ('キウイジュース', 'drink-kiwi', 'a small bottle of kiwi juice'), ('やさいジュース', 'drink-vegetable', 'a small bottle of carrot vegetable juice'),
    ('ココナッツジュース', 'drink-coconut', 'a coconut with a straw'), ('ココア', 'drink-cocoa', 'a mug of hot cocoa'),
    ('スポーツドリンク', 'drink-sports', 'a small bottle of light blue sports drink'),
  ],
  'toy': [  # ガチャの なかみ
    ('きょうりゅう', 'toy-trex', 'a little green dinosaur toy'), ('くびながりゅう', 'toy-longneck', 'a little long-necked dinosaur toy'),
    ('くるま', 'toy-car', 'a little red toy car'), ('くまのぬいぐるみ', 'toy-teddy', 'a teddy bear plush'),
    ('ロボット', 'toy-robot', 'a little toy robot'), ('ロケット', 'toy-rocket', 'a toy rocket'),
    ('ユニコーン', 'toy-unicorn', 'a little unicorn toy'), ('しょうぼうしゃ', 'toy-firetruck', 'a toy fire truck'),
    ('パトカー', 'toy-policecar', 'a toy police car'), ('きゅうきゅうしゃ', 'toy-ambulance', 'a toy ambulance'),
    ('きかんしゃ', 'toy-train', 'a toy steam locomotive'), ('ひこうき', 'toy-airplane', 'a toy airplane'),
    ('ヘリコプター', 'toy-helicopter', 'a toy helicopter'), ('ヨット', 'toy-sailboat', 'a toy sailboat'),
    ('くじら', 'toy-whale', 'a little blue whale toy'), ('いるか', 'toy-dolphin', 'a little dolphin toy'),
    ('たこ', 'toy-octopus', 'a little octopus toy'), ('かに', 'toy-crab', 'a little crab toy'),
    ('かめ', 'toy-turtle', 'a little turtle toy'), ('ちょうちょ', 'toy-butterfly', 'a butterfly toy'),
    ('てんとうむし', 'toy-ladybug', 'a ladybug toy'), ('ペンギン', 'toy-penguin', 'a little penguin toy'),
    ('ライオン', 'toy-lion', 'a little lion toy'), ('ふうせん', 'toy-balloon', 'a red balloon'),
    ('サッカーボール', 'toy-ball', 'a soccer ball'), ('おうかん', 'toy-crown', 'a golden toy crown'),
    ('ゆびわ', 'toy-ring', 'a toy ring with a big pink gem'), ('すいしょうだま', 'toy-crystalball', 'a sparkly crystal ball'),
  ],
  'visitor': [  # ピンポンの おきゃくさん（キャラクター）
    ('わんちゃん', 'visitor-dog', 'a puppy'), ('くまさん', 'visitor-bear', 'a brown bear'),
    ('ペンギンさん', 'visitor-penguin', 'a penguin'), ('かえるさん', 'visitor-frog', 'a frog'),
    ('ぶたさん', 'visitor-pig', 'a pig'), ('うさぎさん', 'visitor-rabbit', 'a white rabbit'),
    ('ライオンさん', 'visitor-lion', 'a lion'), ('ぞうさん', 'visitor-elephant', 'an elephant'),
    ('ねこさん', 'visitor-cat', 'a cat'), ('パンダさん', 'visitor-panda', 'a panda'),
    ('コアラさん', 'visitor-koala', 'a koala'), ('とらさん', 'visitor-tiger', 'a tiger'),
    ('おさるさん', 'visitor-monkey', 'a monkey'), ('きりんさん', 'visitor-giraffe', 'a giraffe'),
    ('うしさん', 'visitor-cow', 'a cow'), ('にわとりさん', 'visitor-chicken', 'a chicken'),
    ('きつねさん', 'visitor-fox', 'a fox'), ('かめさん', 'visitor-turtle', 'a turtle'),
    ('ふくろうさん', 'visitor-owl', 'an owl'), ('サンタさん', 'visitor-santa', 'Santa Claus'),
    ('ロボットさん', 'visitor-robot', 'a friendly robot'), ('うちゅうじんさん', 'visitor-alien', 'a friendly little green alien'),
    ('ユニコーンさん', 'visitor-unicorn', 'a unicorn'),
  ],
  'stop': [  # バスの ていりゅうじょ（たてもの・ばしょ）
    ('えきまえ', 'stop-station', 'a small train station building'), ('こうえん', 'stop-park', 'a park with a tree and a bench'),
    ('どうぶつえん', 'stop-zoo', 'a zoo entrance gate'), ('ようちえん', 'stop-kindergarten', 'a kindergarten building'),
    ('スーパー', 'stop-supermarket', 'a supermarket building'), ('びょういん', 'stop-hospital', 'a hospital building'),
    ('うみ', 'stop-sea', 'a beach with sea waves'), ('ゆうえんち', 'stop-amusementpark', 'a ferris wheel'),
    ('としょかん', 'stop-library', 'a library building'), ('おしろ', 'stop-castle', 'a Japanese castle'),
    ('タワー', 'stop-tower', 'a red and white radio tower'), ('じんじゃ', 'stop-shrine', 'a red torii gate'),
    ('やま', 'stop-mountain', 'a green mountain'), ('しょうぼうしょ', 'stop-firestation', 'a fire station'),
    ('スタジアム', 'stop-stadium', 'a stadium'), ('ケーキやさん', 'stop-cakeshop', 'a little cake shop'),
    ('さくらなみき', 'stop-sakura', 'a cherry blossom tree'), ('ぼくじょう', 'stop-farm', 'a farm barn'),
    ('ビルの まえ', 'stop-building', 'a tall office building'), ('すいぞくかん', 'stop-aquarium', 'an aquarium building'),
  ],
  'shop': [  # エレベーターの うりば
    ('いりぐち', 'shop-entrance', 'a glass entrance door'), ('おくじょう ゆうえんち', 'shop-rooftop', 'a small rooftop carousel'),
    ('おもちゃ うりば', 'goods-x-toyshop', None),
    ('ほんや さん', 'shop-books', 'a stack of picture books'), ('アイス やさん', 'goods-icecream', None),
    ('レストラン', 'shop-restaurant', 'a plate with a knife and fork'), ('ふく やさん', 'shop-clothes', 'a T-shirt'),
    ('くつ やさん', 'shop-shoes', 'a pair of sneakers'), ('ケーキ やさん', 'goods-cake', None),
    ('ペット ショップ', 'visitor-dog', None), ('はな やさん', 'shop-flowers', 'a bouquet of flowers'),
    ('でんき やさん', 'shop-tv', 'a television'), ('やお やさん', 'goods-carrot', None),
    ('パン やさん', 'goods-bread', None), ('ゲーム コーナー', 'shop-game', 'a game controller'),
    ('おえかき ひろば', 'shop-crayons', 'a box of crayons'),
  ],
}
# おもちゃうりば は くまの ぬいぐるみを つかう
CATALOG['shop'] = [(n, ('toy-teddy' if i == 'goods-x-toyshop' else i), d) for n, i, d in CATALOG['shop']]

PILOT = ['home-' + k for k in ['reji', 'ping', 'bus', 'elev', 'sig', 'mw', 'vm', 'gacha']] + \
        ['goods-' + k for k in ['apple', 'banana', 'strawberry', 'grapes', 'carrot', 'tomato', 'bread', 'donut', 'icecream', 'onigiri']]

TITLES = {'home': 'ホームの ボタン', 'goods': 'レジの しょうひん', 'food': 'でんしレンジの たべもの', 'drink': 'じはんきの のみもの',
          'toy': 'ガチャの なかみ', 'visitor': 'ピンポンの おきゃくさん', 'stop': 'バスの ていりゅうじょ', 'shop': 'エレベーターの うりば'}
HOME_JP = {'reji': 'おみせの レジ', 'ping': 'ピンポン', 'bus': 'バスの ボタン', 'elev': 'エレベーター',
           'sig': 'しんごう', 'mw': 'でんしレンジ', 'vm': 'じはんき', 'gacha': 'ガチャガチャ'}
EXTRA = {'visitor': ' character standing and waving hello, full body'}


def unique_items():
    """ファイルIDごとに 1つ（つかいまわしは のぞく）"""
    seen, out = set(), []
    for cat, rows in CATALOG.items():
        for name, fid, desc in rows:
            if desc and fid not in seen:
                seen.add(fid); out.append((cat, name, fid, desc))
    return out


def prompt(cat, desc):
    return f"{desc}{EXTRA.get(cat, '')}. {STYLE}"


def write_js():
    m = {cat: {n: i for n, i, _ in rows} for cat, rows in CATALOG.items()}
    ready = sorted(p.stem for p in (ROOT / 'img').glob('*.webp'))
    js = ("// じどうで つくられる ファイル（tools/art_catalog.py）。てで なおさない。\n"
          "// ART: アプリでの なまえ → がぞうの ID。img/<ID>.webp が あれば えもじの かわりに つかう\n"
          f"const ART = {json.dumps(m, ensure_ascii=False, indent=1)};\n"
          f"const ART_READY = new Set({json.dumps(ready)});\n"
          "function art(cat, key, emoji) {\n"
          "  const id = ART[cat] && ART[cat][key];\n"
          "  // がぞうが よめないとき（オフラインで まだ ほぞんしていない など）は えもじに もどす\n"
          "  return id && ART_READY.has(id) ? `<img class=\"art\" src=\"img/${id}.webp\" alt=\"\" draggable=\"false\" onerror=\"this.replaceWith(${JSON.stringify(emoji).replace(/\"/g, '&quot;')})\">` : emoji;\n"
          "}\n")
    (ROOT / 'art.js').write_text(js, encoding='utf-8')
    return ready


def write_md(ready):
    items = unique_items(); done = set(ready)
    L = ["# ボタンあそび 素材リスト（Nano Banana 3 用）", "",
         "## つくりかた", "",
         "1. 下の **プロンプト** を そのまま Nano Banana 3 に 貼って 画像を つくる（1回に 1つ）。",
         "2. できた画像の ファイル名を **ID**（例：`goods-apple.png`）にする。",
         "   - 日本語名（例：`りんご.png`）でも、ほかと かぶらなければ 自動で ID に 置きかえます。",
         "3. GitHub の `art/raw/` フォルダに アップロードする（下の「アップロード方法」）。",
         "4. Claude に「素材を入れた」と伝える → 背景を抜いて 小さくして アプリに 組み込みます。", "",
         "### 守ってほしいこと",
         "- 背景は **まっしろ**（プロンプトに 入っています）。影や 床は ない方が きれいに 抜けます。",
         "- 1枚に **1つだけ**。文字や 数字は 入れない。",
         "- 形式は PNG / JPG / WebP どれでも OK。サイズも 自由（正方形が おすすめ）。",
         "- 気に入らなければ 作りなおして 同じ名前で 上書き して OK。", "",
         "### アップロード方法（GitHub の ウェブ画面）",
         "1. https://github.com/kasaaaaaan/bottan を 開く",
         "2. 左上の ブランチ切りかえで `ccr-70bafbba-e3lq8p` を 選ぶ",
         "3. `art` → `raw` フォルダを 開く",
         "4. 右上の「Add file」→「Upload files」で 画像を ドラッグ（何枚でも まとめて OK）",
         "5. 下の「Commit changes」を 押す", "",
         "## 共通スタイル（すべての プロンプトの 後ろに 入っています）", "", "```", STYLE, "```", "",
         f"## まず ためす {len(PILOT)}枚（パイロット）", "",
         "絵柄が 気に入るか、Fireタブレットで どう見えるかを 確かめる ための 最初の セットです。", ""]
    def table(rows):
        out = ["| ✓ | ID（ファイル名） | なに | プロンプト |", "| --- | --- | --- | --- |"]
        for cat, name, fid, desc in rows:
            out.append(f"| {'✅' if fid in done else '⬜'} | `{fid}` | {HOME_JP.get(name, name) if cat == 'home' else name} | `{prompt(cat, desc)}` |")
        return out
    L += table([it for it in items if it[2] in PILOT]) + [""]
    L += ["## のこり（パイロットの あとで）", "", "同じ 画像を 使いまわす もの（例：レンジの ピザ＝レジの ピザ）は のぞいて あります。", ""]
    for cat in CATALOG:
        rows = [it for it in items if it[0] == cat and it[2] not in PILOT]
        if rows: L += [f"### {TITLES[cat]}（{len(rows)}枚）", ""] + table(rows) + [""]
    L += [f"合計 {len(items)} 枚 ／ 完成 {len(done & {i[2] for i in items})} 枚", ""]
    (ROOT / 'art' / 'PROMPTS.md').write_text("\n".join(L), encoding='utf-8')
    return len(items)


if __name__ == '__main__':
    r = write_js(); n = write_md(r)
    print(f'art.js: {len(r)} ready / PROMPTS.md: {n} items')
