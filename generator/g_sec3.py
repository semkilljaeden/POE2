# -*- coding: utf-8 -*-
"""Sections: Act 3, Act 4, passive tree figures, gear, bosses, glossary, verification + sources."""
from g_core import fmt, esc, chip, nchip, node, REG, zh_names, _img, NODES, asc_tip
from g_html import callout, ul, ol, p, setup, table, zcard, figure
from g_tree import tree_svg
import g_zones as Z
import g_plan as P


def sec_act3():
    h = [p('第三章开始就是 大K 说的“一路大力砖飞”。要操心的只剩两件事：<b>等级别掉队</b>（通关第三章至少 38 级半），以及把新拿到的三孔、棱镜、9 级以上技能宝石继续堆到盾墙上。时间对应视频第三章（P3）。')]
    h.append(setup('第三章技能组', [
        ('Shield Wall', ['Magnified Area II', 'Fire Attunement', 'Rapid Attacks I'], '打 Boss 把增幅光环换成 {{s:Concentrated Area}}；31 级升 9 级，36 级升 10 级'),
        ('Ferocious Roar', ['Tireless', 'Raging Cry', 'Cooldown Recovery I'], '第三孔在污秽女王前后开'),
        ('Fortifying Cry', ['Raging Cry', 'Brutality II'], '31 级可学，替掉 Infernal Cry 的位置'),
        ('Pounce', ['Mark of Siphoning', 'Mark for Death'], ''),
        ('Shockwave Totem', ['Urgent Totems I'], ''),
        ('Shield Charge', [], '36 级前后有多余宝石就学；有锤子可以改学 {{s:Leap Slam}}'),
        ('Herald of Ash', ['Magnified Area I'], ''),
        ('Scavenged Plating', [], '拿到第二个 +30 精魂后开：击破护甲给自己叠护甲'),
    ], '文档里 Ferocious Roar 和 Fortifying Cry 各带一颗 {{s:Raging Cry}}；视频里 大K 只有一颗，是从熊吼上拔下来挪给坚韧之吼的。有两颗就都带。升华后盾墙放进 {{s:Hollow Form}}：35 级前只有 2 格，36 级开第 3 格，表里放不下的辅助先收着；两种放法见“28 级转型与技能搭配”。'))
    h.append(zcard(["Sandswept Marsh"], '28 → 29', 'P3 00:00–03:00', [
        '上一章无畏队掉的 3 级辅助宝石在这里切掉。',
        '本赛季这张图有一个三孔奖励，大K 的经验是在地图靠下的位置。',
        '29、30 级这两点点 [[58182|s]] 和 [[7344|s]]（击杀回 3% 生命）。大K 也是升到 29 级时花 2 点拿下的，他说点了以后肉度明显上来。',
    ], pts=[29], gems=[
        '3 级辅助宝石切 {{Magnified Area II}}。大K 手滑切成了 {{s:Fortress I}}（把墙变成一圈，但伤害更低），别学。',
    ], tips=[
        '清怪：立墙后熊吼和战吼交替；怪多就把图腾放在怪堆<b>侧面</b>。',
        '捡到物理点伤只有 1–3 的戒指不值得换。',
    ]))
    h.append(zcard(["Jungle Ruins", "The Venom Crypts"], '29 → 30', 'P3 03:00–07:00', [
        '大K 的背图法：传送点正下方是 {{z:The Venom Crypts}} 入口，再往下是 {{b:Mighty Silverfist}}。',
        '顺序：先打银拳（书 +2 点）→ 回头进剧毒墓穴 → 打完直接出在下一张图入口旁。',
        '毒药任务三选一：选<b>晕眩门槛 +25%</b>（大K 和阿良都选它）。',
    ], pts=[30], books=[5], gems=[
        '捡到的 {{Gemcutter\'s Prism}} 继续砸盾墙。',
        '第二个三孔留给 31 级的 {{s:Fortifying Cry}}。',
    ], tips=[
        '29 级打 34 级的图已经亏经验了：深渊、赛季玩法、精英怪全部打掉补级。',
        '集中范围和增幅光环来回切虽然麻烦，但 Boss 战差别很大。',
        '任务箭头指向的光点附近基本就是下一张图入口；地图可以用方向键平移着看。',
    ]))
    h.append(zcard(["Infested Barrens", "Chimeral Wetlands"], '30 → 32', 'P3 07:00–13:00', [
        '龙蜥湿地尽量升到 32 级（32 级起可以低地图 5 级）。',
        '打 {{b:Xyclucian, the Chimera}}：掉混沌试炼的门票 {{s:Inscribed Ultimatum}}。',
    ], pts=[31, 32], boss=[
        '放图腾 → 立墙 → 吼，把它砸晕；出手慢了它会飞起来，多等一轮。',
    ], gems=[
        '31 级有 9 级技能宝石：优先升盾墙；第二颗学 {{Fortifying Cry}}。',
    ], tips=[
        '升华顺序：先去第二章做丝克玛试炼（Balbala 的门票），再做混沌试炼，这样混沌试炼给的是第二次升华。直接做混沌试炼只算第一次。',
        '大K：攻速够快的话，不靠战吼、光靠图腾也能把墙碎得很勤。',
    ]))
    h.append(zcard(["Jiquani's Machinarium", "Jiquani's Sanctum", "The Matlan Waterways"], '32 → 34', 'P3 13:00–20:00', [
        '机械迷城打 {{b:Blackjaw, the Remnant}}：永久 +10% 火焰抗性。',
        '圣域是 38 级图，水道是 39 级图：分别至少 32、33 级再进。',
        '保险箱、赛季玩法都开，给经验也给通货。',
    ], pts=[33, 34], tips=[
        '大K 的经验：低地图 6 级还能吃八成多经验，低 7 级就掉到一半左右。可以超一级，别超两级。',
        '他戴着 −30% 抗性的项链在这几张图被元素伤害秒了好几次。抗性是正的会舒服很多。',
        '200 多护甲的盾足够打到间章，中途见到更好的再换。',
        '大K 在 31–33 级点的是 [[20916|s]]（他说“往下把下面的攻伤拿了”）。1.0 里它的致盲没了，新路线也不经过那边，本文这几级改点 [[27513|s]] 和 [[60138|s]]。',
    ]))
    h.append(zcard(["The Azak Bog", "The Drowned City", "Apex of Filth"], '34 → 36', 'P3 20:00–33:00', [
        '阿札克泥沼打 {{b:Ignagduk, the Bog Witch}}：永久 +30 精魂。',
        '淹没之城是 40 级图，至少 35 级进。',
        '污垢顶峰打 {{b:The Queen of Filth}}。',
    ], pts=[35, 36], gems=[
        '多出来的 30 精魂留给 {{Scavenged Plating}}：还需要一颗精魂宝石，大K 是在科佩克神殿拿到的。',
        '36 级：{{Shield Wall}} 升 10 级（65 力量，不够就补力量点）；学 {{Shield Charge}}。',
        '熊吼开第三孔，加 {{Cooldown Recovery I}}。',
    ], tips=[
        '窄地形盾墙不好发挥，把怪往开阔处拉。',
        '冰抗是负的会一直被冻住 / 缓速，这一段留意冰抗。',
    ]))
    h.append(zcard(["Temple of Kopec", "Utzaal", "Aggorat"], '36 → 38', 'P3 33:00–42:00', [
        '科佩克神殿：走不通的裂隙后面就是 Boss 房。',
        '阿戈拉找献祭之心：<b>记录点左边是死路，心就在死路那一侧</b>；右边是通路。+2 武器组天赋点。',
        '等级不够就在阿戈拉用记录点重生反复刷，刷到 38 级半。',
    ], pts=[37, 38], books=[6], gems=[
        '精魂宝石：先学 {{s:Scavenged Plating}}，多的升级 {{s:Herald of Ash}}。',
    ], tips=['通关第三章最低也要 38 级大半，否则第四章开头会很亏经验。']))
    h.append(zcard(["The Black Chambers"], '38 → 39', 'P3 42:00–45:00', [
        '清掉门口的小怪，打 {{b:Doryani}}，进第四章。',
    ], pts=[39], boss=[
        '起手：狼扑挂印记 → 熊吼拉满怒气 → 放图腾 → 连点盾墙，可以直接打晕。',
        '他放出圆盘之后必须等圆盘落下、走完一遍机制才会转阶段，这段时间输出没用，躲技能就行。',
        '等他放完一轮飞到中间，才算转阶段成功，再上去一波带走。',
    ]))
    return ''.join(h)


