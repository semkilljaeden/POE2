# -*- coding: utf-8 -*-
"""Zone names (poe2db.tw: tw page = international realm, cn page = China realm) + computed data tables."""
import math
import g_core
from g_core import esc

# en: (国际服简体, 国服, base area level)
ZONES = {
    "The Riverbank": ("河岸", "污流河畔", 1), "Clearfell": ("皆伐", "克里费尔", 2),
    "Clearfell Encampment": ("皆伐营地", "克里费尔营地", None), "Mud Burrow": ("泥沼陋居", "泥穴", 3),
    "The Grelwood": ("葛瑞尔林", "韧木森林", 4), "The Red Vale": ("赤谷", "红谷", 5),
    "The Grim Tangle": ("缠缚阴林", "阴森网道", 6), "Cemetery of the Eternals": ("不朽帝国之墓", "永恒园林", 7),
    "Mausoleum of the Praetor": ("政务官陵墓", "执政官的地宫", 8), "Tomb of the Consort": ("配偶的墓室", "伴侣寝宫", 8),
    "Hunting Grounds": ("猎场", "猎场", 10), "Freythorn": ("弗雷索恩", "茂棘深林", 11),
    "Ogham Farmlands": ("奥格姆农地", "欧甘农地", 12), "Ogham Village": ("奥格姆村", "欧甘村庄", 13),
    "The Manor Ramparts": ("宅第壁垒", "庄园城壁", 14), "Ogham Manor": ("奥格姆宅第", "欧甘庄园", 15),
    "Vastiri Outskirts": ("瓦斯提里郊区", "瓦斯提里外沿", 16), "Mawdun Quarry": ("莫顿挖石场", "莫丹采石场", 17),
    "Mawdun Mine": ("莫顿矿坑", "莫丹矿场", 18), "Traitor's Passage": ("叛徒之路", "叛徒小径", 19),
    "The Halani Gates": ("哈拉妮关口", "哈拉尼之门", 20), "Mastodon Badlands": ("乳齿象恶地", "长毛象荒原", 21),
    "The Bone Pits": ("骨坑", "遗迹深坑", 22), "Keth": ("凯斯城", "克斯", 23), "The Lost City": ("失落之城", "失落之城", 24),
    "Buried Shrines": ("掩埋神殿", "掩埋的殿堂", 25), "Valley of the Titans": ("泰坦之谷", "巨人之谷", 26),
    "The Titan Grotto": ("泰坦石窟", "巨人石窟", 27), "Deshar": ("戴斯哈", "德莎尔", 28),
    "Path of Mourning": ("悼念之路", "怀念之阶", 29), "The Spires of Deshar": ("戴斯哈尖塔", "德莎尔的高塔", 30),
    "The Dreadnought": ("无畏队", "无畏战车", 31), "Trial of the Sekhemas": ("丝克玛试炼", "丝克玛试炼", 22),
    "Sandswept Marsh": ("风沙沼泽", "飞沙沼泽", 33), "Ziggurat Encampment": ("高地神塔营地", "金字塔营地", None),
    "Jungle Ruins": ("丛林遗迹", "丛林废墟", 34), "The Venom Crypts": ("剧毒墓穴", "蛇毒地窟", 35),
    "Infested Barrens": ("感染荒地", "滋孽荒原", 35), "Chimeral Wetlands": ("龙蜥湿地", "幻缈湿地", 36),
    "Jiquani's Machinarium": ("吉卡尼的机械迷城", "佳华尼的机械迷城", 37),
    "Jiquani's Sanctum": ("吉卡尼的圣域", "佳华尼的密殿", 38), "The Matlan Waterways": ("玛特兰水道", "马特兰水道", 39),
    "The Azak Bog": ("阿札克泥沼", "阿扎卡泥沼", 40), "The Drowned City": ("淹没之城", "淹没之城", 40),
    "The Molten Vault": ("熔岩宝库", "熔火宝库", 41), "Apex of Filth": ("污垢顶峰", "污秽巅峰", 41),
    "Temple of Kopec": ("科佩克神殿", "科佩克之殿", 42), "Utzaal": ("奥札尔", "乌扎尔", 43),
    "Aggorat": ("阿戈拉", "阿戈拉特", 44), "The Black Chambers": ("漆黑密室", "暗胧殿堂", 45),
    "The Trial of Chaos": ("混沌试炼", "混沌试炼", 38),
    "Kingsmarch": ("金司马区", "君锋镇", 53), "Isle of Kin": ("金氏岛", "亲眷岛", 46),
    "Volcanic Warrens": ("火山迷窟", "熔火院落", 47), "Kedge Bay": ("凯吉湾", "落锚湾", 46),
    "Journey's End": ("旅程之末", "旅途终点", 47), "Whakapanu Island": ("瓦卡帕努岛", "瓦卡帕努岛", 46),
    "Singing Caverns": ("吟谣洞窟", "冥曲洞窟", 47), "Eye of Hinekora": ("悉妮蔻拉之眼", "辛格拉之眼", 46),
    "Halls of the Dead": ("亡者之殿", "亡者之境", 47), "Trial of the Ancestors": ("祖灵的试炼", "命运试炼", 51),
    "Abandoned Prison": ("废弃监狱", "废弃监牢", 46), "Solitary Confinement": ("单独禁闭室", "遗世监禁", 47),
    "Shrike Island": ("伯劳鸟之岛", "百舌岛", 46), "Arastas": ("阿拉塔斯", "阿拉斯塔", 52),
    "The Excavation": ("挖掘", "挖掘场", 52), "Ngakanu": ("尼加卡努", "纳卡努", 53),
    "Heart of the Tribe": ("部族之心", "部族之心", 53), "Plunder's Point": ("掠夺者之角", "掠夺点", 53),
}
# bosses: English is authoritative; the Chinese here is only how the video / guides refer to them
BOSSES = {
    "The Bloated Miller": "河岸 Boss", "Beira of the Rotten Pack": "视频叫“冰女”", "The Devourer": "吞噬兽",
    "The Brambleghast": "葛瑞尔林野外 Boss", "The Rust King": "赤谷 Boss", "Lachlann of Endless Lament": "视频叫“老头”",
    "The Crowbell": "鸦铃", "The King in the Mists": "迷雾之王，视频叫“打精魂”", "Count Geonor": "视频叫“狼王”",
    "Candlemass": "烛光弥撒", "Rathbreaker": "第二章第一张图 Boss", "Rudja": "鲁佳",
    "Balbala, the Traitor": "芭芭拉", "Kabala, Constrictor Queen": "视频叫“凯斯城蛇女”",
    "Zalmarath, the Colossus": "泰坦石窟 Boss", "Tor Gul, the Defiler": "戴斯哈尖塔 Boss",
    "Jamanra, the Abomination": "第二章尾王", "Mighty Silverfist": "视频叫“猩猩”",
    "Xyclucian, the Chimera": "龙蜥湿地 Boss", "Ignagduk, the Bog Witch": "阿札克泥沼 Boss",
    "Blackjaw, the Remnant": "机械迷城 Boss", "The Queen of Filth": "视频叫“流放第一御姐”",
    "Ketzuli, High Priest of the Sun": "科佩克神殿 Boss", "Viper Napuatzi": "奥札尔 Boss", "Doryani": "第三章尾王",
}


