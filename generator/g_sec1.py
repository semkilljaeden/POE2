# -*- coding: utf-8 -*-
"""Sections: overview, mechanics, 22-vs-28, level-by-level master table."""
from g_core import fmt, esc, chip, nchip, node
from g_html import callout, ul, ol, p, setup, table, bars, figure
import g_zones as Z
import g_plan as P
from urllib.parse import quote

# public address of the guide (GitHub Pages); the .build download links point there so that they also work
# from a copy of the page saved on disk
SITE = 'https://semkilljaeden.github.io/POE2/'


def build_link(suffix):
    name = '武圣_冰刺转盾墙_28级' + suffix + '.build'
    return '<a class="dl" href="' + SITE + 'build-planner/' + quote(name) + '" download="' + name + '">' + name + '</a>'


def timeline():
    W, H = 1000, 150
    x = lambda lv: 40 + (lv - 1) * (W - 80) / 53.0
    segs = [(1, 12, 'mut', '长杖 · 冰川之刺', '第 1–11 级'), (12, 28, 'mut', '空掌 · 冰川之刺', '第 12–27 级，22 级起加熊吼'),
            (28, 54, 'acc', '盾墙，一路平推', '第 28 级起')]
    o = ['<svg class="chart tl" viewBox="0 0 %d %d" role="img" aria-label="开荒阶段时间线：1 到 11 级长杖冰刺，12 到 27 级空掌冰刺，20 级点出砥砺之刃，22 级学熊吼，28 级转盾墙" xmlns="http://www.w3.org/2000/svg">' % (W, H)]
    for a, b, cls, lab, sub in segs:
        xa, xb = x(a) + 1, x(b) - 1
        o.append('<rect class="bar b-%s" x="%.1f" y="52" width="%.1f" height="20" rx="3"><title>%s（%s）</title></rect>' % (cls, xa, xb - xa, lab, sub))
        o.append('<text class="blab" x="%.1f" y="30">%s</text><text class="bsub" x="%.1f" y="45">%s</text>' % (xa, lab, xa, sub))
    for lv, lab in [(1, '1'), (12, '12 点空掌'), (20, '20 砥砺之刃'), (28, '28 转盾墙'), (39, '39'), (54, '54')]:
        o.append('<line class="tick" x1="%.1f" y1="74" x2="%.1f" y2="82"/><text class="bsub" x="%.1f" y="95" text-anchor="middle">%s</text>' % (x(lv), x(lv), x(lv), lab))
    for a, b, lab in [(1, 13, '第一章'), (13, 28, '第二章'), (28, 39, '第三章'), (39, 54, '第四章')]:
        o.append('<line class="actl" x1="%.1f" y1="112" x2="%.1f" y2="112"/><text class="bsub" x="%.1f" y="130" text-anchor="middle">%s</text>' % (x(a) + 3, x(b) - 3, (x(a) + x(b)) / 2, lab))
    o.append('</svg>')
    leg = '<div class="legend"><span class="lg"><i class="sw b-mut"></i>冰川之刺阶段</span><span class="lg"><i class="sw b-acc"></i>盾墙阶段</span></div>'
    return '<div class="fig">' + leg + ''.join(o) + '</div>'


V10 = [
    ('起点旁的天赋', '武僧起点的第一个小点从“技能速度 +4%”换成了<b>攻击伤害 +10%</b>，后面连着 +10%、+8%、+8% 三个攻击伤害小点，再到 [[49220|s]]', '头 4 个天赋点全拿这一串（2–5 级，共 +36%），6 级点 [[49220|s]]，再转向空掌'),
    ('空掌的路', '原来路上的珠宝插槽不在这条路上了；从起点到 [[64601|s]] 最短还是 13 点', '走攻击伤害那一串过去是 15 点，12 级点到（原来是第 13 点、11 级）'),
    ('Serrated Edges（锯齿刀锋）', '这个核心天赋没有了，原位置变成毒系的 Infused Edge；同一圈里新增 [[53150|s]]：命中值 +15%，击中稀有和传奇敌人的伤害 +50%', '用 [[53150|s]] 顶替，并且从 28 级提前到 20 级：空掌后面的路直接通到它。见“核心机制”里“盾墙约 4 倍伤害”一段'),
    ('28 级洗点', '（路线变了）', '只洗 [[64601|s]] 这 1 点。原来一起洗的两个属性点现在是去 [[53150|s]] 的必经之路，留着'),
    ('目眩、致盲', '[[36931|s]]、[[1420|s]]、[[38342|s]] 一圈、[[20916|s]] 上的“击中几率目眩 / 致盲”全部删掉了', '[[36931|s]] 和 [[1420|s]] 照点（伤害还在）；没有了目眩和致盲来源，[[38342|s]]、[[38459|s]] 两圈不再点，[[20916|s]]、[[50912|s]] 因为绕路也不点，换成物理伤害、近战伤害和近战攻速'),
    ('[[25361|s]]', '攻击范围 +18%、暴击率 −20% → 攻击范围 +15%、移速 −3%', '照点'),
    ('{{s:Shield Wall}}', '基础出手时间 1.25 秒 → <b>1 秒</b>', '手放更快了；放进 {{s:Hollow Form}} 以后节奏仍然跟武器攻速走'),
    ('{{s:Hollow Form}}', '技能说明加了一句：使用这个技能期间无法获得暴击球', '原来担心暴击球让分身一次出 3 个、墙互相顶掉；现在放它的时候本来就拿不到球'),
    ('{{s:Glacial Cascade}}', '最后一根冰刺改为“消耗冰冻，伤害总增 250%（1 级）到 345%（20 级）”，原来是对普通怪 250%、对传奇怪 425%；基础攻击速度 75% → 80%', '打法不变：先冻住，再用末端戳'),
    ('{{s:Shockwave Totem}}', '魔力消耗降低 70%', '更省蓝，用法不变'),
    ('{{s:Ferocious Roar}}', '强化攻击的破甲量降低约 30%', '照用，它在这套里主要管怒气和碎墙'),
    ('{{s:Infernal Cry}}、{{s:Pounce}}、{{s:Herald of Ash}}', '炽焰战吼的燃爆改为按武器伤害算（61–181%）；狼扑改为 0.35 秒附加攻击时间、最短 0.5 秒；灰烬之捷的点燃算法重做', '用法不变'),
    ('{{s:Raging Cry}}', '并入 {{s:Enraged Warcry I}} 系列', '同系列的两颗不能插在同一个技能上，所以 {{s:Fortifying Cry}} 不再配 Enraged Warcry I'),
    ('{{s:Rapid Attacks II}}', '攻击速度 +25% → +20%', '照用'),
    ('{{s:Brutality II}}', '改为“获得 30% 伤害的额外物理伤害，元素伤害总降 50%”（原来是物理伤害总增 30%、不造成元素和混沌伤害）', '照用（配在 Fortifying Cry 上）'),
    ('{{s:Mark for Death}}', '改为“被你标记的敌人受到的破甲量提高 30%”', '照用'),
    ('其他辅助', '{{s:Potent Exposure}} 曝露效果 20% → 30%；{{s:Cooldown Recovery I}} 25% → 30%；{{s:Ice Bite I}} 增益 5 秒 → 6 秒、能辅助触发的技能；{{s:Tireless}} 现在能辅助所有“强化之后若干次技能”的技能；{{s:Urgent Totems III}} 不再能获得', '照用；可选项里去掉了 Urgent Totems III'),
]


