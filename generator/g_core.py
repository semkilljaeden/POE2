# -*- coding: utf-8 -*-
"""Core helpers: poe2brain DB lookups, bilingual chips, passive node info."""
import sqlite3, json, re, html, sys, os

S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
from treelib import load, REPO

# poe2brain's game database for patch 1.0.0. After `poe2 update` it is data/poe2.sqlite in the poe2brain checkout;
# until then a copy taken from poe2brain's repository sits in treedata/1_0/ (see CLAUDE.md).
PATCH = '1.0.0'
_DB_CANDIDATES = [os.environ.get("POE2BRAIN_DB"), os.path.expanduser("~/src/poe2brain/data/poe2.sqlite"),
                  os.path.join(REPO, "treedata", "1_0", "poe2_1.0.sqlite")]
DB = [d for d in _DB_CANDIDATES if d and os.path.exists(d)][0]
con = sqlite3.connect(DB)
ICONS = json.load(open(os.path.join(S, 'icons.json'), encoding='utf-8'))
_patch = con.execute("select value from meta where key='patch'").fetchone()
assert _patch and _patch[0] == PATCH, ('database is not patch ' + PATCH, DB, _patch)
TREE, NODES, ADJ = load()

PRI = ['skill', 'passive', 'ascendancy', 'unique', 'base_item', 'class', 'currency']
MISSING = []


def zh_names(en):
    rows = con.execute("select category, locale, zh_name from entity_names where en_name=?", (en,)).fetchall()
    best = {}
    for cat in PRI:
        for c, l, z in rows:
            if c == cat and l not in best:
                best[l] = z
    return best.get('zh-TW-s'), best.get('zh-CN')


def esc(s):
    return html.escape(str(s), quote=True)


# kind: skill / spirit / support / passive / asc / item / cur
# value: (kind, icon_key or None, nickname or None)
REG = {}


def reg(en, kind, icon=None, nick=None, zi=None, zc=None):
    i, c = zh_names(en)
    i = zi or i
    c = zc or c
    if not i and not c:
        MISSING.append(en)
    REG[en] = dict(en=en, kind=kind, icon=ICONS.get(icon or en), i=i or c or en, c=c or i or en, nick=nick,
                   verified=bool(zh_names(en)[0] or zh_names(en)[1]))


for n in ["Glacial Cascade", "Frost Bomb", "Frozen Locus", "Contagion", "Essence Drain", "Killing Palm",
          "Shattering Palm", "Wave of Frost", "Shield Wall", "Infernal Cry", "Fortifying Cry", "Shockwave Totem",
          "Shield Charge", "Leap Slam", "Thunderous Leap", "Raise Shield", "Freezing Mark", "Gathering Storm",
          "Whirling Assault", "Hollow Focus", "Hollow Form", "Hollow Resonance", "Earthquake"]:
    reg(n, 'skill')
reg("Pounce", 'skill', nick='狼扑')
reg("Ferocious Roar", 'skill', nick='熊吼')
for n in ["Herald of Ice", "Herald of Ash", "War Banner", "Wind Dancer", "Scavenged Plating"]:
    reg(n, 'spirit')
for n in ["Elemental Armament I", "Elemental Armament II", "Concentrated Area", "Magnified Area I", "Magnified Area II",
          "Rage I", "Ice Bite I", "Cold Attunement", "Fire Attunement", "Longshot I", "Cooldown Recovery I",
          "Ancestral Call I", "Prolonged Duration II", "Rapid Attacks I", "Rapid Attacks II", "Tireless", "Raging Cry",
          "Urgent Totems I", "Mark of Siphoning", "Mark for Death", "Brutality II", "Enraged Warcry I",
          "Close Combat I", "Freeze", "Fortress I", "Potent Exposure", "Mobility", "Overabundance I"]:
    reg(n, 'support')