def zone(en, lv=True):
    zi, zc, al = ZONES[en]
    names = ('<span class="zh">%s</span>' % esc(zi)) if zi == zc else (
        '<span class="zh"><span class="zi">%s</span><span class="zc">%s</span></span>' % (esc(zi), esc(zc)))
    alv = ('<span class="alv">区域 %d</span>' % al) if (al and lv) else ''
    return '<span class="zone"><span class="zen">%s</span>%s%s</span>' % (esc(en), names, alv)


def zone_block(en):
    zi, zc, al = ZONES[en]
    names = esc(zi) if zi == zc else '<span class="zi">%s</span><span class="zc">%s</span>' % (esc(zi), esc(zc))
    alv = (' · 区域 %d' % al) if al else ''
    return '<span class="zen">%s</span><span class="zsub">%s%s</span>' % (esc(en), names, alv)


def boss(en):
    return '<span class="boss"><span class="zen">%s</span><span class="bzh">%s</span></span>' % (esc(en), esc(BOSSES[en]))


g_core.zone = lambda en: zone(en, lv=False)
g_core.boss = boss

# ---------------- computed tables (formulas verified against PoB2 source bundled with poe2brain) ----------------
GEM_REQ_LEVEL = {1: 1, 2: 3, 3: 6, 4: 10, 5: 14, 6: 18, 7: 22, 8: 26, 9: 31, 10: 36, 11: 41, 12: 46, 13: 52, 14: 58,
                 15: 64, 16: 66, 17: 72, 18: 78, 19: 84, 20: 90}


def attr_req(gem_level, pct):
    """PoB2 calcLib.getGemStatRequirement: uses the gem's REQUIRED CHARACTER LEVEL."""
    L = GEM_REQ_LEVEL[gem_level]
    req = math.floor((5 + (L - 3) * 1.7) * (pct / 100.0) ** 0.9 + 0.5) + 4
    return 0 if req < 8 else req


# Shield Wall per gem level: (base phys min, max, attack damage multiplier %)
SHIELD_WALL = {7: (26, 38, 108), 8: (30, 45, 115), 9: (35, 53, 121), 10: (40, 60, 128), 11: (45, 68, 136),
               12: (51, 76, 144), 13: (57, 85, 153), 14: (63, 94, 162)}


def shield_wall_base(gem_level, armour):
    a, b, _ = SHIELD_WALL[gem_level]
    k = armour // 15
    return a + 5 * k, b + 7 * k


HOLLOW_PALM = {1: (11, 17), 2: (18, 27), 3: (27, 41), 4: (37, 55), 5: (47, 70), 6: (57, 86), 7: (67, 100),
               8: (78, 117), 9: (88, 132), 10: (99, 148)}
# white-base quarterstaves: name -> (zh, drop level, min, max)
STAVES = [("Wrapped Quarterstaff", "裹布细杖", 1, 7, 12), ("Long Quarterstaff", "加长细杖", 4, 9, 18),
          ("Gothic Quarterstaff", "歌德细杖", 11, 16, 26), ("Crescent Quarterstaff", "新月细杖", 20, 19, 39),
          ("Steelpoint Quarterstaff", "钢尖细杖", 28, 28, 51)]
# tower shields: en, zh, level req, str req, base armour
SHIELDS = [("Braced Tower Shield", "加固塔盾", 12, 19, 50), ("Barricade Tower Shield", "障壁塔盾", 16, 25, 62),
           ("Effigial Tower Shield", "灵像塔盾", 21, 32, 76), ("Rampart Tower Shield", "壁垒塔盾", 28, 42, 96),
           ("Heraldric Tower Shield", "纹章塔盾", 33, 48, 111), ("Stone Tower Shield", "岩石塔盾", 36, 52, 119),
           ("Crucible Tower Shield", "熔炉塔盾", 45, 64, 145), ("Ancestor Tower Shield", "先祖塔盾", 50, 71, 160),
           ("Bulwark Tower Shield", "堡垒塔盾", 54, 77, 171)]
