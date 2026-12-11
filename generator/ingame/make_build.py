# -*- coding: utf-8 -*-
"""Generate official PoE2 Build Planner *.build files (GGG developer docs -> File Formats -> Build Planner,
"Version: 1 (Experimental)") from the already validated plan in g_plan.py (imported read-only).

usage: make_build.py <generator dir> <output dir> [all]

Every id is looked up, never typed by hand:
  passives   -> "id" in GGG's passive-tree export 1.0.0  (PassiveSkills table id; loaded through treelib.py)
  gems       -> gameId   in PoB2 Data/Gems.lua            (BaseItemTypes id)
  inventory  -> id       in PoB2 Data/InventorySlots.lua  (Inventories table id)
  ascendancy -> id of the "Martial Artist" ascendancy in the same export
"""
import sys, os, io, json, re

S, OUT = sys.argv[1], sys.argv[2]
POB = os.environ.get("POB2_SRC") or os.path.expanduser("~/.cache/poe2brain/pob2/PathOfBuilding-PoE2/src")
sys.path.insert(0, S)
import g_plan as P          # noqa: E402  (read-only import)
import g_core as G          # noqa: E402
import g_gems as GG         # noqa: E402  (whole-period skill table shared with the guide)
import g_zones as Z         # noqa: E402

NL = "\n"
PREFIX = "武圣_冰刺转盾墙_28级"
FALLBACK_NAMES = []

# ----------------------------------------------------------------------------- data sources
TREE = G.TREE
TNODES = {str(_k): _v for _k, _v in G.NODES.items()}
STRING_IDS = {}
for _k, _v in TNODES.items():
    if _v.get("stringId"):
        STRING_IDS.setdefault(_v["stringId"], []).append(int(_k))
TADJ = G.ADJ

GEMS = {}
_txt = io.open(POB + "/Data/Gems.lua", encoding="utf-8").read()
for _key, _body in re.findall(r'\["(Metadata/Items/Gem[^"]*)"\] = \{(.*?)\n\t\},', _txt, re.S):
    _n = re.search(r'name = "([^"]*)"', _body)
    _g = re.search(r'gameId = "([^"]*)"', _body)
    _t = re.search(r'tagString = "([^"]*)"', _body)
    if not (_n and _g):
        continue
    tags = [x.strip() for x in (_t.group(1) if _t else "").split(",")]
    GEMS.setdefault(_n.group(1), []).append({
        "id": _g.group(1), "tags": tags, "meta": "Meta" in tags,
        "support": "/SupportGem" in _g.group(1)})
GAME_IDS = {g["id"]: (n, g) for n, gl in GEMS.items() for g in gl}

_inv = io.open(POB + "/Data/InventorySlots.lua", encoding="utf-8").read()
INV = set((a, int(b)) for a, b in re.findall(r'id = "([A-Za-z0-9]+)", slot_x = ([0-9]+)', _inv))