for n in ["Uncut Skill Gem", "Uncut Spirit Gem", "Uncut Support Gem", "Gemcutter's Prism", "Lesser Jeweller's Orb",
          "Armourer's Scrap", "Artificer's Orb", "Lesser Essence of Enhancement", "Orb of Transmutation",
          "Orb of Augmentation", "Regal Orb", "Exalted Orb", "Blacksmith's Whetstone", "Iron Rune", "Lesser Iron Rune",
          "Greater Iron Rune"]:
    reg(n, 'cur')
for n in ["Iron Ring", "Lunar Amulet", "Rampart Tower Shield", "Effigial Tower Shield", "Gothic Quarterstaff",
          "Long Quarterstaff", "Winged Spear", "Changeling Talisman", "Rondel of Fragility", "Slim Mace"]:
    reg(n, 'item')
reg("Barricade Tower Shield", 'item', icon="Effigial Tower Shield")
reg("Heraldric Tower Shield", 'item', icon="Rampart Tower Shield")
reg("Stone Tower Shield", 'item', icon="Rampart Tower Shield")
reg("Plate Belt", 'item')
reg("Djinn Barya", 'item')
reg("Inscribed Ultimatum", 'item')
for n, ic in [("Martial Artist", "asc:Martial Artist"), ("Hollow Focus Technique", "asc:Hollow Focus Technique"),
              ("Hollow Form Technique", "asc:Hollow Form Technique"),
              ("Hollow Resonance Technique", "asc:Hollow Resonance Technique"),
              ("Way of the Mountain", "asc:Way of the Mountain"), ("Way of the Stonefist", "asc:Way of the Stonefist"),
              ("Runic Meridians", "asc:Runic Meridians"), ("Martial Adept", "asc:Martial Adept"),
              ("Martial Master", "asc:Martial Master")]:
    reg(n, 'asc', icon=ic)
REG["Martial Artist"]['icon'] = None
reg("Monk", 'cls')