def sec_act4():
    h = [callout('info', '这一章 B 站视频没有字幕（P4、P5 都没有 AI 字幕），下面是按 大K 的文档、阿良的文档和 poe2brain 的任务奖励表整理的，没有逐图的视频细节。逐级总表里第四章“所在地图”一列只是大致对应，岛屿先后由你自己决定。', '来源')]
    h.append(p('第四章是几座可以自由选择顺序的岛，区域等级会随你打的顺序往上调（poe2db 的基础等级是 46–47，后段 51–53）。盾墙到这里已经成型，目标是：把永久奖励拿全，把盾墙和熊吼的宝石等级跟上，进间章前开始找 600 护甲以上的盾。'))
    h.append(setup('第四章到间章的技能组（文档）', [
        ('Shield Wall', ['Magnified Area II', 'Fire Attunement', 'Rapid Attacks II', 'Close Combat I'], '41 / 46 / 52 级各升一级（力量 74 / 82 / 92）'),
        ('Fortifying Cry', ['Raging Cry', 'Brutality II'], '文档原来还配 {{s:Enraged Warcry I}}；1.0 把 Raging Cry 并进了同一个系列，同系列不能插在同一个技能上'),
        ('Ferocious Roar', ['Tireless', 'Raging Cry', 'Cooldown Recovery I'], ''),
        ('Pounce', ['Mark of Siphoning', 'Mark for Death'], ''),
        ('Shockwave Totem', ['Urgent Totems I'], ''),
        ('Herald of Ash', ['Magnified Area I'], ''),
        ('Scavenged Plating', [], ''),
    ], '文档原则：技能宝石只优先升盾墙，其次熊吼，其他技能不用追等级。盾墙同样放在 {{s:Hollow Form}} 里：间章前 3 格，间章起 4 格，表里的辅助按格子数从前往后放。'))
    h.append('<h4>第四章永久奖励（poe2brain 任务表）</h4>')
    h.append(table(['地图', '来源', '奖励', '建议'], [
        ('{{z:Isle of Kin}}', '盲兽 Blind Beast', '+2 武器组天赋点', '必拿'),
        ('{{z:Eye of Hinekora}}', '寂静大厅 Silent Hall', '最大魔力提高 5%', '顺路'),
        ('{{z:Eye of Hinekora}}', '部落草药 Tribal Medicine', '二选一：全局护甲 / 闪避 / 能量护盾提高 30%；或 15% 护甲同样作用于元素伤害', '盾墙有大量护甲，两个都不亏；怕元素伤害选后者'),
        ('{{z:Halls of the Dead}}', '塔霍亚 / 塔萨里奥 / 纳玛乎的试炼', '各二选一：+5 敏捷 / 智慧 / 力量，或 +5% 闪电 / 冰霜 / 火焰抗性', '缺哪个抗性补哪个；都不缺就拿力量'),
        ('{{z:Trial of the Ancestors}}', '辛格拉 Hinekora', '+2 武器组天赋点', '必拿'),
        ('{{z:Abandoned Prison}}', '正义女神 Goddess of Justice', '二选一：药剂生命回复 +30% 或魔力回复 +30%', '生命'),
    ], 'wide'))
    h.append(ul([
        '阿良文档：第四章的“藏宝图”和“鲨鱼鳍”两个支线必做；祖灵试炼给的纹身用来补基础属性。',
        '间章（poe2brain 任务表）还有：Wolvenhold、Khari Bazaar、Howling Caves 各 +2 武器组天赋点；Khari Crossing 最大生命 +5%；Kriar Village +40 精魂；Qimah 三选一（全元素抗 +5% / 移速 +3% / 全局防御 +15%）。',
        '大K 的盾牌里程碑：间章 600 护甲以上；异界前期他无升华实测 700 护甲大约打到 T10，T15 要 1000 以上。',
        '大K 建议 56 级左右结束剧情进异界，等级就是天赋点，也不会亏经验。',
    ]))
    return ''.join(h)