def find_ascendancy(name):
    hits = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("name") == name and (o.get("internalId") or o.get("id")):
                hits.append(o.get("internalId") or o["id"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(TREE.get("classes", []))
    assert len(set(hits)) == 1, hits
    return hits[0]


ASC_ID = find_ascendancy("Martial Artist")


# ----------------------------------------------------------------------------- naming helpers
def zh(en, fallback=None):
    e = G.REG.get(en)
    if e:
        i, c = e.get("i"), e.get("c")
    else:
        try:
            i, c = G.zh_names(en)
        except Exception:
            i, c = None, None
    if not i and not c:
        if fallback is None:
            raise KeyError(en)
        FALLBACK_NAMES.append(en)
        return fallback
    if i and c and i != c:
        return i + "/" + c
    return i or c


def T(en, fallback=None):
    """bilingual name: Chinese (国际服/国服 when they differ) + English"""
    return zh(en, fallback) + " " + en


def NT(nid):
    en = TNODES[str(nid)]["name"]
    try:
        d = G.node(nid)
        i, c = d.get("i"), d.get("c")
        assert d["en"] == en, (d["en"], en)
    except (KeyError, IndexError, TypeError):
        i = c = None
    if not (i or c):
        return T(en)
    z = i + "/" + c if (i and c and i != c) else (i or c)
    return z + " " + en


def gold(s):
    return "<gold>{" + s + "}"


def red(s):
    return "<red>{" + s + "}"


def colour(tag, s):
    return "<" + tag + ">{" + s + "}"


def gem_id(en, want_support):
    gl = GEMS.get(en)
    assert gl, "gem not in PoB2 Gems.lua: " + en
    ids = sorted(set(g["id"] for g in gl))
    assert len(ids) == 1, (en, ids)
    assert gl[0]["support"] == want_support, (en, gl[0])
    return ids[0]


def interval(lo, hi):
    assert isinstance(lo, int) and isinstance(hi, int) and 1 <= lo <= hi <= 100, (lo, hi)
    return [lo, hi]


# ----------------------------------------------------------------------------- passives
ATTR = {"力量": ("Strength", "red"), "敏捷": ("Dexterity", "green"), "智慧": ("Intelligence", "blue")}
HOLLOW_PALM = 64601
HOODED = "黑衣幽灵 The Hooded One"


def spend_numbers():
    """PLAN row index -> number of that point in spending order (re-spent refund points are not numbered)."""
    out, n = {}, 0
    for i, row in enumerate(P.PLAN):
        if row[0] != "R":
            n += 1
            out[i] = n
    return out, n


def passive_note(i, tree):
    kind, when, nid, attr = P.PLAN[i]
    lines = []
    lv = when if kind in ("L", "R") else P.BOOKS[when][2]
    refund_line = ("找 " + HOODED + " 洗掉 " + NT(HOLLOW_PALM) + "（只洗它 1 点），洗回来的点投这里（"
                   + "、".join(NT(n) for k, w, n, a in P.PLAN if k == "R") + "）。")
    if tree:
        nums, total = spend_numbers()
        if kind == "R":
            k = [j for j, r in enumerate(P.PLAN) if r[0] == "R"].index(i) + 1
            lines.append(gold("转盾墙时补 %d/%d" % (k, len(P.REFUND))) + "（约 %d 级）" % lv)
            lines.append(refund_line)
        else:
            lines.append(gold("第 %d 点" % nums[i]) + "（共 %d 点，约 %d 级）" % (total, lv))
    elif kind == "L":
        lines.append(gold("%d 级" % when))
    elif kind == "B":
        src, zone_en, lv = P.BOOKS[when]
        lines.append(gold("任务书 · 约 %d 级" % lv))
        lines.append("%s %s（%s）给的 +2 武器组天赋点，当普通点用。" % (P.BOOK_ZH[when], src, zone_en))
    else:
        lines.append(gold("28 级 · 洗点后补"))
        lines.append(refund_line)
    if attr:
        en, tag = ATTR[attr]
        lines.append("选 " + colour(tag, attr + " " + en))
    if nid == 10364:
        lines.append("1.0 新换的起手点：起点旁这一串 4 个攻击伤害小点共 +36%，头 4 点全拿。")
    if nid == 33463:
        lines.append("从这一点到 " + NT(P.HB) + " 的 5 个属性点全选力量：盾墙和塔盾都要力量。")
    if nid == P.HB:
        lines.append("1.0 里顶替 Serrated Edges 的点：击中稀有和传奇敌人的伤害 +50%。越早点越好，空掌后面的路直接通到它。")
        lines.append("论坛帖 view-thread/4022589 报告：非战士放盾墙时，点了任意一个带条件的击中类核心天赋且条件满足，震碎伤害约 4 倍（不叠加）。"
                     + red("未证实") + "：0.5.5 时的帖子，没有官方回复；这个点是 1.0 新天赋，按同类条件推的。只对稀有和传奇怪生效。")
    if nid == 60138:
        lines.append("上面那个论坛帖的名单里有它：条件是目标身上有异常状态。")
    if nid == HOLLOW_PALM:
        lines.append("本文先拿起点旁的 4 个攻击伤害小点，所以它是第 15 点，约 12 级。（只想最早空手：最短 13 点，11 级。）")
        lines.append("点出后" + red("脱掉长杖") + "：武器组 I 双手都空着才生效，魔符放武器组 II。杖子面板伤害（物理加元素）平均 30 以上的，可以晚几点再点。")
        lines.append(red("28 级转盾墙时洗掉") + "：只洗这 1 点，通向它的属性点留着（它们是去 " + NT(P.HB) + " 的路）。")
    elif nid in P.REFUND:
        lines.append(red("28 级转盾墙时洗掉") + "。")
    return NL.join(lines)


def build_passives(tree=False):
    """tree=False: every point appears at the level it is taken.  tree=True: the whole tree is always shown (only the
    three points refunded at the switch carry an interval); the spending order is in the first line of each note."""
    out = []
    for i, (kind, when, nid, attr) in enumerate(P.PLAN):
        e = {"id": G.NODES[nid]["stringId"]}
        if tree:
            if nid in P.REFUND:
                e["level_interval"] = interval(1, P.REFUND_LV - 1)
        else:
            lo = when if kind in ("L", "R") else P.BOOKS[when][2]
            hi = P.REFUND_LV - 1 if nid in P.REFUND else 100
            e["level_interval"] = interval(lo, hi)
        e["additional_text"] = passive_note(i, tree)
        out.append(e)
    return out


# ascendancy points: (node id, first level shown, note)
ASC_START = 11495
ASC_TRIAL1 = 22      # Trial of the Sekhemas area level; ticket from Balbala (17) or the two Deshar elites (25)
ASC_TRIAL2 = 32      # Inscribed Ultimatum drops from Xyclucian (31-32)


def build_ascendancy(tree=False):
    t1 = gold("第一次升华 · 丝克玛试炼 Trial of the Sekhemas")
    t2 = gold("第二次升华 · 混沌试炼 Trial of Chaos")
    ticket1 = "门票 " + T("Djinn Barya") + "：Balbala 掉，或 Deshar 的两只精英掉（约 25 级）。升华是白给的增强，不用为它卡进度。"
    ticket2 = "门票 " + T("Inscribed Ultimatum") + "：Chimeral Wetlands 的 Xyclucian 掉（31–32 级）。先做过丝克玛试炼，这次才算第二次升华。"
    hf = [t1,
          "获得技能 " + T("Hollow Form") + "。",
          "28 级转盾墙后，把 " + T("Shield Wall") + " 插进 Hollow Form 里用它来放：出手速度跟 Hollow Form 走，而它按武器攻速出手，所以右手要快武器。",
          "PoB2 数据：引导近战攻击，单手锤和长矛都能用；每个幻象把插在里面的近战攻击放一次；代价是攻速总降 30%、伤害总降 15%。",
          "不需要暴击球 Power Charge：1.0 起使用 Hollow Form 期间本来就拿不到暴击球。事先攒了球的话，消耗一个会一次出 3 个幻象（3 道墙），但盾墙同时最多 2 道，多出来的白放。通向这个点的小点只是过路点。",
          "格子：一开始只有 2 格（社区攻略：36 级 3 格，间章 4 格，90 级 5 格）。第一格盾墙；第二格放 " + T("Earthquake") + "（要单手锤，分身立墙后自己把墙震碎）或一颗盾墙的辅助。"]
    wm = [t2,
          "阿良文档的选择：定身（冰冻、重晕等）敌人时叠“山之教诲”，攻击伤害总增 15%、晕眩门槛总增 50%；盾墙很容易把怪砸晕。",
          "这两点可以按自己的喜好换。"]
    rows = [
        (36643, ASC_TRIAL1, NL.join([t1, "过路点，通向 " + NT(1739) + "。", ticket1])),
        (1739, ASC_TRIAL1, NL.join(hf)),
        (37604, ASC_TRIAL2, NL.join([t2, "过路点，通向 " + NT(51546) + "。", ticket2])),
        (51546, ASC_TRIAL2, NL.join(wm)),
    ]
    out = []
    for nid, lo, note in rows:
        n = TNODES[str(nid)]
        assert n.get("ascendancyName") == "Martial Artist", (nid, n.get("ascendancyName"))
        e = {"id": n["stringId"]}
        if not tree:
            e["level_interval"] = interval(lo, 100)
        e["additional_text"] = note
        out.append(e)
    # each pair must hang off the ascendancy start
    assert 36643 in TADJ[ASC_START] and 1739 in TADJ[36643], "Hollow Form Technique path"
    assert 37604 in TADJ[ASC_START] and 51546 in TADJ[37604], "Way of the Mountain path"
    assert TNODES[str(1739)]["name"] == "Hollow Form Technique" and TNODES[str(51546)]["name"] == "Way of the Mountain"
    return out


# ----------------------------------------------------------------------------- skills
def sk(en, lo, hi, note, supports=(), meta=False):
    return {"en": en, "lo": lo, "hi": hi, "note": note, "supports": list(supports), "meta": meta}


def sp(en, lo, hi, note=None):
    return {"en": en, "lo": lo, "hi": hi, "note": note}


def skill_table():
    return [
        sk("Glacial Cascade", 1, 27, [
            gold("1–27 级 · 主输出"),
            "1 级第一颗 " + T("Uncut Skill Gem") + " 学。",
            "升级：6 级换 3 级宝石（敏捷、智慧各 9）；10 级换 4 级（各 13）；18 级换 6 级（各 20）。",
            "点出 " + NT(HOLLOW_PALM) + "（第 13 个天赋点，约 11 级）后脱掉长杖，空手继续用它。空手的基础伤害只看技能宝石的等级。",
            red("28 级转盾墙后下掉") + "。",
        ], [
            sp("Concentrated Area", 7, 27, "7 级：墓里精英掉的辅助宝石切。清怪时可以先换下来。28 级拔下来留着，盾墙打 Boss 用。"),
            sp("Rage I", 9, 27, "9 级 Freythorn。第二颗红色辅助，要 10 力量。"),
        ]),
        sk("Frost Bomb", 2, 27, [
            gold("2–27 级 · 上曝露"),
            "2 级 Clearfell：Beira 正下方宝石点的技能宝石学。打 Boss 全程续着。",
            "5 级宝石版要 28 智慧，不够先不升。",
            red("28 级下掉") + "。",
        ], [
            sp("Potent Exposure", 17, 27, "17 级第二颗 2 级辅助宝石切：曝露效果更强，打冰抗高的 Boss 必备。"),
        ]),
        sk("Frozen Locus", 4, 27, [
            gold("4–27 级 · 清怪主力"),
            "4 级 The Grelwood 野外 Boss 给的 2 级宝石学。14 级用 5 级宝石升到 5 级（敏捷、智慧各 17）。",
            red("28 级下掉") + "。",
        ], [
            sp("Elemental Armament I", 4, 13, "4 级女巫小屋的辅助宝石切，先插这里清怪；打 Boss 前换到 " + T("Glacial Cascade")
               + " 上，打完换回来。14 级换成 II 后，这颗挪给 " + T("Herald of Ice") + "。"),
            sp("Ice Bite I", 8, 27, "8 级 Hunting Grounds 精英掉的辅助宝石切。"),
            sp("Elemental Armament II", 14, 27, "14 级用 2 级辅助宝石切。"),
        ]),
        sk("Pounce", 7, 100, [
            gold("7 级起 · 赶路；28 级后是起手技"),
            "3 级技能宝石学（力量、智慧各 9）。要变狼：靠武器组 II 的魔符。",
            "28 级后：跳上去砸地（猛击 Slam，能碎墙），自动给最高稀有度的敌人挂印记。",
        ], [
            sp("Mark of Siphoning", 28, 100, "28 级：回蓝。"),
            sp("Mark for Death", 28, 100, "28 级，要 2 级辅助宝石：让物理伤害破甲。"),
        ], meta=True),
        sk("Herald of Ice", 10, 27, [
            gold("10–27 级"),
            "10 级打完 Freythorn 的迷雾之王 The King in the Mists（+30 精魂）后开，占 30 精魂。",
            red("28 级关掉") + "，换 " + T("Herald of Ash") + "。",
        ], [
            sp("Magnified Area I", 11, 27, "11 级。这颗以后盾墙清怪还要用，别丢。"),
            sp("Elemental Armament I", 14, 27, "14 级从 " + T("Frozen Locus") + " 上挪过来。"),
        ]),
        sk("Infernal Cry", 10, 32, [
            gold("10 级起"),
            "多出来的 3 级技能宝石学（14 力量）。打 Boss 多一段爆发。",
            "28 级转盾墙后是第二个碎墙战吼，和熊吼交替用（冷却 8 秒）。",
            "31 级之后学了 " + T("Fortifying Cry") + " 就把它换下。",
        ]),
        sk("Ferocious Roar", 22, 100, [
            gold("22 级起 · 熊吼"),
            "7 级技能宝石学（力量、智慧各 24）。变熊的战吼，和狼扑一样靠武器组 II 的魔符。",
            "附近有敌人时立刻获得怒气（对着 Boss 吼一下直接满），之后的攻击带破甲；冷却 8 秒。",
            "28 级后是主力碎墙手段：立墙，然后吼。技能宝石升级的优先级仅次于盾墙。",
        ], [
            sp("Raging Cry", 23, 100, "23 级用 2 级辅助宝石切。"),
            sp("Tireless", 28, 100, "28 级。"),
            sp("Cooldown Recovery I", 37, 100, "37 级前后给熊吼开第三孔（打完 The Queen of Filth 之后）。"),
        ], meta=True),
        sk("Shield Wall", 28, 100, [
            gold("28 级起 · 主输出"),
            "用 Tor Gul 给的 8 级宝石学（48 力量），必须装备盾牌。三孔和所有 " + T("Gemcutter's Prism") + " 都给它。",
            "伤害只看盾牌护甲（每 15 点护甲 5–7 点物理），不吃武器。被你自己的猛击 Slam、战吼 Warcry 或 " + T("Shield Charge")
            + " 震碎时伤害总增 100%，宝石每 1% 品质再 +2%。",
            "升级：31 级换 9 级宝石（57 力量），36 级 10 级（65），41 级 11 级（74），46 级 12 级（82），52 级 13 级（92）。",
            gold("升华后") + "：把它放进 " + T("Hollow Form") + " 的第一格，出手速度跟 Hollow Form 走（按武器攻速）。辅助改插 Hollow Form 的格子（35 级前只有 2 格），这颗宝石自己的孔就闲置了。",
        ], [
            sp("Magnified Area I", 28, 28, "28 级先用这颗（从 " + T("Herald of Ice") + " 上拔）。29 级换成 II，这颗挪给 " + T("Herald of Ash")
               + "。打 Boss 换成 " + T("Concentrated Area") + "。"),
            sp("Magnified Area II", 29, 100, "29 级用 3 级辅助宝石切。清怪用；打 Boss 换成 " + T("Concentrated Area") + "。"),
            sp("Fire Attunement", 28, 100, "28 级。"),
            sp("Rapid Attacks I", 28, 39, "24 级切好存着的那颗。"),
            sp("Rapid Attacks II", 40, 100, "第四章起换上（文档配置）。"),
            sp("Close Combat I", 40, 100, "第四章起，开出第四孔后加（文档配置）。"),
        ]),
        sk("Shockwave Totem", 28, 100, [
            gold("28 级起 · 自动碎墙"),
            "找一颗 3 级以上的技能宝石学。放在目标侧面；一根 12 秒，同时只能有 1 根。",
            "它砸地算猛击 Slam，会替你把墙震碎，不占你的出手时间。砸地频率是武器攻速的一半，所以右手要快武器。",
            "伤害很低，不用追等级，也不用配伤害辅助。",
        ], [
            sp("Urgent Totems I", 28, 100, "28 级：图腾放得更快。"),
        ]),
        sk("Herald of Ash", 28, 100, [
            gold("28 级起"),
            "精魂宝石学，占 30 精魂；同时关掉 " + T("Herald of Ice") + "。",
        ], [
            sp("Magnified Area I", 29, 100, "29 级盾墙换 II 之后，把 I 挪到这里。"),
        ]),
        sk("Shield Charge", 28, 100, [
            gold("可选 · 28 级或 36 级前后"),
            "有多余的技能宝石再学：位移兼碎墙。28 级转型时没有富余，就等到 36 级前后。",
            "有锤子的话可以改学 " + T("Leap Slam") + "。",
        ]),
        sk("Fortifying Cry", 31, 100, [
            gold("31 级起"),
            "9 级技能宝石学。31 级那颗 9 级宝石只能二选一：给盾墙升级，或者学这个。学了就替掉 " + T("Infernal Cry") + "。",
            "给自己一层守护 Guard；之后盾牌攻击造成伤害时触发盾波 Shield Wave。",
        ], [
            sp("Raging Cry", 33, 100, "33 级。只有一颗就从熊吼上拔过来；有两颗就都带。"),
            sp("Brutality II", 33, 100, "33 级。"),
            sp("Enraged Warcry I", 40, 100, "第四章起（文档配置）：消耗怒气跳过战吼冷却。"),
        ]),
        sk("Scavenged Plating", 37, 100, [
            gold("37 级前后"),
            "需要第二个 +30 精魂（35 级 Ignagduk）和一颗精魂宝石（大K 在 Temple of Kopec 拿到）。击破护甲时给自己叠护甲。",
        ]),
    ]


def build_skills(include_meta):
    out = []
    for s in skill_table():
        g = GEMS[s["en"]][0]
        assert g["meta"] == s["meta"], ("meta flag mismatch", s["en"], g["tags"])
        if s["meta"] and not include_meta:
            continue
        e = {"id": gem_id(s["en"], False), "level_interval": interval(s["lo"], s["hi"]), "additional_text": NL.join(s["note"])}
        sups = []
        for x in s["supports"]:
            assert s["lo"] <= x["lo"] and x["hi"] <= s["hi"], ("support interval outside skill interval", s["en"], x)
            d = {"id": gem_id(x["en"], True), "level_interval": interval(x["lo"], x["hi"])}
            if x["note"]:
                d["additional_text"] = x["note"]
            sups.append(d)
        if sups:
            e["support_skills"] = sups
        out.append(e)
    return out


# ----------------------------------------------------------------------------- whole-period skills (no levels)
def plain(text):
    """Guide markup -> planner text: {{Name}} / {{s:Name}} become bilingual names, [[id]] passive names, tags dropped."""
    def rep(m):
        if m.group(2):
            return NT(int(m.group(2)))
        k = m.group(1)
        if k[:2] in ("z:", "b:"):
            return k[2:]
        return T(k[2:] if k.startswith("s:") else k)
    text = re.sub(r"\{\{([^{}]+)\}\}|\[\[(\d+)(?:\|s)?\]\]", rep, text)
    return re.sub(r"</?b>", "", text)


def sw_levels():
    return "，".join("%d 级 %d" % (gl, Z.attr_req(gl, 100)) for gl in range(7, 14))


def whole_use():
    down = red("转盾墙时下掉") + "。"
    return {
        "Glacial Cascade": ["点出 " + NT(HOLLOW_PALM) + " 后脱掉长杖，空手继续用它；空手的基础伤害只看技能宝石的等级。", down],
        "Frost Bomb": ["开怪第一手，打 Boss 全程续着。", down],
        "Frozen Locus": ["贴脸放下冰晶，人会自动往后跳；再用冰刺的末端把冰晶引爆。", down],
        "Herald of Ice": [red("转盾墙时关掉") + "，换成 " + T("Herald of Ash") + "。"],
        "Pounce": ["转盾墙后：跳上去砸地（猛击 Slam，能碎墙），自动给最高稀有度的敌人挂印记。"],
        "Infernal Cry": ["转盾墙后和熊吼交替着碎墙（冷却 8 秒）。"],
        "Ferocious Roar": ["附近有敌人时立刻获得怒气（对着 Boss 吼一下直接满），之后的攻击带破甲；冷却 8 秒。", "转盾墙后：先立墙，再吼。"],
        "Shield Wall": [
            "伤害只看盾牌护甲（每 15 点护甲 5–7 点物理），不吃武器。被你自己的猛击 Slam、战吼 Warcry 或 " + T("Shield Charge")
            + " 震碎时伤害总增 100%，宝石每 1% 品质再 +2%。",
            "宝石等级要的力量：" + sw_levels() + "。",
            gold("升华后") + "：把它放进 " + T("Hollow Form") + " 的第一格，出手速度跟武器攻速走。辅助改插 Hollow Form 的格子，顺序不变；这颗宝石自己的孔就闲置了。",
        ],
        "Shockwave Totem": ["放在目标侧面；一根 12 秒，同时只能有 1 根。砸地频率是武器攻速的一半，所以右手要拿快武器。"],
        "Herald of Ash": [],
        "Fortifying Cry": ["给自己一层守护 Guard；之后盾牌攻击造成伤害时触发盾波 Shield Wave。"],
        "Shield Charge": [],
        "Scavenged Plating": [],
    }


def build_skills_whole():
    """Whole-period variant: every skill and support is listed at once, in socket order, with no level_interval."""
    errs = GG.validate()
    assert not errs, errs
    use = whole_use()
    out = []
    for s in GG.SKILLS:
        en = s["en"]
        assert GEMS[en][0]["meta"] == (en in META_NAMES), ("meta flag mismatch", en)
        lines = [gold(GG.PHASE_LONG[s["phase"]]), s["role"] + "。"]
        learn = "。".join(x for x in (GG.learn_line(en), plain(s["learn"]).rstrip("。")) if x)
        if learn:
            lines.append(learn + "。")
        lines += use[en]
        e = {"id": gem_id(en, False), "additional_text": NL.join(lines)}
        sups, n = [], 0
        for k in s["picks"]:
            if not k["plan"]:
                continue
            if k["alt"]:
                head = "和上一孔换着用。"
            else:
                n += 1
                head = "第 %d 孔。" % n
            note = plain(k["note"])
            note = re.sub(r"^要第 \d 孔(?:（([^）]*)）)?[，。]?", lambda m: (m.group(1) + "。") if m.group(1) else "", note)
            t = GG.tier(k["en"])
            if t and t > 1 and "级辅助宝石" not in note:
                head += "要 %d 级未切割辅助宝石。" % t
            sups.append({"id": gem_id(k["en"], True), "additional_text": head + note})
        if sups:
            e["support_skills"] = sups
        out.append(e)
    return out


# ----------------------------------------------------------------------------- inventory hints
def build_inventory(include_meta):
    talisman = [
        gold("武器组 II：任意魔符 Talisman"),
        "变狼、变熊用（双手武器，占满一套）。3 级起在商店和掉落里留意。",
        T("Pounce") + "（7 级学，赶路；28 级后起手挂印记）和 " + T("Ferocious Roar") + "（22 级学，碎墙并把怒气拉满）都靠它变身。",
    ]
    if not include_meta:
        talisman.append("这两个是 Meta 宝石，官方攻略格式暂不支持，所以技能列表里没有它们。配法：Pounce 配 " + T("Mark of Siphoning") + " 和 "
                        + T("Mark for Death") + "（28 级）；Ferocious Roar 配 " + T("Raging Cry") + "（23 级）、" + T("Tireless")
                        + "（28 级）、" + T("Cooldown Recovery I") + "（37 级前后）。")
    rows = [
        ("Weapon1", 0, 1, 10, [
            gold("点出空掌之前（约 1–10 级）：长杖 Quarterstaff"),
            "给长杖打孔上符文。约 11 级点出 " + NT(HOLLOW_PALM) + " 就脱掉它，不必为它花大通货。"]),
        ("Weapon1", 0, 11, 27, [
            red("点出空掌之后（约 11–27 级）：空着"),
            "点了 " + NT(HOLLOW_PALM) + " 之后，武器组 I 的双手都不能拿东西。",
            "16 级在商店留一把 " + T("Winged Spear") + "（25 敏捷），28 级用。"]),
        ("Weapon1", 0, 28, 100, [
            gold("28 级起：单手锤或长矛"),
            "优先“所有近战技能等级 +#”；没有就用 " + T("Winged Spear") + "（1.7 攻速）。",
            "盾墙不吃武器伤害，白板也行。武器攻速决定 " + T("Shockwave Totem") + " 的砸地频率；升华后用 " + T("Hollow Form")
            + " 放盾墙时，出手速度也跟它走。",
            "升华后如果把 " + T("Earthquake") + " 也放进 Hollow Form（盾墙 + 震地），右手必须是单手锤：白板首选 " + T("Slim Mace") + "（1.55 攻速）。"]),
        ("Offhand1", 0, 11, 27, [
            red("点出空掌之后（约 11–27 级）：空着"),
            "空掌要求双手都不拿东西。金币从 21 级起攒着，28 级买盾、赌盾。"]),
        ("Offhand1", 0, 28, 100, [
            gold("28 级起：塔盾 Tower Shield，钱和通货都花在它身上"),
            "底材：28 级 " + T("Rampart Tower Shield") + "（42 力量），33 级 " + T("Heraldric Tower Shield") + "，36 级 "
            + T("Stone Tower Shield") + "。",
            "词缀：“+# 点护甲”和“护甲提高 #%”。开孔塞 " + T("Iron Rune") + "，" + T("Armourer's Scrap") + " 打满 20% 品质；带固定护甲的蓝盾打一颗 "
            + T("Lesser Essence of Enhancement") + "。",
            "护甲目标：28 级 200–280；第三、四章 250 以上；间章 600 以上；异界 700 约 T10，1000 以上打 T15。"]),
        ("Weapon2", 0, 3, 100, talisman),
        ("Helm1", 0, None, None, ["生命、抗性。第一章要冰抗，第二章要电抗，第三章火抗和冰抗都别是负的。"]),
        ("BodyArmour1", 0, None, None, ["生命、抗性。第一章要冰抗，第二章要电抗，第三章火抗和冰抗都别是负的。"]),
        ("Gloves1", 0, None, None, ["攻击附加物理伤害（点伤对盾墙直接生效）、近战技能等级。见到“近战技能等级 +1”的一定留，空手和盾墙都吃。"]),
        ("Boots1", 0, None, None, ["移动速度，第一章尽早找。"]),
        ("Belt1", 0, None, None, ["28 级换 " + T("Plate Belt") + "（24 级可用，自带 140–180 护甲），带电抗。"]),
        ("Amulet1", 0, None, None, ["近战技能等级、力量、抗性。" + T("Rondel of Fragility") + " 伤害高但全抗 −30%，慎用。"]),
        ("Ring1", 0, None, None, [T("Iron Ring") + "（自带 1–4 物理点伤）加抗性，第一章就开始带。"]),
        ("Ring2", 0, None, None, [T("Iron Ring") + "（自带 1–4 物理点伤）加抗性，第一章就开始带。"]),
        ("Flask1", 0, None, None, ["生命药剂：每到新一档就换（11 级换 10 级药剂，26 级换 30 级药剂），优先“恢复量”和“立即恢复”。"]),
        ("Flask1", 1, None, None, ["魔力药剂：每到新一档就换。"]),
    ]
    out = []
    for inv, x, lo, hi, lines in rows:
        assert (inv, x) in INV, ("inventory id/slot not in PoB2 InventorySlots.lua", inv, x)
        e = {"inventory_id": inv}
        if x:
            e["slot_x"] = x
        if lo is not None:
            e["level_interval"] = interval(lo, hi)
        e["additional_text"] = NL.join(lines)
        out.append(e)
    return out


def build_inventory_whole():
    """Whole-period variant: one note per slot, phases written out instead of level intervals."""
    rows = [
        ("Weapon1", 0, [
            gold("右手：按阶段换"),
            "点出 " + NT(HOLLOW_PALM) + " 之前：长杖 Quarterstaff，打孔上符文。",
            red("点出空掌之后、转盾墙之前：空着") + "。武器组 I 的双手都不能拿东西。商店见到 " + T("Winged Spear") + "（25 敏捷）留一把。",
            gold("转盾墙之后：单手锤或长矛") + "。优先“所有近战技能等级 +#”；没有就用 " + T("Winged Spear") + "（1.7 攻速）。盾墙不吃武器伤害，白板也行。",
            "武器攻速决定 " + T("Shockwave Totem") + " 的砸地频率；升华后用 " + T("Hollow Form") + " 放盾墙时，出手速度也跟它走。",
            "升华后如果把 " + T("Earthquake") + " 也放进 Hollow Form（盾墙 + 震地），右手必须是单手锤：白板首选 " + T("Slim Mace") + "（1.55 攻速）。"]),
        ("Offhand1", 0, [
            gold("左手：转盾墙之后拿塔盾 Tower Shield，钱和通货都花在它身上"),
            red("点出空掌之后、转盾墙之前：空着") + "。金币攒着，转型时买盾、赌盾。",
            "底材：21 级 " + T("Effigial Tower Shield") + "（32 力量，提前转用），28 级 " + T("Rampart Tower Shield") + "（42 力量），33 级 "
            + T("Heraldric Tower Shield") + "，36 级 " + T("Stone Tower Shield") + "。",
            "词缀：“+# 点护甲”和“护甲提高 #%”。开孔塞 " + T("Iron Rune") + "，" + T("Armourer's Scrap") + " 打满 20% 品质；带固定护甲的蓝盾打一颗 "
            + T("Lesser Essence of Enhancement") + "。",
            "护甲目标：提前转 150 以上；28 级 200–280；第三、四章 250 以上；间章 600 以上；异界 700 约 T10，1000 以上打 T15。"]),
        ("Weapon2", 0, [
            gold("武器组 II：任意魔符 Talisman"),
            "变狼、变熊用（双手武器，占满一套）。第一章就在商店和掉落里留意。",
            T("Pounce") + "（赶路；转盾墙后起手挂印记）和 " + T("Ferocious Roar") + "（把怒气拉满；转盾墙后碎墙）都靠它变身。"]),
        ("Helm1", 0, ["生命、抗性。第一章要冰抗，第二章要电抗，第三章火抗和冰抗都别是负的。"]),
        ("BodyArmour1", 0, ["生命、抗性。第一章要冰抗，第二章要电抗，第三章火抗和冰抗都别是负的。"]),
        ("Gloves1", 0, ["攻击附加物理伤害（点伤对盾墙直接生效）、近战技能等级。见到“近战技能等级 +1”的一定留，空手和盾墙都吃。"]),
        ("Boots1", 0, ["移动速度，第一章尽早找。"]),
        ("Belt1", 0, ["转盾墙时换 " + T("Plate Belt") + "（24 级可用，自带 140–180 护甲），带电抗。"]),
        ("Amulet1", 0, ["近战技能等级、力量、抗性。" + T("Rondel of Fragility") + " 伤害高但全抗 −30%，慎用。"]),
        ("Ring1", 0, [T("Iron Ring") + "（自带 1–4 物理点伤）加抗性，第一章就开始带。"]),
        ("Ring2", 0, [T("Iron Ring") + "（自带 1–4 物理点伤）加抗性，第一章就开始带。"]),
        ("Flask1", 0, ["生命药剂：每到新一档就换，优先“恢复量”和“立即恢复”。"]),
        ("Flask1", 1, ["魔力药剂：每到新一档就换。"]),
    ]
    out = []
    for inv, x, lines in rows:
        assert (inv, x) in INV, ("inventory id/slot not in PoB2 InventorySlots.lua", inv, x)
        e = {"inventory_id": inv}
        if x:
            e["slot_x"] = x
        e["additional_text"] = NL.join(lines)
        out.append(e)
    return out


# ----------------------------------------------------------------------------- document
HOW_LEVEL = "【怎么看】天赋、技能宝石、装备栏的提示按角色等级出现，鼠标悬停看备注。属性小点的备注写了选哪种属性。“任务书”是任务给的武器组天赋点，当普通点用。"
HOW_TREE = ("【怎么看】全期版，什么都不跟角色等级走。天赋：整棵树一次显示，每个点备注的第一行写着它是第几点，"
            "手上有几个天赋点（任务书给的也算）就按编号点到第几号；属性小点的备注写了选哪种属性；"
            "写着“洗掉”的那 1 个点（空掌）转盾墙时洗（它会显示到 28 级，提前洗了不用理会）。"
            "技能和辅助：每个技能备注的第一行写着阶段（冰刺期 / 盾墙期 / 全程），辅助的备注写着第几孔，有几个孔就从前往后插几颗。"
            "装备栏的备注按阶段写。")


def build_doc(include_meta, with_asc=True, tree=False):
    assert P.attrs_at(10)[0] >= 14 and P.attrs_at(7)[0] >= 10
    assert P.point_no(HOLLOW_PALM) == 15 and P.level_of(HOLLOW_PALM) == 12 and P.level_of(P.HB) == 20 and P.REFUND == [HOLLOW_PALM]
    # Shield Wall gem levels named in the notes must be wearable at that level (strength), and so must the 28 shield
    for lv, req in ((28, 48), (28, 42), (31, 57), (36, 65), (41, 74), (46, 82), (52, 92)):
        assert P.attrs_at(lv)[0] >= req, (lv, req, P.attrs_at(lv))
    d = [
        "武圣 Martial Artist（" + T("Monk") + "）开荒：1–27 级 " + T("Glacial Cascade") + "（头 4 点拿起点旁的攻击伤害，第 15 点、约 12 级点出 " + NT(HOLLOW_PALM)
        + " 后空手打，20 级点出 " + NT(P.HB) + "），28 级洗 1 点转 " + T("Shield Wall") + "。加点排到 54 级。天赋树是 1.0.0 的。",
        "",
        HOW_TREE if tree else HOW_LEVEL,
        "",
        "【28 级转型】The Dreadnought 第二遍刷到 Boss 房门口时回城：买或赌 " + T("Rampart Tower Shield") + "；找 " + HOODED
        + " 洗掉空掌这 1 点，改点 " + NT(56453) + "；武器组 I 换单手锤或长矛加塔盾；学 " + T("Shield Wall") + "、"
        + T("Shockwave Totem") + "、" + T("Herald of Ash") + "；下掉冰系的四个技能。",
        "",
        "【打 Boss】狼扑 Pounce 起手，贴脸立墙，熊吼 Ferocious Roar 震碎，再立墙用战吼震碎，然后放图腾并连点盾墙。",
        "",
        "【提前转】22–27 级也能转，技能和辅助不变：盾墙用 7 级以上的未切割技能宝石学（41 力量），盾用 " + T("Effigial Tower Shield")
        + "，洗出来的 1 点按编号往后点。",
        "",
        "【升华】第一次点 " + NT(1739) + "，把盾墙插进 " + T("Hollow Form") + " 里放，出手速度跟武器攻速走。",
        "",
    ]
    if include_meta:
        d.append("【注意】Pounce 和 Ferocious Roar 是 Meta 宝石，官方格式说明写着暂不支持。游戏里如果没显示这两个技能，照网页攻略“全期技能与辅助”一节配。"
                 if tree else "【注意】这一版把 Pounce 和 Ferocious Roar 也写进了技能列表。官方文档说 Meta 宝石暂不支持；如果加载报错，换用不含 Meta 宝石的那一版。")
    else:
        d.append("【没写进技能列表的】Pounce、Ferocious Roar、Hollow Form 是 Meta 宝石，官方格式暂不支持；配法写在武器组 II 和盾墙的备注里。")
    if not with_asc:
        d += ["", "【测试版】这一版没有写 ascendancy 字段，用来确认升华前的武僧能不能被规划器正常识别；升华点仍然列在天赋里。"]
    d += ["", "思路：大K、阿良良木夕；天赋用官方 1.0.0 天赋树数据、技能用 poe2brain 1.0 数据核对。"]
    name = "武圣 冰刺转盾墙 28级 - Martial Artist Glacial Cascade to Shield Wall"
    if tree:
        name += "（全树 · 全期版）"
    elif include_meta:
        name += "（含 Meta 宝石）"
    if not with_asc:
        name += "（无升华字段）"
    doc = {
        "name": name,
        "author": "poe2brain 校验整理（思路：大K、阿良良木夕）",
        "description": NL.join(d),
        "ascendancy": ASC_ID,
        "passives": build_passives(tree) + build_ascendancy(tree),
        "skills": build_skills_whole() if tree else build_skills(include_meta),
        "inventory_slots": build_inventory_whole() if tree else build_inventory(include_meta),
    }
    if not with_asc:
        del doc["ascendancy"]
    return doc


# ----------------------------------------------------------------------------- validation
COLOURS = set("red orange yellow green blue indigo violet black white grey bronze silver gold unique".split())
FONTS = set("r b i u s m l".split())


def check_markup(text, where, errs):
    """<tag>{ text } with balanced braces; no stray braces or angle brackets."""
    depth = 0
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "<":
            j = text.find(">", i)
            if j < 0:
                errs.append(where + ": unclosed <"); return
            tag = text[i + 1:j]
            if not (tag in COLOURS or tag in FONTS or re.match(r"rgb\([0-9]+, ?[0-9]+, ?[0-9]+\)$", tag)):
                errs.append(where + ": unknown tag <" + tag + ">")
            if text[j + 1:j + 2] != "{":
                errs.append(where + ": tag <" + tag + "> not followed by {")
            depth += 1
            i = j + 2
            continue
        if ch == "{":
            errs.append(where + ": stray {")
        if ch == "}":
            depth -= 1
            if depth < 0:
                errs.append(where + ": stray }"); return
        if ch == ">":
            errs.append(where + ": stray >")
        i += 1
    if depth:
        errs.append(where + ": unbalanced braces")


def check_interval(v, where, errs):
    if isinstance(v, bool) or not (isinstance(v, int) or isinstance(v, list)):
        errs.append(where + ": level_interval must be uint or array of uint"); return
    if isinstance(v, list):
        if len(v) != 2 or any(isinstance(x, bool) or not isinstance(x, int) or x < 0 for x in v):
            errs.append(where + ": level_interval must hold 2 uints: %r" % (v,)); return
        if v[0] > v[1] or v[1] > 100:
            errs.append(where + ": bad range %r" % (v,))


def check_schema(doc):
    """Structure per the official Build Planner docs (Build / BuildPassive / BuildSkill / BuildSupport / BuildInventorySlot)."""
    errs = []
    allowed = {"name", "author", "link", "description", "ascendancy", "passives", "skills", "inventory_slots"}
    if not isinstance(doc, dict):
        return ["root must be an object"]
    for k in doc:
        if k not in allowed:
            errs.append("unknown root key " + k)
    if not (isinstance(doc.get("name"), str) and doc["name"]):
        errs.append("name must be a non-empty string")
    for k in ("author", "link", "description", "ascendancy"):
        if k in doc and not isinstance(doc[k], str):
            errs.append(k + " must be a string")

    def text(o, where):
        if "additional_text" in o:
            if not isinstance(o["additional_text"], str):
                errs.append(where + ": additional_text must be a string")
            else:
                check_markup(o["additional_text"], where, errs)

    for i, p in enumerate(doc.get("passives", [])):
        w = "passives[%d]" % i
        if isinstance(p, str):
            continue
        if not isinstance(p, dict) or not isinstance(p.get("id"), str) or not p["id"]:
            errs.append(w + ": needs id"); continue
        for k in p:
            if k not in ("id", "level_interval", "weapon_set", "additional_text"):
                errs.append(w + ": unknown key " + k)
        if "weapon_set" in p and p["weapon_set"] not in (0, 1, 2):
            errs.append(w + ": weapon_set must be 0..2")
        if "level_interval" in p:
            check_interval(p["level_interval"], w, errs)
        text(p, w)
    for i, s in enumerate(doc.get("skills", [])):
        w = "skills[%d]" % i
        if isinstance(s, str):
            continue
        if not isinstance(s, dict) or not isinstance(s.get("id"), str) or not s["id"]:
            errs.append(w + ": needs id"); continue
        for k in s:
            if k not in ("id", "level_interval", "additional_text", "support_skills"):
                errs.append(w + ": unknown key " + k)
        if "level_interval" in s:
            check_interval(s["level_interval"], w, errs)
        text(s, w)
        for j, x in enumerate(s.get("support_skills", [])):
            ww = w + ".support_skills[%d]" % j
            if isinstance(x, str):
                continue
            if not isinstance(x, dict) or not isinstance(x.get("id"), str) or not x["id"]:
                errs.append(ww + ": needs id"); continue
            for k in x:
                if k not in ("id", "level_interval", "additional_text"):
                    errs.append(ww + ": unknown key " + k)
            if "level_interval" in x:
                check_interval(x["level_interval"], ww, errs)
            text(x, ww)
    for i, s in enumerate(doc.get("inventory_slots", [])):
        w = "inventory_slots[%d]" % i
        if not isinstance(s, dict) or not isinstance(s.get("inventory_id"), str) or not s["inventory_id"]:
            errs.append(w + ": needs inventory_id"); continue
        for k in s:
            if k not in ("inventory_id", "slot_x", "slot_y", "level_interval", "unique_name", "additional_text"):
                errs.append(w + ": unknown key " + k)
        for k in ("slot_x", "slot_y"):
            if k in s and (isinstance(s[k], bool) or not isinstance(s[k], int) or s[k] < 0):
                errs.append(w + ": " + k + " must be uint")
        if "level_interval" in s:
            check_interval(s["level_interval"], w, errs)
        text(s, w)
    return errs


def shown(o, L):
    lo, hi = o.get("level_interval", [0, 100])
    return lo <= L <= hi


def check_ids(doc, include_meta):
    errs = []
    if doc.get("ascendancy", ASC_ID) != ASC_ID:
        errs.append("ascendancy id")
    seen = set()
    for p in doc["passives"]:
        if p["id"] not in STRING_IDS:
            errs.append("passive id not in the tree export: " + p["id"])
        elif len(STRING_IDS[p["id"]]) != 1:
            errs.append("ambiguous stringId: " + p["id"])
        if p["id"] in seen:
            errs.append("duplicate passive id: " + p["id"])
        seen.add(p["id"])
    seen = set()
    for s in doc["skills"]:
        if s["id"] in seen:
            errs.append("duplicate skill id: " + s["id"])
        seen.add(s["id"])
        if s["id"] not in GAME_IDS:
            errs.append("skill id not in Gems.lua: " + s["id"]); continue
        n, g = GAME_IDS[s["id"]]
        if g["support"]:
            errs.append("support used as skill: " + n)
        if g["meta"] and not include_meta:
            errs.append("meta gem in the no-meta file: " + n)
        sub = set()
        for x in s.get("support_skills", []):
            if x["id"] in sub:
                errs.append("duplicate support in " + n + ": " + x["id"])
            sub.add(x["id"])
            if x["id"] not in GAME_IDS:
                errs.append("support id not in Gems.lua: " + x["id"]); continue
            if not GAME_IDS[x["id"]][1]["support"]:
                errs.append("non-support in support_skills of " + n + ": " + x["id"])
    for s in doc["inventory_slots"]:
        if (s["inventory_id"], s.get("slot_x", 0)) not in INV:
            errs.append("inventory slot unknown: %s/%s" % (s["inventory_id"], s.get("slot_x", 0)))
    return errs


def check_levels(doc):
    """What the planner shows at each level (inclusive bounds) must equal the validated plan, stay connected and fit the points."""
    errs = []
    sid_of = {G.NODES[n]["stringId"]: n for _, _, n, _ in P.PLAN}
    plan_entries = [p for p in doc["passives"] if p["id"] in sid_of]
    asc_entries = [p for p in doc["passives"] if p["id"] not in sid_of]
    if len(plan_entries) != len(P.PLAN):
        errs.append("plan entries %d != %d" % (len(plan_entries), len(P.PLAN)))
    for L in range(1, 101):
        vis = set(sid_of[p["id"]] for p in plan_entries if shown(p, L))
        want = set(P.allocated_until(L))
        if vis != want:
            errs.append("level %d: shown != plan (%s)" % (L, sorted(vis ^ want)))
        seen = {P.START}; stack = [P.START]
        while stack:
            u = stack.pop()
            for v in G.ADJ[u]:
                if v in vis and v not in seen:
                    seen.add(v); stack.append(v)
        if seen - {P.START} != vis:
            errs.append("level %d: not connected to the class start: %s" % (L, sorted(vis - seen)))
        books = sum(1 for b in P.BOOKS.values() if b[2] <= L)
        pts = min(L, 54) - 1 + 2 * books
        if len(vis) != pts:
            errs.append("level %d: %d nodes shown but %d points available" % (L, len(vis), pts))
    return errs, len(plan_entries), len(asc_entries)


def check_tree(doc):
    """Whole-tree file: everything is shown at every level, minus the three refunded points from the switch level on;
    the numbers in the notes must be 1..N in a spending order that never leaves the tree disconnected."""
    errs = []
    sid_of = {G.NODES[n]["stringId"]: n for _, _, n, _ in P.PLAN}
    plan_entries = [p for p in doc["passives"] if p["id"] in sid_of]
    asc_entries = [p for p in doc["passives"] if p["id"] not in sid_of]
    if len(plan_entries) != len(P.PLAN):
        errs.append("plan entries %d != %d" % (len(plan_entries), len(P.PLAN)))
    everything = set(n for _, _, n, _ in P.PLAN)
    for L in range(1, 101):
        vis = set(sid_of[p["id"]] for p in plan_entries if shown(p, L))
        want = everything if L < P.REFUND_LV else everything - set(P.REFUND)
        if vis != want:
            errs.append("level %d: shown != whole tree (%s)" % (L, sorted(vis ^ want)))
        seen = {P.START}; stack = [P.START]
        while stack:
            u = stack.pop()
            for v in G.ADJ[u]:
                if v in vis and v not in seen:
                    seen.add(v); stack.append(v)
        if seen - {P.START} != vis:
            errs.append("level %d: not connected to the class start: %s" % (L, sorted(vis - seen)))
    for p in asc_entries:
        if "level_interval" in p:
            errs.append("ascendancy point with an interval in the whole-tree file: " + p["id"])
    numbered = []
    for p in plan_entries:
        m = re.match(r"<gold>\{第 ([0-9]+) 点\}", p["additional_text"])
        if m:
            numbered.append((int(m.group(1)), sid_of[p["id"]]))
        elif not p["additional_text"].startswith("<gold>{转盾墙时补 "):
            errs.append("no order number: " + p["id"])
    numbered.sort()
    if [n for n, _ in numbered] != list(range(1, len(numbered) + 1)):
        errs.append("order numbers are not 1..%d" % len(numbered))
    alloc = {P.START}
    for n, nid in numbered:
        if not (G.ADJ[nid] & alloc):
            errs.append("point %d (%d) does not touch an earlier point" % (n, nid))
        alloc.add(nid)
    pts = 54 - 1 + 2 * len(P.BOOKS)
    if len(numbered) != pts:
        errs.append("%d numbered points but %d points available at level 54" % (len(numbered), pts))
    return errs, len(plan_entries), len(asc_entries)


def check_whole(doc):
    """Whole-period file: nothing in skills, supports or inventory depends on the level; the content equals g_gems."""
    errs = []
    for s in doc["skills"]:
        if "level_interval" in s:
            errs.append("skill with an interval: " + s["id"])
        if len(s.get("support_skills", [])) > 5:
            errs.append("more than 5 supports: " + s["id"])
        for x in s.get("support_skills", []):
            if "level_interval" in x:
                errs.append("support with an interval: " + x["id"])
    got = [(GAME_IDS[s["id"]][0], [GAME_IDS[x["id"]][0] for x in s.get("support_skills", [])]) for s in doc["skills"]]
    want = [(s["en"], [k["en"] for k in s["picks"] if k["plan"]]) for s in GG.SKILLS]
    if got != want:
        errs.append("skills differ from g_gems: %r" % ([g for g in got if g not in want],))
    seen = set()
    for s in doc["inventory_slots"]:
        key = (s["inventory_id"], s.get("slot_x", 0))
        if "level_interval" in s:
            errs.append("inventory slot with an interval: %s/%s" % key)
        if key in seen:
            errs.append("inventory slot listed twice: %s/%s" % key)
        seen.add(key)
    return errs


EXPECT = {
    13: {"Glacial Cascade": ["Concentrated Area", "Rage I"], "Frozen Locus": ["Elemental Armament I", "Ice Bite I"], "Frost Bomb": [],
         "Herald of Ice": ["Magnified Area I"], "Pounce": [], "Infernal Cry": []},
    21: {"Glacial Cascade": ["Concentrated Area", "Rage I"], "Frozen Locus": ["Elemental Armament II", "Ice Bite I"],
         "Frost Bomb": ["Potent Exposure"], "Herald of Ice": ["Elemental Armament I", "Magnified Area I"], "Pounce": [], "Infernal Cry": []},
    27: {"Glacial Cascade": ["Concentrated Area", "Rage I"], "Frozen Locus": ["Elemental Armament II", "Ice Bite I"],
         "Frost Bomb": ["Potent Exposure"], "Herald of Ice": ["Elemental Armament I", "Magnified Area I"],
         "Ferocious Roar": ["Raging Cry"], "Pounce": [], "Infernal Cry": []},
    28: {"Shield Wall": ["Magnified Area I", "Fire Attunement", "Rapid Attacks I"], "Shockwave Totem": ["Urgent Totems I"],
         "Ferocious Roar": ["Raging Cry", "Tireless"], "Infernal Cry": [], "Pounce": ["Mark of Siphoning", "Mark for Death"],
         "Herald of Ash": [], "Shield Charge": []},
    39: {"Shield Wall": ["Magnified Area II", "Fire Attunement", "Rapid Attacks I"],
         "Ferocious Roar": ["Tireless", "Raging Cry", "Cooldown Recovery I"], "Fortifying Cry": ["Raging Cry", "Brutality II"],
         "Pounce": ["Mark of Siphoning", "Mark for Death"], "Shockwave Totem": ["Urgent Totems I"], "Shield Charge": [],
         "Herald of Ash": ["Magnified Area I"], "Scavenged Plating": []},
    54: {"Shield Wall": ["Magnified Area II", "Fire Attunement", "Rapid Attacks II", "Close Combat I"],
         "Fortifying Cry": ["Raging Cry", "Brutality II", "Enraged Warcry I"],
         "Ferocious Roar": ["Tireless", "Raging Cry", "Cooldown Recovery I"], "Pounce": ["Mark of Siphoning", "Mark for Death"],
         "Shockwave Totem": ["Urgent Totems I"], "Herald of Ash": ["Magnified Area I"], "Scavenged Plating": [],
         "Shield Charge": []},   # Shield Charge is the optional extra kept from chapter 3
}
META_NAMES = {"Pounce", "Ferocious Roar"}


def setup_at(doc, L):
    out = {}
    for s in doc["skills"]:
        if shown(s, L):
            out[GAME_IDS[s["id"]][0]] = sorted(GAME_IDS[x["id"]][0] for x in s.get("support_skills", []) if shown(x, L))
    return out


def check_setups(doc, include_meta):
    errs = []
    for L, want in EXPECT.items():
        want = {k: sorted(v) for k, v in want.items() if include_meta or k not in META_NAMES}
        got = setup_at(doc, L)
        if got != want:
            errs.append("level %d setup differs: got %r want %r" % (L, got, want))
    return errs


def timeline(doc):
    lines = []
    prev = None
    for L in range(1, 61):
        cur = setup_at(doc, L)
        if cur != prev:
            lines.append("  L%-3d " % L + "; ".join("%s [%s]" % (k, ", ".join(v)) for k, v in cur.items()))
        prev = cur
    return lines


def write(doc, fname):
    path = os.path.join(OUT, fname)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return path


def main():
    problems, _ = P.validate()
    print("g_plan.validate() problems:", problems)
    assert not problems
    print("ascendancy id:", ASC_ID)
    results = []
    # The whole-period file is the one that is published. The older level-by-level variants and the test variants
    # without the ascendancy field are only written when a third argument "all" is given.
    variants = ((True, True, True, "_全树"),)
    if len(sys.argv) > 3 and sys.argv[3] == "all":
        variants += ((False, True, False, ""), (True, True, False, "_含Meta宝石"), (True, False, False, "_含Meta宝石_无升华字段"),
                     (True, False, True, "_全树_无升华字段"))
    for include_meta, with_asc, tree, suffix in variants:
        doc = build_doc(include_meta, with_asc, tree)
        path = write(doc, PREFIX + suffix + ".build")
        raw = io.open(path, "rb").read()
        assert not raw.startswith(b"\xef\xbb\xbf"), "BOM"
        back = json.loads(raw.decode("utf-8"))
        assert back == doc
        e1 = check_schema(back)
        e2 = check_ids(back, include_meta)
        e3, n_plan, n_asc = check_tree(back) if tree else check_levels(back)
        e4 = check_whole(back) if tree else check_setups(back, include_meta)
        longest = max(len(o.get("additional_text", "")) for sec in ("passives", "skills", "inventory_slots") for o in back[sec])
        print("=" * 100)
        print(path)
        print("  bytes %d | passives %d (plan %d + ascendancy %d) | skills %d | supports %d | inventory %d | longest note %d chars | description %d chars"
              % (len(raw), len(back["passives"]), n_plan, n_asc, len(back["skills"]),
                 sum(len(s.get("support_skills", [])) for s in back["skills"]), len(back["inventory_slots"]), longest, len(back["description"])))
        for label, errs in (("schema", e1), ("ids", e2), ("levels", e3), ("setups", e4)):
            print("  %-7s %s" % (label, "OK" if not errs else "FAIL"))
            for x in errs[:12]:
                print("      -", x)
        print("  skill timeline (what is shown when):")
        for ln in timeline(back):
            print(ln)
        results.append((path, e1 + e2 + e3 + e4))
    print("=" * 100)
    print("names that fell back to hand-written Chinese:", sorted(set(FALLBACK_NAMES)))
    bad = [p for p, e in results if e]
    print("RESULT:", "ALL CHECKS PASSED" if not bad else "FAILED: %s" % bad)


main()