def sec_overview():
    h = []
    h.append(p('这份攻略把 大K 的三章实况字幕当作骨架，把他的两份文档和 阿良良木夕 的保姆文档揉进去，再用 poe2brain 的数据把技能、天赋、底材、任务奖励逐条核了一遍。<b>天赋树已按 1.0.0 重排</b>（2026-12-12，用的是官方导出的 1.0.0 天赋树数据）。'
               '路线是：{{Monk}} 起手用长杖打 {{Glacial Cascade}}，头 4 个天赋点先拿起点旁边那串攻击伤害，攒够 %d 个天赋点（约 %d 级）就点出 [[64601]] 改空手，'
               '接着一路点到 [[53150]]（%d 级），22 级加一个 {{Ferocious Roar}}，<b>28 级在第二章尾王前一次性转 {{Shield Wall}}</b>。' % (
                   P.point_no(P.HP), P.level_of(P.HP), P.level_of(P.HB)), 'lead'))
    h.append(figure(timeline(), '整条路线一张图。等级按 大K 的速通节奏标注；第一次打的人每个节点晚 1–2 级很正常。'))
    h.append('<div class="grid2">')
    h.append('<div class="panel"><h4>五句话路线</h4>' + ol([
        '<b>1–13 级（第一章）</b>：{{Glacial Cascade}} + {{Frost Bomb}} + {{Frozen Locus}}，10 级开 {{Herald of Ice}}。前 11 级拿长杖，头 4 个天赋点点起点旁边的攻击伤害（共 +36%）；<b>攒够 15 个天赋点（约 12 级）就点出 [[64601]]，脱掉长杖空手打</b>。',
        '<b>14–21 级（第二章前半）</b>：继续空手冰刺，天赋从空掌接着往右下走，<b>20 级点出 [[53150]]</b>；同时开始囤盾墙要用的东西：7 级以上的技能宝石、没切的辅助宝石、三孔、棱镜、金币。',
        '<b>22–27 级（第二章后半）</b>：继续空手冰刺。第一颗 7 级宝石学 {{Ferocious Roar}}，吼一下怒气就满；天赋补攻击伤害、范围和攻速；26 级拿到的 8 级宝石留着。',
        '<b>28 级（{{z:The Dreadnought}} 刷到 28 级后回城）</b>：赌一面 {{Rampart Tower Shield}}，洗掉空掌那 1 点，换上 {{Shield Wall}} 和 {{Shockwave Totem}}，然后去打尾王。',
        '<b>第三、四章</b>：立墙，让图腾和战吼把它震碎，一路推过去。第一次升华点 {{Hollow Form Technique}}，之后盾墙插进 {{s:Hollow Form}} 里放。200 多护甲的盾能打完第四章，间章换 600 以上的盾。',
    ]) + '</div>')
    h.append('<div class="panel"><h4>开打前要知道的三件事</h4>' + ul([
        '<b>盾墙的伤害看盾，不看武器。</b>盾牌上每 15 点护甲给盾墙加 5–7 点物理伤害，武器伤害完全不算。右手武器只看两样：给不给“近战技能等级”，以及攻速（它决定震波图腾砸地的频率，升华后还决定 Hollow Form 放盾墙的节奏）。',
        '<b>墙要自己震碎才疼。</b>被你的战吼、猛击（包括震波图腾的砸地）或重盾冲锋震碎的墙伤害翻倍；所以手法永远是“先立墙，再碎”。',
        '<b>为什么是 28 级而不是 22 级。</b>盾墙 22 级就能学，但 28 级才有壁垒塔盾和 8 级宝石，墙的单段伤害大约是 22 级硬转的两倍；22–27 级冰刺完全够用。大K 本人在这期视频里就是 28 级转的。想提前转的条件见“为什么 28 级才转”。',
    ]) + '</div></div>')
    h.append(callout('tip', '同一套加点和技能还做成了游戏内 Build Planner 能读的文件，点文件名就能下载：' + build_link('_全树') + '。'
                            '它是全期版，什么都不跟等级走：整棵天赋树一次显示出来，每个点的悬停备注第一行写着它是第几点，手上有几个天赋点就点到第几号；'
                            '技能、辅助宝石和装备栏也是全部列出，备注里写着属于哪个阶段、插第几孔。提前转盾墙也用它。'
                            '把下载的文件复制到“文档 → My Games → Path of Exile 2 → BuildPlanner”文件夹（直接放在里面，不要再套子文件夹），游戏里打开天赋树，点左上角的 Build Planner 图标就能选到。'
                            '这个格式官方标注为实验性；文件做过离线校验。', '配套的游戏内文件'))
    h.append(callout('warn', '<b>1.0.0 已上线（12 月 11 日），本文在 12 月 12 日按 1.0 改过一遍。</b>改了的：整条天赋路线（官方 1.0.0 天赋树导出数据）、技能和辅助宝石的说明与阶级（poe2brain 的 1.0 数据库）、'
                             '补丁说明里和这套 BD 有关的数值（下表）。<b>没重新核对的</b>：逐图流程、哪张图掉什么宝石、Boss 打法，这些仍然来自 0.5.5 时期的视频和文档；1.0 的剧情如果有改动，以游戏里为准。'
                             '文中凡是写着“赛季奖励”的东西都属于 0.5.5 那个赛季。'
                             '盾墙各级伤害、空掌伤害表、Hollow Form 的攻速比例取自 0.5 版的 Path of Building 数据，1.0 补丁说明里没有提到它们有改动。', '版本'))
    h.append('<h3 id="v10">1.0 对这套 BD 的改动</h3>')
    h.append(table(['内容', '1.0 改成了什么', '本文怎么处理'], V10, 'wide'))
    h.append(p('表里的技能和辅助改动来自官方 1.0.0 补丁说明（poe2brain 整理的改动表，出处 pathofexile2.com/community/post/683）；天赋的改动是把 0.5 和 1.0 两版天赋树数据逐点对比出来的。', 'fine'))
    return ''.join(h)