def _alloc(maxlv, books):
    """Nodes held after finishing all level points <= maxlv and the given books (refund applied once the switch level is reached)."""
    out = []
    for kind, when, nid, _ in P.PLAN:
        if (kind == 'L' and when <= maxlv) or (kind == 'B' and when in books) or (kind == 'R' and when <= maxlv):
            if kind == 'R':
                for r in P.REFUND:
                    if r in out:
                        out.remove(r)
            out.append(nid)
    return out


def _new(lo, hi, books, rtag=False):
    out = []
    for kind, when, nid, _ in P.PLAN:
        if kind == 'L' and lo <= when <= hi:
            out.append((nid, str(when)))
        elif kind == 'B' and when in books:
            out.append((nid, '书'))
        elif kind == 'R' and rtag and lo <= when <= hi:
            out.append((nid, '补'))
    return out


def _view(ids, pad=430, min_w=2500, ratio=1.9, pad_r=None, pad_l=None):
    xs = [NODES[i]['x'] for i in ids]
    ys = [NODES[i]['y'] for i in ids]
    x0, x1, y0, y1 = min(xs) - (pad_l or pad), max(xs) + (pad_r or pad), min(ys) - pad, max(ys) + pad
    w, hgt = x1 - x0, y1 - y0
    if w < min_w:
        x0 -= (min_w - w) / 2.0
        x1 += (min_w - w) / 2.0
        w = min_w
    if w / hgt > ratio:  # too flat -> grow height
        need = w / ratio
        y0 -= (need - hgt) / 2.0
        y1 += (need - hgt) / 2.0
    elif w / hgt < 1.25:  # too tall -> grow width
        need = hgt * 1.25
        x0 -= (need - w) / 2.0
        x1 += (need - w) / 2.0
    return (x0, y0, x1, y1)


STAGES = [
    # (id, title, lo, hi, books_before, books_now, caption, labels)
    ('t1', '第 1–13 级：第一章', 2, 13, [], [1, 2],
     '头 4 点是起点旁边 1.0 新加的攻击伤害小点（共 +36%），第 5 点 [[49220|s]]，然后沿属性点走到 [[64601|s]]：它是第 15 点，12 级点到。13 级那一点已经在去 [[53150|s]] 的路上。属性小点的建议见逐级总表。', {64601: 'T'}),
    ('t2', '第 14–21 级：第二章前半', 14, 21, [1, 2], [3],
     '从空掌下面的属性点一路往右下走（5 个属性点全选力量），接两个攻击伤害小点，<b>20 级点到 [[53150|s]]</b>。21 级和 Kabala 的书回到左边，开始点 [[36931|s]] 那一圈。', {}),
    ('t3', '第 22–27 级：攻击伤害、范围、攻速', 22, 27, [1, 2, 3], [4],
     '22 级点完 [[36931|s]]（+25% 攻击伤害）；之后是 [[1420|s]]（范围）和 [[25971|s]]（攻速 + 10 力量）。还在空手打冰刺，这些点转盾墙后全部继续生效。', {}),
    ('t5', '第 29–39 级：第三章', 29, 39, [1, 2, 3, 4], [5, 6],
     '[[7344|s]]（击杀回 3% 生命）、[[27513|s]]（额外物理 + 破甲）、[[60138|s]]（+25% 物理、+10 力量）、[[25361|s]]（+15% 攻击范围）。', {27513: 'R', 56453: 'N'}),
    ('t6', '第 40–54 级：第四章', 40, 54, [1, 2, 3, 4, 5, 6], [7, 8],
     '[[39881|s]] 和 [[48103|s]]（物理伤害）、[[17372|s]]（近战伤害）、[[64050|s]]（冲刺移速，纯赶路），最后两点往 [[7604|s]]（近战攻速）走。这一段是按 1.0 的树重新挑的，不是 大K 或阿良的顺序，可以按手感换。', {}),
]