# ---------- passive nodes ----------
# zh for small (non-notable) nodes: en name -> zh
SMALL_ZH = {
    "Attribute": "属性点", "Attack Damage": "攻击伤害", "Attack Speed": "攻击速度", "Daze Chance": "目眩几率",
    "Attack Area Damage and Area": "攻击范围伤害与范围", "Attack Area Damage": "攻击范围伤害",
    "Mana Leech": "魔力偷取", "Life on Kill": "击杀回血", "Armour Break and Physical Damage": "破甲与物理伤害",
    "Armour Break": "破甲", "Physical Damage": "物理伤害", "Evasion and Energy Shield": "闪避与能量护盾",
    "Mana Regeneration": "魔力回复", "Sprint Movement Speed": "冲刺移速",
    "Evasion and Movement Speed while Sprinting": "冲刺闪避与移速", "Jewel Socket": "珠宝插槽",
    "Attack Area": "攻击范围", "Daze on Hit": "击中目眩", "Damage vs Blinded": "对致盲敌人伤害",
    "Daze Magnitude": "目眩效果", "Damage and Criticals vs Dazed Enemies": "对目眩敌人",
    "Freeze Buildup and Cold Damage": "冰冻累积与冰伤", "Lightning and Cold Damage": "闪电与冰伤",
    "Attack Damage and Speed": "攻击伤害与攻速", "Skill Speed": "技能速度", "Life Flasks": "生命药剂",
    # 1.0: the export names node 64462 "Poison Damage" although its stat is attack damage
    "Poison Damage": "毒素伤害（效果是攻击伤害）", "Stun Buildup": "晕眩累积",
    "Knockback and Stun Buildup": "击退与晕眩累积", "Melee Damage": "近战伤害", "Melee Attack Speed": "近战攻击速度",
    "Damage vs Dazed Enemies": "对目眩敌人伤害", "Poison Duration": "中毒持续时间",
}
# Chinese names for notables that poe2brain's name table does not have yet (new in 1.0); taken from poe2db.tw
# (tw page converted to simplified for the international realm, cn page for the Tencent realm)
NOTABLE_ZH = {"Honed Blade": ("砥砺之刃", "锋芒之目")}
# zh summary of stat lines per node id (hand-translated from the EN stat lines in tree.json)
NODE_ZH = {
    52980: "闪避 +8、能量护盾 +5",
    10364: "攻击伤害提高 10%", 42857: "攻击伤害提高 10%", 7576: "攻击伤害提高 8%", 33866: "攻击伤害提高 8%",
    49220: "技能速度提高 8%；敏捷和智慧各 +5",
    64601: "双手都空着时可以把攻击当作装备了长杖来用；这类攻击的基础物理伤害改为按技能等级给；护甲装备上每 75 点闪避 = 1% 更多攻速；每 10 点能量护盾 = +0.1% 暴击率",
    45012: "攻击伤害提高 10%", 64462: "攻击伤害提高 10%（这个小点在树上的名字是 Poison Damage，效果是攻击伤害）",
    53150: "命中值提高 15%；击中稀有和传奇敌人的伤害提高 50%",
    38676: "攻击伤害提高 10%", 27910: "攻击伤害提高 10%", 53938: "攻击伤害提高 10%",
    36931: "晕眩累积提高 15%；攻击伤害提高 25%",
    7054: "攻击范围伤害提高 6%；攻击范围提高 4%", 47009: "攻击范围伤害提高 10%", 37250: "攻击范围伤害提高 10%",
    1420: "攻击范围伤害提高 20%；攻击范围提高 10%",
    42750: "攻击伤害提高 10%", 50635: "攻击速度提高 3%",
    25971: "攻击速度提高 4%；近期被击中过则再 +6%；力量 +10",
    37691: "攻击伤害提高 10%", 56453: "满血时攻击伤害提高 40%；低血时提高 60%",
    58182: "每击杀一个敌人回复 3 点生命", 7344: "击杀时回复 3% 最大生命",
    7294: "破甲量提高 10%；物理伤害提高 6%", 39307: "物理伤害提高 10%", 37026: "破甲量提高 10%；物理伤害提高 6%",
    27513: "获得相当于伤害 8% 的额外物理伤害；“护甲完全击破”效果提高 15%",
    25851: "晕眩累积提高 15%", 52695: "物理伤害提高 10%",
    60138: "对有异常状态的目标破甲量提高 30%；力量 +10；物理伤害提高 25%",
    25070: "攻击范围提高 6%", 32903: "攻击范围提高 6%", 25361: "移动速度降低 3%；攻击范围提高 15%",
    31286: "物理伤害提高 12%", 1599: "物理伤害提高 12%", 35173: "物理伤害提高 12%",
    39881: "击退距离提高 25%；目眩效果提高 25%；物理伤害提高 25%",
    5163: "晕眩累积提高 10%；击退距离提高 10%", 26726: "晕眩累积提高 10%；击退距离提高 10%",
    48103: "晕眩累积提高 20%；击退距离提高 20%；物理伤害提高 20%",
    56761: "近战伤害提高 8%", 8560: "近战伤害提高 10%", 31273: "近战伤害提高 10%",
    17372: "近战伤害提高 25%；近战打击距离 +0.2 米",
    24656: "冲刺时闪避提高 15%、移速提高 2%", 54152: "冲刺时移速提高 3%", 43453: "冲刺时移速提高 3%",
    64050: "冲刺时移动速度提高 12%",
    48531: "近战攻击速度提高 3%", 13987: "近战攻击速度提高 3%",
    # not in the plan, but mentioned in the text (1.0 stats)
    36085: "中毒持续时间提高 15%；击杀带坏死毒素（Necrotic Poison）的敌人时回复 2% 最大魔力",
    20916: "晕眩累积提高 10%；攻击伤害提高 20%；致盲效果提高 10%",
    38342: "对目眩敌人的伤害提高 40%",
    38459: "致盲效果提高 25%；对致盲敌人的击中伤害提高 25%",
    50912: "8 秒内用过药剂时攻击速度提高 6%；8 秒内用过生命药剂时伤害提高 25%",
    48198: "移动速度 +4%；魔力回复提高 15%；敏捷和智慧各 +5",
    7604: "命中值 +30；近战攻击速度提高 8%",
}
NODE_ICON_FALLBACK = {
    'attr': ICONS.get('node:44343'),
}