def sec_mech():
    h = []
    # --- Glacial Cascade combo
    h.append('<h3 id="m-gc">冰川之刺三件套</h3>')
    h.append(table(['技能', '它做什么（poe2brain 原文意译）', '怎么用'], [
        ('{{Glacial Cascade}}', '向上挥杖放出一条冰裂，连续爆出几段伤害，最后一根是大冰刺。被冻住的敌人挨到最后一根会吃到重击（同时解除冰冻）；冰晶被最后一根戳到会爆炸。', '主输出。永远用<b>最远那根</b>去打目标。'),
        ('{{Frost Bomb}}', '放一个脉冲冰球，每次脉冲给附近敌人上元素曝露，时间到后爆炸造成冰伤。', '开怪第一手，打 Boss 全程续着。曝露 = 抗性 −20%，持续 4 秒。'),
        ('{{Frozen Locus}}', '向后跳一步并在原地留下一颗冰晶，你和敌人都能打它，打碎就冰爆。可以在施放别的技能时使用。', '视频里叫“下蛋”。清怪主力，也是位移。'),
    ], 'wide'))
    h.append(setup('标准连招', [
        ('Frost Bomb', [], '① 扔进怪堆，上曝露'),
        ('Frozen Locus', [], '② 贴脸“下蛋”，人会自动往后跳'),
        ('Glacial Cascade', [], '③ 需要的话翻滚再拉开一点，用末端大冰刺戳爆冰晶'),
    ], '对攻击欲望强的小怪可以只做 ①②：下完蛋直接走，它们自己会把冰晶打爆（视频第二章 00:00、02:00）。走出冰刺射程还没炸就回头补一发。'))
    h.append(callout('crit', '冰晶放下去之后离你太近，冰刺的末端会越过它。<b>放完先翻滚一下再出冰刺</b>，这是这套手法最容易翻车的地方（视频第一章 07:00、10:00）。'))
    # --- Hollow Palm
    h.append('<h3 id="m-hp">' + fmt('空掌之术 [[64601]]') + '</h3>')
    h.append(p('两只手都空着时，可以把原本要长杖的攻击照常放出来，并且把基础物理伤害换成一个只跟<b>技能宝石等级</b>挂钩的数值。'
               '另外护甲装备上每 75 点闪避给 1% 更多攻速，每 10 点能量护盾给 +0.1% 暴击率。武器组 I 必须主副手都空；魔符放在武器组 II 不影响。'))
    rows = []
    h.append(p('<b>什么时候点</b>：1.0 的树上，从起点走到它最少要 13 个天赋点（起点旁第一个攻击伤害小点、11 个属性点，再加它自己）。'
               '本文主线不走最短的那条，而是先把起点旁边新加的一串攻击伤害拿完（[[10364|s]]、[[42857|s]]、[[7576|s]]、[[33866|s]]，共 +36%），'
               '经 [[49220|s]] 接回属性点，<b>第 15 点点到空掌，约 12 级</b>（鸦铃和 Una 的两本书都拿了的话；少一本书晚一到两级）。'
               '多花的 2 点换来的是 2–11 级全程多 26% 攻击伤害和 8% 技能速度，而且这几个点转盾墙后照样生效。'))
    h.append(table(['点出时机', '在它之前点的东西', '适合谁'], [
        ('<b>第 15 点，约 12 级</b>（本文主线）', '起点旁 4 个攻击伤害小点（共 +36%）、[[49220|s]]（技能速度 +8%，敏捷智慧各 +5）、9 个属性点', '默认。前 11 级靠这 36% 和杖子打'),
        ('第 13 点，约 11 级', '起点旁第一个攻击伤害小点（+10%）、11 个属性点', '只想最早空手：第一点之后改走另一侧的两个属性点。早一级，但那两个属性点以后用不上，剩下 3 个攻击伤害小点要回头补 4 点'),
    ]))
    h.append(p('<b>为什么越早越好</b>：技能宝石 4 级（角色 10 级可用）时，空掌的基础物理是 37–55，平均 46；11 级商店里的 {{s:Gothic Quarterstaff}} 白板是 16–26，平均 21。'
               '天赋上的攻击伤害是“提高”（和别的提高相加），空掌换掉的是基础伤害，所以杖子面板上的伤害（物理加元素）平均不到 30 的话，到点就脱杖子。'
               'PoB2 的数据里，空手的基础攻击速度是每秒 1.65 次，长杖是 1.4 次；基础暴击率空手 5%，长杖 10–12%。'
               '代价是脱掉杖子后，杖子上的符文和词缀就都没了。'
               '大K 的说法是手生或者武器差就 13–14 级转空手；他那局杖子好，拖到了 17–18 级。'))
    for gl in (3, 4, 5, 6, 7, 8):
        a, b = Z.HOLLOW_PALM[gl]
        rows.append(('空掌 · 技能 %d 级' % gl, '角色 %d 级可用' % Z.GEM_REQ_LEVEL[gl], (a + b) / 2.0, '%d–%d' % (a, b), 'acc',
                     '空掌之术，技能宝石 %d 级：基础物理 %d–%d' % (gl, a, b)))
    for en, _zh, lv, a, b in Z.STAVES[1:]:
        from g_core import zh_names
        zi, zc = zh_names(en)
        rows.append(((zi or zc or en) + ' ' + en, '白装底材 · 掉落等级 %d' % lv, (a + b) / 2.0, '%d–%d' % (a, b), 'mut',
                     '%s（白装）：物理 %d–%d' % (en, a, b)))
    h.append(figure(bars(rows, 110, '空掌之术的基础伤害与各级长杖白装底材对比', legend=[('acc', '空掌之术（按技能等级）'), ('mut', '长杖白装底材')],
                         table_head=['项目', '基础物理伤害', '说明']),
                    '基础物理伤害对比（条长 = 平均值）。长杖这里只算白装底材；一根带点伤和物理百分比的好杖子能翻一两倍，所以 大K 那局手里的杖子特别好，就拖到 17–18 级才转空手。数据来自 PoB2 的 hollowPalmAddedPhys 表与底材表。'))
    # --- Shield Wall
    h.append('<h3 id="m-sw">' + fmt('盾墙 {{Shield Wall}}') + '</h3>')
    h.append(ul([
        '<b>门槛</b>：7 级技能宝石起步（角色 22 级），必须装备盾牌；力量系技能，7 级宝石要 41 力量，8 级 48。本文在 28 级用 8 级宝石直接学。',
        '<b>伤害来源</b>：技能自带一段基础物理 + <b>盾牌上每 15 点护甲 5–7 点物理</b>，再乘技能倍率（7 级 108%，8 级 115%）。它是“非武器攻击”，武器面板完全不参与。',
        '<b>震碎翻倍</b>：墙被你自己的猛击 Slam、战吼 Warcry 或 {{Shield Charge}} 震碎时，伤害总增 100%。宝石每 1% 品质再 +2%，20 品质就是 140%。所以 {{Gemcutter\'s Prism}} 全部留给它。',
        '<b>节奏</b>：出手时间固定 1 秒（1.0 从 1.25 秒改的），暴击 5%，墙存在 6 秒，同时最多 2 道。墙刚立起的半秒内如果不是被你自己震碎的，伤害会被大幅压低。',
        '<b>加伤渠道</b>（大K 原话的意思）：盾牌护甲、戒指和手套上的点伤、武器/手套/项链上的“近战技能等级”。',
    ]))
    rows = []
    for arm in (100, 150, 200, 280, 400, 600, 1000):
        a, b = Z.shield_wall_base(8, arm)
        note = {150: '提前转时的过渡盾', 280: '大K 28 级赌到的盾', 600: '间章目标', 1000: '大K：T15 的量级'}.get(arm, '')
        rows.append(('盾牌护甲 %d' % arm, note, (a + b) / 2.0, '%d–%d' % (a, b), 'acc', '盾墙 8 级 + %d 护甲的盾：基础物理 %d–%d（未乘 115%% 倍率和震碎加成）' % (arm, a, b)))
    h.append(figure(bars(rows, 520, '盾牌护甲与盾墙基础伤害的关系', table_head=['盾牌护甲', '盾墙基础物理', '说明']),
                    '盾墙 8 级时，不同护甲的盾给出的基础物理伤害（未乘技能倍率与震碎加成）。每多 100 护甲大约多 40 点平均伤害，这就是“做盾大于一切”的原因。公式来自 PoB2 的 ShieldWallPlayer。'))
    h.append('<h3 id="m-bug">论坛上报的“盾墙约 4 倍伤害”（可能是 bug）</h3>')
    h.append(p('官方论坛的 Early Access Bug Reports 版有一帖（<a href="https://www.pathofexile.com/forum/view-thread/4022589" rel="noopener">view-thread/4022589</a>，k4lag 发于 2026-12-05，12-07 最后编辑），内容概括如下：'))
    h.append(ul([
        '<b>现象</b>：非战士职业放 {{s:Shield Wall}}（发帖人测的是武圣），只要点了<b>任意一个“带条件的击中类”核心天赋</b>，并且条件满足，墙被震碎时的伤害会跳到大约 4 倍。',
        '<b>不叠加</b>：再点第二个这类天赋，只是正常地相加，不会变成 16 倍。发帖人的说法是“一次性的开关”。',
        '<b>放法无关</b>：手放和放进 {{s:Hollow Form}} 都一样；他是用 {{s:Shockwave Totem}} 或战吼去碎墙的。',
        '<b>帖子举的天赋</b>：Serrated Edges（对稀有 / 传奇敌人攻击伤害 +30%）、[[60138|s]]、[[38459|s]]、Harness the Elements（敌人身上每种元素异常状态让伤害 +20%）。',
        '<b>回帖</b>：只有一位玩家质疑“是不是和职业无关”；发帖人补充说同样的天赋在战士上只有正常加成，他猜是震碎的“伤害总增 100%”被算了两次（2 × 2 = 4）。<b>没有官方回复，也没有别人复现。</b>',
    ]))
    h.append(p('<b>本文怎么用</b>：0.5.5 的路线 28 级点 Serrated Edges，正好就是帖子里的第一个例子。1.0 把它换成了毒系的 Infused Edge，同一圈里条件相同（目标是稀有或传奇）的只剩 [[53150]]，'
               '所以用它顶替，并且提到 %d 级点：空掌后面的属性点直接通到它，不用等洗点。%d 级的 [[60138|s]] 也在帖子的名单上，它的条件是目标身上有异常状态。' % (P.level_of(P.HB), P.level_of(60138))))
    h.append(callout('warn', '<b>这是没有证实的东西，别把伤害预期建在它上面。</b>'
                             '① 帖子是 0.5.5 时发的，1.0 里还在不在没人知道；② [[53150|s]] 是 1.0 的新天赋，不在帖子的名单里，是按“条件相同”推的；'
                             '③ 条件满足才算：[[53150|s]] 只对稀有和传奇怪生效，打白怪蓝怪没有这一段；④ 官方随时可能修。'
                             '好在不靠 bug 它也不亏：对稀有和传奇 +50% 击中伤害，是这条路上打 Boss 最划算的一个点。'
                             '<b>自己验证</b>（帖子的步骤）：转盾墙后找一只稀有怪，看一次墙被震碎的伤害；花 1 点的钱洗掉 [[53150|s]] 再看一次。差 4 倍左右就是还在，只差几成就是正常。', '先说清楚'))
    h.append('<h3 id="m-break">谁能把墙震碎</h3>')
    h.append(table(['技能', '类型', '除了碎墙还给什么', '最早'], [
        ('{{Ferocious Roar}}', '战吼 · 变熊', '附近有敌人时立刻获得怒气，并让之后的攻击带破甲。冷却 8 秒。大K：对着 Boss 吼一下怒气直接满。', '22 级（7 级宝石）；冰刺阶段就开始用'),
        ('{{Infernal Cry}}', '战吼', '强化之后的近战攻击；被吼到的敌人死亡时燃爆。冷却 8 秒。', '6 级（3 级宝石）'),
        ('{{Fortifying Cry}}', '战吼', '给自己一层守护 Guard；之后盾牌攻击造成伤害时触发盾波 Shield Wave。', '31 级（9 级宝石）'),
        ('{{Pounce}}', '猛击 · 变狼 · 位移', '跳到目标点砸地，并自动给最高稀有度的敌人挂印记。冷却约 5 秒。', '6 级（3 级宝石）'),
        ('{{Shockwave Totem}}', '图腾 · 猛击', '图腾自己不停砸地，砸地是猛击，所以能替你碎墙；频率是武器攻速的一半。伤害很低，它是“自动碎墙机”。详见下面“震波图腾”一段。', '6 级（3 级宝石）；本文 28 级学'),
        ('{{Shield Charge}}', '位移 · 引导', '举盾冲锋，路上能格挡。技能说明里点名它能碎墙。', '6 级（3 级宝石）'),
    ], 'wide'))
    h.append(callout('info', '<b>怒气 Rage</b>：每点怒气让攻击伤害总增 1%，上限 30 点；获得怒气后 4 秒内不掉，之后每 0.2 秒掉 1 点。'
                             '熊吼和带 {{s:Raging Cry}} 的战吼都是为了把这 30% 一口气拉满。', '名词'))
    # --- Shockwave Totem
    h.append('<h3 id="m-totem">' + fmt('震波图腾 {{Shockwave Totem}}') + '</h3>')
    h.append(ul([
        '<b>它做什么</b>（poe2brain 原文意译）：立一根图腾，图腾反复砸地，伤害周围的敌人；砸地还会引爆锯齿地面。变身状态下也能放。',
        '<b>在这套里的用途</b>：自动碎墙。盾墙的说明写的是“你的猛击会把墙震碎”，图腾的砸地在数据里就是猛击 Slam 类型，大K 的视频里也确实是这么碎的。图腾自己砸，不占你的出手时间，你只管连点盾墙。',
        '<b>频率</b>：砸地速度是你武器攻速的一半（PoB2 数据）。1.7 攻速的 {{s:Winged Spear}} 是每秒 0.85 次，1.45 攻速的单手锤是每秒约 0.73 次。这就是 大K 说“矛让盾墙手感更快”的来源。',
        '<b>伤害</b>：很低。3 级时每次砸地只有武器伤害的 30%，7 级 40%，13 级 52%，而这套 BD 的武器本来就不管伤害。所以它不用追等级，也不用给它配伤害辅助。',
        '<b>限制</b>：一根持续 12 秒，同时只能有 1 根；施放 0.6 秒，{{s:Urgent Totems I}} 让它放得更快。',
        '<b>为什么 28 级之前不用</b>：冰刺阶段没有墙可碎，它自己的伤害又低，放它只是白占一个技能位和一颗技能宝石。从转盾墙那一刻起它就是常驻技能。',
    ]))
    h.append('<h3 id="m-hf">' + fmt('{{Hollow Form}}：武圣放盾墙的方式') + '</h3>')
    h.append(p('{{Martial Artist}} 的升华技能，升华点是 {{Hollow Form Technique}}，第一次升华的 2 点就能拿到。它是一个“里面再插一个技能”的技能：把一个近战攻击的技能宝石放进去，按住它，分身就在目标位置附近替你把那个技能放一次，并且会尽量对准离它最近的敌人。把 {{s:Shield Wall}} 放进去，立墙这件事就交给分身了，出手节奏也从此跟着武器攻速走。'))
    h.append(table(['放法', '出手节奏由什么决定', '基础频率'], [
        ('手放 {{s:Shield Wall}}', '盾墙自己的出手时间 1 秒（1.0；之前是 1.25 秒），和武器无关', '1.00 次 / 秒'),
        ('{{s:Hollow Form}}，右手 1.45 攻速的单手锤', '武器攻速 × 70%', '约 1.02 次 / 秒'),
        ('{{s:Hollow Form}}，右手 1.55 攻速的 {{s:Slim Mace}}', '武器攻速 × 70%', '约 1.09 次 / 秒'),
        ('{{s:Hollow Form}}，右手 1.7 攻速的 {{s:Winged Spear}}', '武器攻速 × 70%', '1.19 次 / 秒'),
    ], 'wide'))
    h.append(p('基础频率没算任何攻速加成；这是按住不放的技能，还有起手和收手时间，实际会略低。数字按 PoB2 的攻速公式算出，阿良文档里的技能面板截图写的也是“攻击速度：70% 基础”。', 'fine'))
    h.append(ul([
        '<b>1.0 之后手放和分身差不多快</b>：盾墙自己的出手时间降到 1 秒以后，白板 1.45 攻速的锤配 Hollow Form（约 1.02 次 / 秒）和手放（1.00 次 / 秒）基本一样，要 1.55 以上的武器、或者有攻速加成，分身才明显更快。'
        'Hollow Form 的好处还剩两条：分身会自己对准最近的敌人；它的格子可以再插 {{s:Earthquake}}（下面“社区的放法”）。代价见下一条。0.5.5 时手放只有 0.80 次 / 秒，差距比现在大。',
        '<b>所以右手要拿快武器</b>：同样是白板，1.7 攻速的矛比 1.45 的锤多出大约 17% 的墙。大K 说矛让盾墙手感好很多，在武圣身上这句话有两层意思：一层是震波图腾（上一段），一层就是这里。只有一种情况必须拿锤：想把 {{s:Earthquake}} 也插进来（下面“社区的放法”），因为震地只能用锤放。',
        '<b>代价</b>：分身放的技能攻速总降 30%（墙落地慢一拍）、伤害总降 15%；每造一个分身花掉盾墙 80% 的魔力消耗；按住时可以走动，但会明显变慢（数据：出手时移动速度总降 80%，随后逐步回升）。',
        '<b>不需要暴击球</b>：1.0 给 Hollow Form 加了一句“使用这个技能期间无法获得暴击球”，所以下面说的情况只会发生在放它之前就已经攒了球的时候。手里有暴击球（Power Charge）时 Hollow Form 会消耗一个，多造 2 个分身，一次出 3 个，也就是一次立 3 道墙。可盾墙同时最多只能有 2 道（技能数据：Limit 2 active Shield Walls），第 3 道没有位置，只能和别的墙互相顶，这就是“墙之间会冲突”。3 个分身还各收一次魔力（每个是盾墙消耗的 80%）。数据里另有一条：墙立起来 0.5 秒内被不是你的东西弄碎，伤害总降 80%；被顶掉的墙是不是按这条算、会不会爆，数据里没写。结论不变：这套不找暴击球来源。通向 {{s:Hollow Form Technique}} 的那个小点写着“获得暴击球时 10% 几率多拿一个”，它只是过路点。',
        '<b>想让 3 个分身都有用</b>，要先把上限加到 3：{{s:Overabundance I}} 让有上限的技能上限 +1，代价是持续时间总降 50%（盾墙从 6 秒变 3 秒）。那是另一种配法，开荒用不到。',
        '<b>条件</b>：右手要拿近战武器（单手锤、长矛都算）。分身不能放需要按住的技能和带使用条件的技能；盾墙是普通的近战攻击，按数据里的技能类型可以插。',
        '<b>格子（孔）</b>：这个技能不能用工匠石开孔，格子随它的等级自己长（阿良文档，他的截图里 14 级时是 4 格）。一篇武圣盾墙的图文攻略给了具体节点：一开始 2 格，角色 36 级开第 3 格，进间章开第 4 格，90 级开第 5 格。盾墙和它的辅助占的都是这些格子，盾墙宝石自己的孔放进来以后就闲置了。',
        '<b>社区的放法：盾墙 + 震地</b>（同一篇攻略）：第一格 {{s:Shield Wall}}，第二格 {{s:Earthquake}}，顺序不能反。按住 Hollow Form，分身先立墙，等震地出来墙就碎了。震地是猛击，被你的技能震碎的墙伤害总增 100%，所以不放图腾、不按战吼也能碎墙，清怪一个键按到底。代价：震地只能用锤放，右手不能拿矛；35 级前只有 2 格，放了震地，盾墙就暂时没有辅助。和“第二格放辅助”的放法怎么选，见“28 级转型与技能搭配”。',
        '<b>数据里查不到、要进游戏确认的</b>：上面的格子数和“盾墙 + 震地”的放法（来自攻略，不是数据）；分身是不是严格先立墙再震地；分身的震地算不算“你的技能”；超出 2 道上限的墙怎么结算。',
    ]))
    # --- requirements
    h.append('<h3 id="m-req">属性够不够：技能变灰的原因</h3>')
    h.append(p('{{Monk}} 出生属性是 7 力量 / 11 敏捷 / 11 智慧，每个属性小点 +5 且可以任选。技能宝石的属性需求只跟它的<b>需求等级</b>有关（PoB2 源码里的游戏内公式）：'))
    rows = []
    for gl in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13):
        rows.append((str(gl), str(Z.GEM_REQ_LEVEL[gl]), str(Z.attr_req(gl, 100)), '各 ' + str(Z.attr_req(gl, 50))))
    h.append(table(['技能宝石等级', '角色等级需求', '单属性技能（如盾墙、寒霜爆）', '双属性技能（如冰川之刺、熊吼）'], rows, 'num'))
    h.append(ul([
        '<b>辅助宝石另算</b>：全身每镶一颗辅助宝石，就要 5 点对应颜色的属性（红 = 力量，绿 = 敏捷，蓝 = 智慧），累加计算。所以第二颗红色辅助要 10 力量，出生的 7 点不够，这就是 大K 说“7 级一定要点一点力量”的原因。',
        '<b>寒霜爆 5 级要 28 智慧</b>。出生 11 + 两个智慧小点 + [[49220|s]] 的 +5 也只有 26，差的 2 点靠装备，不够就先停在 4 级（21 智慧）。视频里 大K 的寒霜爆也因此灰了好一阵。',
        '<b>盾墙 7 级要 41 力量，8 级 48，10 级 65</b>。按本文的加点顺序，17 级起就有 %d 力量，28 级是 %d，36 级 %d，够用；之后属性小点默认全给力量（每点力量还 +2 生命）。' % (P.attrs_at(17)[0], P.attrs_at(28)[0], P.attrs_at(36)[0]),
        '<b>熊吼是力量 / 智慧双属性</b>：7 级各 24。按本文加点 22 级时是 %d 力量 / %d 智慧，学得了。' % (P.attrs_at(22)[0], P.attrs_at(22)[2]) + '想升到 8 级要 28 智慧，智慧不够就先不升，它的作用不靠等级。',
    ]))
    return ''.join(h)