def sec_tree():
    h = [p('树图直接用官方 1.0.0 天赋树导出数据的坐标画出，方向和游戏里一致：武僧的起点在左下，往右上一路点出去。'
           '每张图只高亮<b>这个阶段新点的</b>：圆圈里的数字是“升到几级时点它”，“书”是任务给的武器组天赋点。'
           '整条路线已用邻接表校验过连通性：每一点在点下去的时候都和已点的点相连，28 级洗点后也不会断路。')]
    h.append('<div class="legend tleg"><span class="lg"><i class="sw nd-new"></i>本阶段新点（数字 = 等级）</span><span class="lg"><i class="sw nd-old"></i>之前已点</span>'
             '<span class="lg"><i class="sw nd-ref"></i>28 级洗掉</span><span class="lg"><i class="sw nd-ctx"></i>未点</span>'
             '<span class="lg">大圆 = 核心天赋 Notable，菱形 = 基石 Keystone，方块 = 珠宝插槽</span></div>')
    def _stage(st, early):
        sid, title, lo, hi, bprev, bnow, cap, labels = st
        old = _alloc(lo - 1, bprev)
        new = _new(lo, hi, bnow)
        if early:
            view = _view([i for i, _ in new] + old[-3:], pad_r=820, pad_l=330)
        else:
            view = _view([i for i, _ in new], pad_r=900, pad_l=380)
        h.append('<h4 id="%s">%s</h4>' % (sid, title))
        h.append(figure(tree_svg(view, old, new, labels=labels, aria=title + ' 天赋加点图'), cap))
    _stage(STAGES[0], True)
    _stage(STAGES[1], True)
    _stage(STAGES[2], False)
    # switch figure (level 28)
    old27 = _alloc(P.REFUND_LV - 1, [1, 2, 3, 4])
    old_after = [i for i in old27 if i not in P.REFUND]
    new28 = _new(P.REFUND_LV, P.REFUND_LV, [], rtag=True)
    view = _view([i for i, _ in new28] + P.REFUND)
    h.append('<h4 id="t4">第 28 级：洗点转盾墙</h4>')
    h.append(figure(tree_svg(view, old_after, new28, refunded=P.REFUND, aria='28 级洗点示意图'),
                    '虚线圈是要洗掉的点：[[64601|s]]，只洗它一个。标“补”的是这 1 点的新去处，标 28 的是本级的点，合起来点出 [[56453|s]]。28 级力量是 %d，盾墙 8 级和壁垒塔盾都够。' % P.attrs_at(28)[0]))
    for st in STAGES[3:]:
        _stage(st, False)
    h.append('<h4>武器组天赋点的进阶用法</h4>')
    h.append(ul([
        '全剧情一共 24 点武器组天赋点（12 本书）。它们可以当普通点用，本文默认就是这么用的。',
        '也可以让同一批点在两套武器下各点各的。大K 在 0.5.5 的做法：第二章那 4 点，在武器组 I（盾）点 Serrated Edges 那一圈，在武器组 II（魔符）点 [[64050|s]] 这一圈，于是变狼赶路时有冲刺移速，切回盾又有伤害。1.0 可以照这个思路，把伤害点放在武器组 I、冲刺移速放在武器组 II。按住 Shift 左键点是武器组 I，Shift 右键是武器组 II（大K 文档）。',
        '大K 的箭头加点图是按 0.5.5 的树画的。1.0 里其中几处已经变了（Serrated Edges 没有了，目眩和致盲那几圈失去了来源），所以 29 级以后的顺序是本文按 1.0 的树重排的，不再逐个对应他的箭头。',
    ]))
    h.append('<h4 id="asc">升华</h4>')
    h.append(ul([
        '<b>第一次升华（2 点）：{{Hollow Form Technique}}</b>。拿到 {{s:Hollow Form}} 后把盾墙插进去放，出手节奏跟武器攻速走，机制和数字见“核心机制”里的 Hollow Form 一段。两份文档都没有写这个放法，是按武圣玩家的实际打法补上的；速度和武器挂钩这一点，数据和阿良文档里的技能面板都对得上。通向它的那个小点写着“获得暴击球时 10% 几率多拿一个”，不用管，这套不需要暴击球。',
        '<b>第二次升华（再 2 点）：{{Way of the Mountain}}</b>。每定身一个敌人（冰冻、重晕等）就攒“山之教诲”（Mountain\'s Teachings，上限 30 层）。身上有层数时：你自己放的攻击和本升华给的攻击伤害总增 15%，不超过你最大生命 30% 的击中对你的伤害总降 40%，你的晕眩门槛总增 50%。每被击中一次、每放一次吃到加成的攻击就掉一层，20 秒没攒到新的就清零。这套能攒层的办法是把怪打出重晕（Heavy Stun）；分身放的盾墙吃不吃这 15%，数据里看不出来。',
        '阿良文档的顺序不一样：他前期点的是 {{Hollow Focus Technique}} 和 {{Way of the Mountain}}，41 级以后才洗成 {{s:Hollow Form}} 配 {{s:Whirling Assault}}。那是空手和长杖的路线；走盾墙的话 Hollow Form 第一次升华就用得上。',
        '大K 这期视频是“0 升华”打完的（他在用武僧模拟新职业暗影），所以升华前盾墙手放也打得动，不用为升华卡进度。',
        '门票：第一次是丝克玛试炼的 {{s:Djinn Barya}}（Balbala 或戴斯哈两只精英），第二章打完就能去；第二次是混沌试炼的 {{s:Inscribed Ultimatum}}（龙蜥湿地 Boss）。',
    ]))
    return ''.join(h)