def node(nid):
    n = NODES[nid]
    name = n.get('name') or ''
    kind = ('key' if n.get('isKeystone') else 'not' if n.get('isNotable') else 'jewel' if n.get('isJewelSocket')
            else 'attr' if n.get('isAttribute') else 'small')
    if kind in ('key', 'not'):
        i, c = zh_names(name)
        if not i and not c and name in NOTABLE_ZH:
            i, c = NOTABLE_ZH[name]
        if not i and not c:
            MISSING.append('node:' + name)
    else:
        z = SMALL_ZH.get(name)
        if not z:
            MISSING.append('small:' + name)
        i = c = z or name
    icon = ICONS.get('node:%d' % nid)
    if not icon:
        p = n.get('icon')
        if p:
            icon = "https://cdn.poe2db.tw/image/" + re.sub(r'[.](dds|png)$', '', p) + '.webp'
    if kind == 'attr':
        zhs = "+5 任意属性（力量/敏捷/智慧自选）"
    else:
        zhs = NODE_ZH.get(nid)
        if zhs is None:
            MISSING.append('nodezh:%d %s' % (nid, name))
            zhs = ''
        else:
            # guard against a stale summary: every number in the game's stat lines must appear in the Chinese text
            want = re.findall(r'[0-9]+(?:[.][0-9]+)?', ' '.join(n.get('stats', [])))
            have = re.findall(r'[0-9]+(?:[.][0-9]+)?', zhs)
            if sorted(set(want)) != sorted(set(want) & set(have)):
                MISSING.append('nodezh-numbers:%d %s %s' % (nid, name, n.get('stats')))
    return dict(id=nid, en=name, kind=kind, i=i or c, c=c or i, icon=icon, zh=zhs, stats=n.get('stats', []),
                x=n['x'], y=n['y'])


def _names_html(i, c, cls='zh'):
    if i == c:
        return '<span class="%s">%s</span>' % (cls, esc(i))
    return '<span class="%s"><span class="zi">%s</span><span class="zc">%s</span></span>' % (cls, esc(i), esc(c))


def _img(url, cls='ic'):
    if not url:
        return ''
    return ('<img class="%s" src="%s" alt="" loading="lazy" referrerpolicy="no-referrer" '
            'onerror="this.style.display=\'none\'">' % (cls, esc(url)))


# hover text for ascendancy chips: my own Chinese summaries of the notable stats in poe2brain (patch 0.5.5)
_ASC_GRANT = {"Hollow Focus Technique": "Hollow Focus", "Hollow Form Technique": "Hollow Form",
              "Hollow Resonance Technique": "Hollow Resonance"}
_ASC_TEXT = {
    "Martial Artist": '武僧（Monk）的升华职业。升华技能有 Hollow Form、Hollow Focus、Hollow Resonance。',
    "Hollow Focus Technique": '',
    "Hollow Form Technique": '把一个近战攻击插进去，由分身替你放。',
    "Hollow Resonance Technique": '要先点 Hollow Focus Technique。',
    "Way of the Mountain": '定身敌人时获得“山之教诲”（Mountain\'s Teachings，上限 30 层）。身上有层数时：你自己放的攻击和本升华给的攻击伤害总增 15%，'
                           '不超过你最大生命 30% 的击中对你的伤害总降 40%，晕眩门槛总增 50%。被击中、或放一次吃到加成的攻击就掉一层。',
    "Way of the Stonefist": '装备的手套底材变成“石拳”（Fists of Stone），手套上的词缀（Explicit Modifiers）变成更强的同类词缀；装备手套不看属性需求。',
    "Runic Meridians": '可以在身上纹符文，多出只能放符文的孔：头 1、衣 2、手 1、鞋 1。',
    "Martial Adept": '获得连击（Combo）时多得 1 层；技能每消耗 1 层连击，当前能量护盾充能延迟减少 0.2 秒。',
    "Martial Master": '技能积累和保留连击（Combo）不受武器组限制；所有攻击击中都给连击。要先点 Martial Adept。',
}