def _sw_hit(gl, arm, q):
    a, b = Z.shield_wall_base(gl, arm)
    m = Z.SHIELD_WALL[gl][2] / 100.0
    k = 2.0 + 0.02 * q
    return a * m * k, b * m * k


def sec_2228():
    h = []
    h.append(p('盾墙 22 级就能学（7 级技能宝石的需求等级），大K 的文档写的也是常规的 22 级转型。但他在这期视频里明确改了：继续空手冰刺到 28 级，在第二章尾王前一次性转（视频第一章 00:30、第二章 26:00–28:00、36:00、45:00）。本文按这个打法写。他的理由，加上数据能核对的部分：'))
    h.append(ol([
        '<b>盾</b>：22 级只找得到过渡盾。{{Rampart Tower Shield}} 要 28 级才能用，他是 28 级把金币全拿去赌盾的。',
        '<b>宝石</b>：盾墙很吃辅助宝石和宝石孔，22 级时凑不齐；8 级技能宝石也要 26 级左右才拿到。',
        '<b>天赋</b>：0.5.5 时他要等 28 级洗点才点得到 Serrated Edges。1.0 里这个位置换成了 [[53150]]，本文 %d 级就点好了，这一条不再是等到 28 级的理由。' % P.level_of(P.HB),
        '<b>Boss</b>：他说 {{b:Zalmarath, the Colossus}} 火抗高还带重甲，对盾墙不友好（这条只来自视频）。',
        '<b>没必要</b>：他说选盾墙是为了异界初期，冰刺开荒本身够用。提前转换不来通关速度，只是提前进入弱势期。',
    ]))
    rows = []
    for lab, sub, gl, arm, q in [('22 级硬转', '盾墙 7 级 · 150 护甲 · 0 品质', 7, 150, 0), ('26 级', '盾墙 8 级 · 150 护甲 · 0 品质', 8, 150, 0),
                                 ('28 级转型', '盾墙 8 级 · 280 护甲 · 20 品质', 8, 280, 20), ('间章', '盾墙 13 级 · 600 护甲 · 20 品质', 13, 600, 20)]:
        a, b = _sw_hit(gl, arm, q)
        rows.append((lab, sub, (a + b) / 2.0, '%d–%d' % (round(a), round(b)), 'acc', '%s：%s，被自己震碎时单段 %d–%d' % (lab, sub, round(a), round(b))))
    h.append(figure(bars(rows, 1350, '不同阶段盾墙被震碎时的单段伤害', table_head=['阶段', '震碎单段伤害', '条件']),
                    '盾墙被自己震碎时的单段伤害（技能自身：基础伤害 × 技能倍率 × 震碎加成；不含天赋、怒气和辅助宝石）。28 级转型时大约是 22 级硬转的两倍，差距主要来自盾牌护甲和宝石品质。'))
    h.append('<div class="grid2">')
    h.append('<div class="panel"><h4>本文主线：28 级转</h4>' + ul([
        '22–27 级继续空手冰刺。第一颗 7 级宝石学 {{Ferocious Roar}}：吼一下怒气就满，冰刺也吃得到。',
        '这几级的天赋点补攻击伤害、范围和攻速：[[36931|s]]、[[1420|s]]、[[25971|s]]，转盾墙后全部继续生效。[[53150|s]] 在 20 级已经点好。',
        '26 级拿到的 8 级技能宝石留着，金币攒着。28 级回城：赌盾、洗掉空掌 1 点、换技能，一次做完，然后打尾王。',
    ]) + '</div>')
    h.append('<div class="panel"><h4>什么时候可以提前转</h4>' + ul([
        '门槛是盾，不是等级：手里已经有一面 200 护甲左右的塔盾（大K 文档：200 以上可以打通第四章）。',
        '或者冰刺的手法实在打不顺。',
        '技能和辅助宝石照“全期技能与辅助”一节配，那张表不看等级。和 28 级转的差别只在学盾墙的宝石、盾、以及洗出来的那 1 点怎么点，逐项写在“28 级转型与技能搭配”最后的<a href="#early">提前转</a>里。伤害会比 28 级转型低一截，属正常。',
    ]) + '</div></div>')
    h.append('<h4>28 级转型前的检查清单</h4>')
    h.append(table(['要有什么', '用来做什么', '从哪来'], [
        ('8 级 {{Uncut Skill Gem}} × 1', '学 {{s:Shield Wall}}（48 力量）', '{{b:Tor Gul, the Defiler}}，约 26 级。拿到先别用'),
        ('7 级 {{Uncut Skill Gem}} × 1', '22 级就学 {{s:Ferocious Roar}}', '第二章三条支线先打 {{z:Mastodon Badlands}} 那条，再打 {{z:Keth}}，蛇女的奖励会从 6 级变成 7 级（视频第二章 16:00）'),
        ('3 级以上技能宝石 × 1–2', '{{s:Shockwave Totem}}；再多一颗学 {{s:Shield Charge}}', '这段路上多出来的技能宝石都留着'),
        ('已经会的技能', '{{s:Pounce}}、{{s:Infernal Cry}}', '第一章就学了，转型后继续用'),
        ('塔盾', '{{Rampart Tower Shield}}（28 级、42 力量），护甲 200 以上，争取 280', '商店先留一面保底，再把金币拿去赌'),
        ('力量 48 以上', '盾墙 8 级的硬需求', '按本文加点，28 级是 %d' % P.attrs_at(28)[0]),
        ('没切的 {{Uncut Support Gem}}', '28 级还要 4 颗 1 级、1 颗 2 级（另有两颗在 23–24 级先切）', '14 级起新拿到的辅助宝石，除了文中点名要切的都别切'),
        ('三孔和棱镜', '{{s:Lesser Jeweller\'s Orb}} 一颗、{{s:Gemcutter\'s Prism}} 若干，全用在盾墙上', '赛季奖励、神龛、掉落'),
        ('精魂宝石 × 1', '学 {{s:Herald of Ash}}', '{{z:Mawdun Quarry}} 的赛季奖励（5 级），或任何精魂宝石'),
        ('魔符 talisman', '放武器组 II', '熊吼和狼扑都要变身；第一章就该有了'),
        ('金币', '赌盾 + 洗 1 点', '第二章后半别乱花'),
    ], 'wide'))
    h.append(callout('tip', '28 级没赌到好盾也照样转：先用商店里那面保底的，之后每升一级回城看一眼，见到护甲更高的就换。盾是这套 BD 里唯一值得砸钱的部位。'))
    return ''.join(h)