def sec_gear():
    h = [p('一句话：<b>钱和通货都花在盾上</b>，其他部位只要生命、抗性、移速，外加任何能找到的“近战技能等级”和物理点伤。')]
    rows = []
    for en, _zh, lv, st, arm in Z.SHIELDS:
        zi, zc = zh_names(en)
        nm = '<span class="zh">' + (esc(zi) if zi == zc else '<span class="zi">%s</span><span class="zc">%s</span>' % (esc(zi or ''), esc(zc or ''))) + '</span> <span class="en">' + esc(en) + '</span>'
        a, b = Z.shield_wall_base(8, arm)
        rows.append((nm, str(lv), str(st) if st else '—', str(arm), '%d–%d' % (a, b)))
    h.append('<h4>塔盾底材（白板数值）</h4>')
    h.append(table(['底材', '需求等级', '力量', '基础护甲', '白板时盾墙 8 级的基础物理'], rows, 'num'))
    h.append('<h4>做盾流程</h4>')
    h.append(ol([
        '<b>选底</b>：用你当前等级能穿的最高一档塔盾。28 级转型时是 {{Rampart Tower Shield}}，33 / 36 级还有两档；想提前转的话，21 级起能用 {{Effigial Tower Shield}}。每升一级商店会刷新，顺手看一眼。',
        '<b>要的词缀</b>：前缀“+# 点护甲”（灵像塔盾在物品等级 24 时能出 +57–77）和“护甲提高 #%”（27–42%）。蓝盾先看固定护甲那条。',
        '<b>白盾自己点</b>：{{s:Orb of Transmutation}} → {{s:Orb of Augmentation}}，没出护甲就换一面，别在一面盾上死磕。',
        '<b>强化精髓</b>：有固定护甲的蓝盾，打一颗 {{Lesser Essence of Enhancement}}，升成稀有并保底一条防御词缀。泰坦之谷那颗就是干这个的。',
        '<b>打孔塞符文</b>：{{s:Artificer\'s Orb}} 开孔，塞 {{Iron Rune}}（护甲提高 16%；低阶 14%、高阶 18%）。',
        '<b>品质</b>：{{s:Armourer\'s Scrap}} 打满 20%。',
        '<b>赌</b>：28 级金币多的话，像 大K 一样先留一面保底，再把钱全拿去赌塔盾。文档里他给的例子是一面物品等级 25 的壁垒塔盾，187 护甲。',
    ], 'steps'))
    h.append(table(['阶段', '盾牌护甲目标', '依据'], [
        ('28 级转型', '200–280', '大K 视频：赌到约 280；文档：200 以上可以通关四章'),
        ('提前转（22–27 级）', '200 左右再转', '本文估算：灵像塔盾 76 白板 + 一条高档固定护甲词缀 + 符文和品质，大约 180–210'),
        ('第三、四章', '250 以上', '文档：进异界前做一面 250+ 的'),
        ('间章', '600 以上', '文档'),
        ('异界', '700 约 T10；1000+ 可打 T15', '大K 无升华实测'),
    ]))
    h.append('<h4>其他部位</h4>')
    h.append(table(['部位', '优先找什么', '备注'], [
        ('右手武器', '“所有近战技能等级 +#”的单手锤 / 长矛', '盾墙不吃武器伤害，白板也行。没有加等级的就用 {{s:Winged Spear}}：1.7 攻速让震波图腾砸得更勤，升华后 Hollow Form 出手也更快。升华后用“盾墙 + 震地”放法的要拿单手锤，白板首选 {{s:Slim Mace}}（1.55 攻速）'),
        ('武器组 II', '任意魔符', '变狼、变熊用。双手武器，占满一套'),
        ('手套', '攻击附加物理伤害、近战技能等级', '点伤对盾墙直接生效'),
        ('戒指', '{{s:Iron Ring}}（自带 1–4 物理点伤）、抗性', '第一章就开始带'),
        ('项链', '近战技能等级、力量、抗性', '{{s:Rondel of Fragility}} 伤害高但 −30% 全抗，慎用'),
        ('鞋子', '移动速度', '第一章尽早找'),
        ('腰带', '{{s:Plate Belt}}（自带 140–180 护甲，24 级）+ 电抗', '大K 28 级换的就是带电抗的护甲腰带'),
        ('头 / 衣', '生命、抗性', '第一章要冰抗（狼王），第二章要电抗，第三章火抗冰抗都别是负的'),
        ('药剂', '每到新一档就换，优先“恢复量”和“立即恢复”', '大K：药剂就是肉度'),
    ], 'wide'))
    h.append('<h4>商店搜索正则</h4>')
    h.append(p('把下面的字符串粘到商店搜索框，符合条件的装备会高亮。英文那条是 poe2brain 生成的，中文两条是 大K 文档里给的原文。'))
    h.append('<div class="rx"><div><span class="rxl">英文客户端</span><code>"movement speed|level of all melee skills|physical damage to|maximum life"</code></div>'
             '<div><span class="rxl">国际服繁体</span><code>\\+\\|d+.*大生|擊附|大生|近戰技|移動速度</code></div>'
             '<div><span class="rxl">国服</span><code>附加|精魂|速度|技能等级|抗性</code></div></div>')
    return ''.join(h)