def asc_tip(en):
    if en not in _ASC_TEXT:
        return ''
    s = _ASC_TEXT[en]
    if en in _ASC_GRANT:
        g = REG[_ASC_GRANT[en]]
        zh = g['i'] if g['i'] == g['c'] else '国际服 %s / 国服 %s' % (g['i'], g['c'])
        s = '获得技能 %s（%s）。' % (g['en'], zh) + s
    return s if en == 'Martial Artist' else '升华天赋：' + s
def chip(en, small=False, noicon=False):
    e = REG.get(en)
    if not e:
        raise KeyError('unknown entity: ' + en)
    cls = 'chip k-' + e['kind'] + (' sm' if small else '')
    nick = (' <span class="nick">俗称“%s”</span>' % esc(e['nick'])) if (e.get('nick') and not small) else ''
    g = (' data-g="%s"' % esc(e['en'])) if e['kind'] in ('skill', 'spirit', 'support') else ''
    if e['kind'] == 'asc' and asc_tip(en):
        g = ' data-tip="%s"' % esc(asc_tip(en))
    return '<span class="%s"%s>%s%s<span class="en">%s</span>%s</span>' % (
        cls, g, '' if noicon else _img(e['icon']), _names_html(e['i'], e['c']), esc(e['en']), nick)


def nchip(nid, small=False):
    d = node(nid)
    cls = 'chip k-node k-' + d['kind'] + (' sm' if small else '')
    en_stats = ' | '.join(d['stats'])
    tip = ('%s（%s）' % (d['zh'], en_stats)) if d['zh'] else en_stats
    return '<span class="%s" data-tip="%s">%s%s<span class="en">%s</span></span>' % (
        cls, esc(tip), _img(d['icon']), _names_html(d['i'], d['c']), esc(d['en']))