LV = {
    1: (["The Riverbank"], '第一颗 {{s:Uncut Skill Gem}} → 学 {{Glacial Cascade}}', '起手长杖直接装备；进营地把用不上的全卖掉。'),
    2: (["Clearfell"], 'Beira 正下方宝石点的技能宝石 → {{Frost Bomb}}', '打 Beira 拿 +10% 冰抗。'),
    3: (["Clearfell", "The Grelwood"], '', '商店和掉落里留意魔符，放武器组 II 变狼赶路。'),
    4: (["The Grelwood"], '女巫小屋的辅助宝石 → {{Elemental Armament I}}；野外 Boss 的 2 级宝石 → {{Frozen Locus}}', ''),
    5: (["The Red Vale"], '打 Boss 前把 Elemental Armament I 从轨迹换到冰刺', ''),
    6: (["The Grim Tangle", "Cemetery of the Eternals"], '3 级技能宝石 → {{Glacial Cascade}} 升 3 级（各 9 敏 / 智）', '给长杖打孔上符文，别省。'),
    7: (["Tomb of the Consort", "Mausoleum of the Praetor"], '墓里精英的辅助宝石 → {{Concentrated Area}}（冰刺）；3 级宝石 → {{Pounce}}（9 力 / 9 智）', '这一点选力量。'),
    8: (["Hunting Grounds"], '精英的辅助宝石 → {{Ice Bite I}}（轨迹）', 'Crowbell 的书 +2 点。'),
    9: (["Freythorn"], '辅助宝石 → {{Rage I}}（冰刺；第二颗红辅助，要 10 力量）', ''),
    10: (["Freythorn", "Ogham Farmlands"], '迷雾之王 +30 精魂 → {{Herald of Ice}}；多的 3 级宝石 → {{Infernal Cry}}（14 力量）；4 级宝石 → 冰刺升 4 级（各 13）', '10 级是清怪质变点。'),
    11: (["Ogham Farmlands", "Ogham Village"], '{{Magnified Area I}} → Herald of Ice', 'Una 的书 +2 点，到这里是 14 点，空掌是下一点；换 10 级药剂。见到 {{s:Slim Mace}}（1.55 攻速的单手锤）可以留一把，升华后的“盾墙 + 震地”放法要用锤。'),
    12: (["The Manor Ramparts", "Ogham Manor"], '★ 升到 12 级点出空掌（第 15 点），<b>脱掉长杖</b>', 'Candlemass +20 生命。杖子面板伤害平均 30 以上的可以晚点再脱。速通 12 级就打狼王。'),
    13: (["Ogham Manor"], '打完 Geonor 回营地领 5 级技能宝石', '第一次打建议 13–14 级再进 Boss 房。'),
    14: (["Vastiri Outskirts"], '5 级宝石 → {{Frozen Locus}} 升 5 级（各 17）；2 级辅助 → {{Elemental Armament II}}（轨迹），I 挪给 Herald of Ice', '寒霜爆 5 级要 28 智慧，不够先不升。'),
    15: (["Mawdun Quarry"], '赛季奖励的 5 级 {{s:Uncut Spirit Gem}} 留着', ''),
    16: (["Mawdun Mine"], '商店留一把 {{Winged Spear}}（25 敏捷）备用', '16 级起可以打高自己 4 级的图。'),
    17: (["Traitor's Passage"], '第二颗 2 级辅助 → {{Potent Exposure}}（寒霜爆）；{{Gemcutter\'s Prism}} 留着', 'Balbala 可打可不打。'),
    18: (["The Halani Gates", "Mastodon Badlands"], '6 级技能宝石 → {{Glacial Cascade}} 升 6 级（各 20）', '7 级及以上的技能宝石从现在起全部囤着。'),
    19: (["Mastodon Badlands", "The Bone Pits"], '', '三条支线先打这条。'),
    20: (["The Bone Pits", "Keth"], '★ 点出 [[53150|s]]；赛季奖励的三孔（{{s:Lesser Jeweller\'s Orb}}）留给盾墙', '进凯斯城至少 19 级，离开至少 20 级。'),
    21: (["Keth", "The Lost City"], 'Kabala 给 7 级技能宝石', 'Kabala 的书 +2 点；金币从现在起攒着，28 级赌盾。'),
    22: (["Buried Shrines"], '7 级宝石 → {{Ferocious Roar}}（各 24 力量 / 智慧；和狼扑一样靠武器组 II 的魔符变身）；继续空手冰刺', '在这张图升到 22 级。'),
    23: (["Valley of the Titans"], '2 级辅助宝石 → {{Raging Cry}}（熊吼）；{{Lesser Essence of Enhancement}} 留给盾', '深渊和精英都要打，这两张图要升到 24。'),
    24: (["The Titan Grotto"], '再切一颗 {{Rapid Attacks I}} 存着，28 级给盾墙', 'Zalmarath 用冰刺打：寒霜爆续着，熊吼起手。'),
    25: (["Deshar"], '', 'Final Letter 的书 +2 点；两只精英给升华门票。'),
    26: (["The Spires of Deshar"], 'Tor Gul 的 8 级技能宝石<b>留给盾墙</b>，先别用', '电抗神龛 +10%；换 30 级药剂。'),
    27: (["The Dreadnought"], '', '无畏队刷第一遍，打到 Boss 房门口回城。'),
    28: (["The Dreadnought"], '★ <b>转盾墙</b>：赌 / 买 {{Rampart Tower Shield}}（42 力量）；8 级宝石 → {{Shield Wall}}；学 {{Shockwave Totem}}；精魂宝石 → {{Herald of Ash}}', '刷第二遍到 Boss 房门口再回城转。洗掉空掌 1 点，步骤和转型后的技能搭配见“28 级转型与技能搭配”。转完打尾王。'),
    29: (["Sandswept Marsh"], '3 级辅助宝石 → {{Magnified Area II}}（盾墙）', '第二章打完后去做第一次升华：点 {{Hollow Form Technique}}，盾墙放进 {{Hollow Form}} 的第一格（这时共 2 格）。'),
    30: (["Jungle Ruins", "The Venom Crypts"], '{{Gemcutter\'s Prism}} 继续给盾墙', 'Silverfist 的书 +2 点；毒药选晕眩门槛。'),
    31: (["Infested Barrens", "Chimeral Wetlands"], '9 级宝石：{{Shield Wall}} 升 9 级（57 力量）或学 {{Fortifying Cry}}', ''),
    32: (["Chimeral Wetlands", "Jiquani's Machinarium"], '', '32 级起可以打高自己 5 级的图。'),
    33: (["Jiquani's Sanctum", "The Matlan Waterways"], '{{s:Raging Cry}} 挪给 Fortifying Cry，再配 {{s:Brutality II}}', ''),
    34: (["The Matlan Waterways"], '', '保险箱、赛季玩法都打，补经验。'),
    35: (["The Azak Bog", "The Drowned City"], 'Ignagduk +30 精魂：留给 {{Scavenged Plating}}（还要一颗精魂宝石）', ''),
    36: (["The Drowned City", "Apex of Filth"], '{{Shield Wall}} 升 10 级（65 力量）；学 {{Shield Charge}}', '{{s:Hollow Form}} 开第 3 格（攻略的说法）。'),
    37: (["Temple of Kopec", "Utzaal"], '熊吼开第三孔 → {{Cooldown Recovery I}}；精魂宝石 → 学 {{Scavenged Plating}}，多的升级 Herald of Ash', ''),
    38: (["Aggorat"], '', '献祭之心的书 +2 点；记录点重生刷到 38 级半。'),
    39: (["The Black Chambers"], '', '打 Doryani。'),
    40: (["Kingsmarch", "Isle of Kin"], '', '第四章各岛的区域等级会随你打的顺序上调。'),
    41: (["Isle of Kin"], '11 级宝石：{{Shield Wall}} 升 11 级（74 力量）', ''),
    42: (["Kedge Bay", "Journey's End"], '', ''),
    43: (["Whakapanu Island", "Singing Caverns"], '', ''),
    44: (["Eye of Hinekora"], '', '部落草药二选一。'),
    45: (["Halls of the Dead"], '', '三个试炼各二选一：+5 属性或 +5% 抗性。'),
    46: (["Abandoned Prison", "Solitary Confinement"], '12 级宝石：{{Shield Wall}} 升 12 级（82 力量）', ''),
    47: (["Shrike Island"], '', ''),
    48: (["Trial of the Ancestors"], '', '盲兽和辛格拉两本书共 +4 点。'),
    49: (["Arastas", "The Excavation"], '', ''),
    50: (["Ngakanu"], '', ''),
    51: (["Heart of the Tribe"], '', ''),
    52: (["Plunder's Point"], '13 级宝石：{{Shield Wall}} 升 13 级（92 力量）', ''),
    53: (["Plunder's Point"], '', '进间章；开始物色 600 护甲以上的盾。'),
    54: ([], '', '大K 建议 56 级左右结束剧情进异界。'),
}
ACT_OF = [(1, 13, '第一章'), (14, 28, '第二章'), (29, 39, '第三章'), (40, 54, '第四章（无字幕，按文档与任务表整理）')]