def sec_boss():
    return table(['Boss', '在哪', '建议等级', '要点'], [
        ('{{b:Beira of the Rotten Pack}}', '{{z:Clearfell}}', '2–3', '先寒霜爆，拉位置让冰刺同时刮到狼和她；被贴身会冰缓。奖励 +10% 冰抗'),
        ('{{b:The Crowbell}}', '{{z:Hunting Grounds}}', '8–9', '在它的落点提前放寒霜爆。奖励 +2 天赋点'),
        ('{{b:The King in the Mists}}', '{{z:Freythorn}}', '10–11', '红光时站着别动；容易空蓝。奖励 +30 精魂'),
        ('{{b:Count Geonor}}', '{{z:Ogham Manor}}', '12–14', '拉在场地中间；冲刺后翻滚躲后踢；堆冰抗'),
        ('{{b:Kabala, Constrictor Queen}}', '{{z:Keth}}', '20–21', '冰抗高：寒霜爆 + 强力曝晒全程续。奖励 7 级宝石 + 2 天赋点'),
        ('{{b:Zalmarath, the Colossus}}', '{{z:The Titan Grotto}}', '24', '大K：火抗高、带重甲。这时还是冰刺：寒霜爆续着，熊吼起手'),
        ('{{b:Tor Gul, the Defiler}}', '{{z:The Spires of Deshar}}', '26', '奖励 8 级技能宝石：留给 28 级的盾墙'),
        ('{{b:Jamanra, the Abomination}}', '{{z:The Dreadnought}}', '28', '转型后的第一个 Boss：狼扑 → 立墙 → 熊吼 → 战吼 → 图腾 → 连点盾墙'),
        ('{{b:Mighty Silverfist}}', '{{z:Jungle Ruins}}', '29–30', '在剧毒墓穴入口下方。奖励 +2 天赋点'),
        ('{{b:Xyclucian, the Chimera}}', '{{z:Chimeral Wetlands}}', '31–32', '图腾 + 墙把它砸晕，别让它起飞。掉混沌试炼门票'),
        ('{{b:The Queen of Filth}}', '{{z:Apex of Filth}}', '36', '一套带走；这之后给熊吼开第三孔'),
        ('{{b:Doryani}}', '{{z:The Black Chambers}}', '38.5–39', '圆盘机制必须等它走完；转阶段后一波带走'),
    ], 'wide')


KIND_ZH = [('skill', '主动技能'), ('spirit', '精魂技能'), ('support', '辅助宝石'), ('asc', '升华'), ('cur', '通货与宝石'), ('item', '装备底材与道具'), ('cls', '职业')]
SLANG = [
    ('冰刺', 'Glacial Cascade', '冰川之刺'), ('轨迹 / 下蛋', 'Frozen Locus', '寒冰轨迹：放冰晶叫“下蛋”'),
    ('冰捷 / 火捷', 'Herald of Ice / Herald of Ash', '字幕里常被识别成“冰结”“火蝶”'),
    ('熊吼', 'Ferocious Roar', '变熊的战吼'), ('狼扑', 'Pounce', '变狼的跳跃'), ('盾冲', 'Shield Charge', ''),
    ('点伤', 'Adds # to # Physical Damage to Attacks', '装备上的固定附加伤害'),
    ('近战 +1', '+# to Level of all Melee Skills', '所有近战技能等级'),
    ('精魂', 'Spirit', '字幕里的“惊魂”“金魂”都是它。常驻技能的预留资源'),
    ('三孔', "Lesser Jeweller's Orb", '把技能宝石的辅助孔开到 3 个'),
    ('棱镜', "Gemcutter's Prism", '字幕里被识别成“冷静”。加技能宝石品质'),
    ('怒气 / 盛怒', 'Rage', '每点 1% 更多攻击伤害，上限 30'),
    ('破甲', 'Armour Break', '完全击破后目标受到的物理伤害提高 20%，持续 12 秒'),
    ('曝露', 'Exposure', '抗性 −20%，4 秒；对魔法 / 稀有 / 传奇敌人效果降低 15 / 30 / 50%'),
    ('目眩 / 恍惚', 'Daze', '8 秒，晕眩累积提高 50%'),
    ('猛击', 'Slam', '技能标签。狼扑、图腾、跃击都是'), ('战吼', 'Warcry', '技能标签'),
    ('升华 / 门票', 'Ascendancy / Djinn Barya, Inscribed Ultimatum', '试炼入场道具'),
    ('魅影 / 空无 / 分身', 'Hollow Form', '武圣的升华技能：分身替你放插在里面的近战技能'),
    ('暴击球 / 球', 'Power Charge', 'Hollow Form 消耗一个就多造 2 个分身；盾墙上限只有 2 道，所以这套不需要它'),
    ('蓝怪 / 金怪', 'Magic / Rare monsters', '魔法怪 / 稀有（精英）怪'),
    ('间章 / 异界', 'Interlude / Atlas maps', '字幕里的“肩章”“简章”是间章'),
    ('记录点重生', 'Respawn at Checkpoint', '回到记录点并刷新附近的怪'),
]


def sec_glossary():
    h = [p('技能、天赋、道具的中文名取自 poe2brain 的本地化表：国际服是繁体中文客户端的名字转成简体，国服是腾讯客户端的名字。两边一样的只写一次。页面顶部可以切换只看其中一种。鼠标停在技能、辅助宝石和升华天赋的名字上会显示介绍。')]
    for kind, title in KIND_ZH:
        rows = []
        for en, e in REG.items():
            if e['kind'] != kind:
                continue
            first = _img(e['icon']) + ' ' + esc(en)
            if kind in ('skill', 'spirit', 'support'):
                first = '<span data-g="%s">%s</span>' % (esc(en), first)
            elif kind == 'asc' and asc_tip(en):
                first = '<span data-tip="%s">%s</span>' % (esc(asc_tip(en)), first)
            rows.append((first, esc(e['i']), esc(e['c'])))
        h.append('<h4>%s</h4>' % title)
        h.append(table(['英文', '国际服', '国服'], rows, 'gl'))
    seen, rows = set(), []
    for kind, when, nid, _ in P.PLAN:
        d = node(nid)
        if d['kind'] in ('not', 'key') and nid not in seen:
            seen.add(nid)
            rows.append((_img(d['icon']) + ' ' + esc(d['en']), esc(d['i']), esc(d['c']), esc(d['zh'])))
    h.append('<h4>本文用到的核心天赋</h4>')
    h.append(table(['英文', '国际服', '国服', '效果'], rows, 'gl'))
    h.append('<h4>视频里的口头叫法</h4>')
    h.append(table(['叫法', '英文', '说明'], [(esc(a), esc(b), esc(c)) for a, b, c in SLANG], 'gl'))
    return ''.join(h)