# zones / bosses: Chinese names come from the source guides and subtitles (not in poe2brain)
ZONES = {
    "The Riverbank": "河岸", "Clearfell": "皆伐", "Clearfell Encampment": "皆伐营地", "Mud Burrow": "泥沼陋居",
    "The Grelwood": "葛瑞尔林", "The Red Vale": "赤谷", "The Grim Tangle": "缠符阴林",
    "Cemetery of the Eternals": "不朽帝国之墓", "Tomb of the Consort": "女墓", "Mausoleum of the Praetor": "男墓",
    "Hunting Grounds": "猎场", "Freythorn": "弗雷索恩", "Ogham Farmlands": "奥格姆农地",
    "Ogham Village": "奥格姆村", "The Manor Ramparts": "庄园壁垒", "Ogham Manor": "奥格姆庄园",
    "Vastiri Outskirts": "瓦斯提里郊区", "Mawdun Quarry": "莫顿挖石场", "Mawdun Mine": "莫顿矿坑",
    "Traitor's Passage": "叛徒之路", "The Halani Gates": "哈拉妮关口", "Mastodon Badlands": "乳齿象恶地",
    "The Bone Pits": "骨坑", "Keth": "凯斯城", "The Lost City": "失落之城", "Buried Shrines": "掩埋神殿",
    "Valley of the Titans": "泰坦之谷", "The Titan Grotto": "泰坦石窟", "Deshar": "戴斯哈",
    "Path of Mourning": "悼念之路", "The Spires of Deshar": "戴斯哈尖塔", "The Dreadnought": "无畏战舰",
    "Sandswept Marsh": "沙掠湿地", "Jungle Ruins": "丛林遗迹", "The Venom Crypts": "剧毒墓穴",
    "Infested Barrens": "感染荒地", "Chimeral Wetlands": "奇美拉湿地", "Azak Bog": "阿扎克泥沼",
    "Jiquani's Machinarium": "吉卡尼的机械迷城", "Jiquani's Sanctum": "吉卡尼的圣域",
    "The Matlan Waterways": "马特兰水道", "The Drowned City": "淹没之城", "Apex of Filth": "污秽之巅",
    "Temple of Kopec": "科佩克神殿", "Utzaal": "乌扎尔", "Aggorat": "阿戈拉特", "The Black Chambers": "黑暗密室",
    "Isle of Kin": "血亲之岛", "Eye of Hinekora": "辛格拉之眼", "Halls of the Dead": "亡者大厅",
    "Trial of the Ancestors": "祖灵试炼", "Abandoned Prison": "废弃监狱",
    "Wolvenhold": "狼堡", "Khari Bazaar": "卡里集市", "Khari Crossing": "卡里渡口", "Qimah": "奇玛",
    "Kriar Village": "克里亚村", "Howling Caves": "嚎叫洞穴", "Kingsmarch": "君锋镇",
}
BOSSES = {
    "The Bloated Miller": "臃肿的磨坊主", "Beira of the Rotten Pack": "贝伊拉（视频里叫“冰女”）",
    "The Devourer": "吞噬兽", "The Brambleghast": "葛瑞尔林野外 Boss", "The Rust King": "锈蚀之王",
    "Lachlann of Endless Lament": "拉克朗（“老头”）", "The Crowbell": "鸦铃",
    "The King in the Mists": "迷雾之王", "Count Geonor": "吉恩诺伯爵（“狼王”）", "Candlemass": "烛光弥撒",
    "Rathbreaker": "瓦斯提里郊区 Boss", "Rudja, Dread Engineer": "鲁佳", "Balbala, the Traitor": "芭芭拉",
    "Kabala, Constrictor Queen": "卡巴拉（“凯斯城蛇女”）", "Zalmarath, the Colossus": "泰坦石窟巨像",
    "Tor Gul, the Defiler": "托古尔", "Jamanra, the Abomination": "贾曼拉（第二章尾王）",
    "Mighty Silverfist": "大力银拳（“猩猩”）", "Xyclucian, the Chimera": "奇美拉",
    "Ignagduk, the Bog Witch": "伊格纳杜克", "Blackjaw, the Remnant": "黑颚",
    "The Queen of Filth": "污秽女王（“流放第一御姐”）", "Ketzuli, High Priest of the Sun": "凯祖里",
    "Viper Napuatzi": "毒蛇娜普阿兹", "Doryani": "多里亚尼（第三章尾王）",
}


def zone(en):
    z = ZONES.get(en)
    if z is None:
        raise KeyError('zone ' + en)
    return '<span class="zone"><span class="zen">%s</span><span class="zzh">%s</span></span>' % (esc(en), esc(z))


def boss(en):
    z = BOSSES.get(en)
    if z is None:
        raise KeyError('boss ' + en)
    return '<span class="boss"><span class="zen">%s</span><span class="zzh">%s</span></span>' % (esc(en), esc(z))


_pat = re.compile(r'\{\{([^{}]+)\}\}|\[\[(\d+)(\|s)?\]\]')


def fmt(text):
    """{{Name}} chip · {{s:Name}} small chip · {{z:Zone}} · {{b:Boss}} · [[nodeid]] passive chip."""
    def rep(m):
        if m.group(2):
            return nchip(int(m.group(2)), small=bool(m.group(3)))
        k = m.group(1)
        if k.startswith('z:'):
            return zone(k[2:])
        if k.startswith('b:'):
            return boss(k[2:])
        if k.startswith('s:'):
            return chip(k[2:], small=True)
        return chip(k)
    return _pat.sub(rep, text)