def sec_levels():
    by = P.points_by_level()
    h = [p('一行一级。<b>加点</b>列里：数字标签是升到那一级拿到的点，“书”是任务奖励的武器组天赋点（一本 2 点，当普通点用）。属性小点后面写了建议选哪种属性。'
           '地图按 大K 的速通节奏对应，第一次打请以“这张图怪物等级减 3 到 4”为准往后顺延。')]
    import re as _re
    small = lambda s: _re.sub(r'\{\{(?!s:|z:|b:)', '{{s:', s)
    h.append('<div class="tw"><table class="lvt"><colgroup><col style="width:60px"><col style="width:24%"><col style="width:30%"><col></colgroup>'
             '<thead><tr><th>等级</th><th>所在地图</th><th>加点</th><th>这一级要做的事</th></tr></thead><tbody>')
    for a, b, name in ACT_OF:
        h.append('<tr class="actrow"><td colspan="4">%s · %d–%d 级</td></tr>' % (name, a, b))
        for lv in range(a, b + 1):
            zones, act, note = LV[lv]
            pts = []
            for kind, when, nid, attr in by.get(lv, []):
                d = node(nid)
                tag = {'L': '<span class="pt pt-l">%d</span>' % lv, 'B': '<span class="pt pt-b">书</span>', 'R': '<span class="pt pt-r">洗</span>'}[kind]
                at = (' <span class="attr">选%s</span>' % attr) if (attr and d['kind'] == 'attr') else ''
                pts.append('<div class="ptl">%s%s%s</div>' % (tag, nchip(nid, small=True), at))
            if lv == P.REFUND_LV:
                pts.insert(1, '<div class="ptl refund"><span class="pt pt-r">洗掉</span>' + ''.join(nchip(i, small=True) for i in P.REFUND) + '</div>')
            zs = ''.join('<div class="zl">%s</div>' % Z.zone_block(z) for z in zones) if zones else '—'
            todo = (('<div class="act">%s</div>' % fmt(small(act))) if act else '') + (('<div class="note">%s</div>' % fmt(small(note))) if note else '')
            cls = ' class="key"' if lv in (P.level_of(P.HP), P.REFUND_LV) else ''
            h.append('<tr%s id="lv%d"><td class="lvn">%d</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
                cls, lv, lv, zs, ''.join(pts) or '—', todo or '—'))
    h.append('</tbody></table></div>')
    return ''.join(h)