def sec_verify():
    h = [p('“用 poe2brain 当校验器”具体做了什么、哪些内容它管不了，都列在这里，方便你判断每句话有多可信。')]
    h.append('<div class="grid2"><div class="panel"><h4>已用 poe2brain / PoB2 数据核对</h4>' + ul([
        '所有技能和辅助宝石：存在性、宝石阶级（几级宝石能学）、属性颜色、技能说明、中文名（两服）。',
        '盾墙的全部数值：每级基础伤害、倍率、每 15 护甲 5–7 点伤害、震碎 +100%、品质加成、最多 2 道墙（0.5 版 PoB 数据）；出手时间 1 秒来自 1.0 补丁说明。',
        '震波图腾：砸地是猛击类型，倍率 30–52%（宝石 3–13 级），攻速是武器的一半，持续 12 秒，上限 1 根。',
        'Hollow Form：自身攻速是武器的 70%，分身放的技能攻速总降 30%、伤害总降 15%，一个暴击球多 2 个分身，每个分身收盾墙 80% 的魔力；按技能类型盾墙和震地都可以插进去。',
        '盾墙同时最多 2 道；0.5 秒内被不是你的东西弄碎的墙伤害总降 80%。震地 Earthquake 是猛击类型，只能用单手锤 / 双手锤；单手锤底材的攻速（Slim Mace 1.55，同阶段其余 1.40–1.45）。',
        '空掌之术按技能等级给的伤害表，以及从起点到它的最短路径（1.0 的树上还是 13 点，按天赋树的连接关系算；本文走的是先拿攻击伤害的 15 点那条）；各级长杖、长矛、塔盾、魔符、腰带、戒指的底材数值和需求。',
        '属性需求公式（PoB2 源码里标注为游戏内公式）和“每颗辅助宝石 5 点属性”的规则。',
        '整条天赋路线：用官方 1.0.0 天赋树导出数据核对了每个点的效果、连通性、点数预算（28 级 35 点）；每个点的中文概括和数据里的数字逐个对过。',
        '1.0 的改动：技能、辅助、升华的改动来自官方补丁说明（poe2brain 整理的改动表）；天赋的改动是 0.5 和 1.0 两版树数据逐点对比的结果。',
        '永久任务奖励：抗性、精魂、生命、武器组天赋点各在哪张图。',
        '怒气、目眩、破甲、曝露、山之教诲等关键词的数值；传奇项链 Rondel of Fragility 的词缀。',
        '鼠标悬停在技能和辅助宝石上出现的介绍：阶级、颜色、属性直接取自数据库；说明文字是按 poe2brain 里的技能说明写的中文概括，不是游戏内原文。',
    ]) + '</div><div class="panel"><h4>只来自视频和文档，无法核对</h4>' + ul([
        '每张图的地形走法、Boss 机制、任务物品在哪种怪身上。',
        '等级差与经验惩罚的规则（大K 的经验值）。',
        '哪张图给几级技能宝石、辅助宝石（poe2brain 的任务表只收永久奖励）。',
        '所有“赛季奖励”：3 级宝石、5 级精魂宝石、三孔等都属于当前赛季。',
        '“图腾的砸地算你的猛击、能碎墙”：数据只能确认砸地是猛击类型，算不算“你的”靠视频实测。',
        'Hollow Form 的格子数（2 格起，36 级 3 格，间章 4 格，90 级 5 格）和“盾墙 + 震地”的放法：来自一篇武圣盾墙图文攻略和阿良文档，数据里没有。',
        '分身是不是严格先立墙再震地、分身的震地算不算“你的技能”、超出 2 道上限的墙怎么结算：要进游戏确认。',
        '“700 护甲约 T10、1000+ 打 T15”等实战结论。',
        '论坛上报的“盾墙约 4 倍伤害”：只有一个帖子，0.5.5 时发的，没有官方回复；[[53150|s]] 能不能触发、1.0 里还在不在，都要进游戏试。',
        '1.0 的剧情流程：逐图内容仍是 0.5.5 的视频和文档，没有按 1.0 重新走一遍。',
        'Boss 的中文名：本文只写英文名和视频里的叫法。',
    ]) + '</div></div>')
    h.append('<h4>核对中发现并处理的出入</h4>')
    h.append(table(['来源里的说法', '数据怎么说', '本文的处理'], [
        ('1.7 攻速的矛让盾墙放得更快', '手放的盾墙固定 1 秒出手（1.0；之前 1.25 秒），武器攻速不参与；但图腾砸地频率是武器攻速的一半，升华后 Hollow Form 的出手是武器攻速的 70%', '两条路都指向快武器；有“近战技能等级”的武器仍然优先'),
        ('“盾墙不需要暴击球，墙之间会冲突”（视频里的说法；第四章以后没有字幕，原话没核对到）', '盾墙同时最多 2 道；消耗 1 个暴击球会让 Hollow Form 一次出 3 个分身，每个分身收 80% 魔力', '吻合；写进“核心机制”的 Hollow Form 一段'),
        ('阿良文档前期升华点 Hollow Focus Technique 和 Way of the Mountain', '他 41 级后才洗成 Hollow Form 配旋风击，是空手 / 长杖路线；盾墙路线第一次升华就能把盾墙插进 Hollow Form', '本文走盾墙，第一次升华点 Hollow Form Technique；阿良的顺序写在天赋一节的“升华”里'),
        ('7 级学一点力量，否则盛怒插不上、狼扑学不了', '第二颗红色辅助要 10 力量；狼扑 3 级要 9 力量；出生只有 7', '吻合，写进属性一节'),
        ('升 5 级寒霜爆智慧不够', '5 级寒霜爆要 28 智慧', '吻合；给出 4 级（21 智慧）作为退路'),
        ('28 级点到锯齿刀锋（Serrated Edges），共 35 点', '0.5.5 时吻合。1.0 里这个核心天赋没有了，原位置是毒系的 Infused Edge，同一圈里新增 Honed Blade', '改点 [[53150|s]]，20 级点到；28 级仍然是 35 点'),
        ('大K 的箭头加点图（只有箭头，没有名字）', '0.5.5 时把箭头落点换算到树坐标后逐个认领，13 个里 11 个确定。1.0 的树变了', '28 级以前的点还对得上他的思路；29 级以后按 1.0 的树重排，见天赋一节'),
        ('大K：手生或者武器差就 13–14 级转空手；他自己杖子好，17–18 级才转', '走到空掌之术最少 13 个天赋点，两本书都拿的话 11 级就够；4 级宝石的空掌基础物理 37–55，同期白板长杖 16–26', '1.0 的主线是第 15 点（约 12 级）：先拿起点旁新加的 4 个攻击伤害小点。只想最早空手的 13 点走法写在“空掌之术”一段'),
        ('文档的转型时间是 22 级，视频改成了 28 级', '7 级宝石最早 22 级可用；28 级才有壁垒塔盾和 8 级宝石，墙的单段伤害约翻倍', '按视频以 28 级为主线；提前转的条件单独写'),
        ('阿札克泥沼的区域等级', 'poe2brain 任务表写 36，poe2db 写 40；视频里 35 级打 40 级图', '采用 40'),
    ], 'wide'))
    h.append(callout('info', 'poe2brain 没有地图名称表，所以地图的中英文名和区域等级取自 poe2db.tw（国际服取繁体页并转简体，国服取简体页）。第二、四章的支线地图等级会随你打的顺序上调，表里写的是 大K 那个顺序下的数值。'
                             'poe2brain 目前没有设置服务器（国服 / 国际服），所以本文两套名字都给。', '补充'))
    h.append('<h4>来源与致谢</h4>')
    h.append('<ul class="srcs">'
             '<li>骨架：大K《备战 1.0 暗影武僧传统盾墙到剧情到异界全流程》第一至三章字幕，<a href="https://www.bilibili.com/video/BV1DDkYzvEEY/" rel="noopener">bilibili BV1DDkYzvEEY</a></li>'
             '<li>大K《武僧 / 暗影空手转盾墙详细开荒攻略》1.0 版，<a href="https://docs.qq.com/doc/DSVZKYUNQd2JadVpQ" rel="noopener">腾讯文档</a></li>'
             '<li>大K《暗影.武僧冰刺空手详细开荒攻略》，<a href="https://docs.qq.com/doc/DSWRtd2h1T1J6bVRn" rel="noopener">腾讯文档</a></li>'
             '<li>阿良良木夕《阿良的保姆级武圣开荒文档》，<a href="https://docs.qq.com/doc/DWWFhd0ttVUpsbFhV" rel="noopener">腾讯文档</a></li>'
             '<li>Hollow Form 的格子数与“盾墙 + 震地”放法：游侠 / 3DM《流放之路2 0.5武圣盾墙BD攻略》，<a href="https://ol.3dmgame.com/gl/342905_2.html" rel="noopener">3dmgame.com</a>（没有数据可核对）</li>'
             '<li>校验：<a href="https://github.com/lifan-builds/poe2brain" rel="noopener">poe2brain</a>（lifan-builds，GPL-3.0）。技能、辅助、名称用它的 1.0.0 数据库和 1.0 改动表；盾墙、空掌等逐级数值取自它附带的 0.5 版 Path of Building PoE2 数据</li>'
             '<li>天赋树：Grinding Gear Games 官方导出数据 <a href="https://github.com/grindinggear/poe2-skilltree-export" rel="noopener">grindinggear/poe2-skilltree-export</a>，标签 1.0.0</li>'
             '<li>“盾墙约 4 倍伤害”：官方论坛 Early Access Bug Reports，<a href="https://www.pathofexile.com/forum/view-thread/4022589" rel="noopener">view-thread/4022589</a>（k4lag，2026-12-05）</li>'
             '<li>图标、地图名称与区域等级、Honed Blade 的两服中文名：<a href="https://poe2db.tw/" rel="noopener">poe2db.tw</a>。图标是直接引用它的图片地址，离线打开本页时图标不显示，文字不受影响</li>'
             '<li>1.0 上线信息：<a href="https://www.rpgsite.net/news/21188-path-exile-2-reaches-its-10-full-release-on-december-11" rel="noopener">RPG Site</a>、<a href="https://store.epicgames.com/news/path-of-exile-2-1-0-release-date-free-to-play-december-11" rel="noopener">Epic Games Store</a></li>'
             '</ul>')
    h.append(p('攻略思路的功劳属于 大K 和 阿良良木夕；本文是按他们的内容重新组织和核对后的整理稿，游戏内容版权归 Grinding Gear Games。', 'fine'))
    return ''.join(h)
