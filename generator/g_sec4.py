# -*- coding: utf-8 -*-
"""Section: whole-period skills and supports (not tied to character level), and the early-switch walkthrough."""
from g_core import fmt, esc, chip, nchip, REG
from g_html import callout, ul, ol, p, table
import g_gems as GG
import g_plan as P
import g_zones as Z

SRC = {'doc': ('资料', 's-doc'), 'data': ('数据', 's-data')}
COLOR = {'r': '红', 'g': '绿', 'b': '蓝'}


def _req(en):
    t, c = GG.tier(en), GG.colour(en)
    parts = []
    if t:
        parts.append('%d 级辅助' % t)
    if c in COLOR:
        parts.append(COLOR[c])
    return ' · '.join(parts)


def card(s):
    en = s['en']
    h = ['<div class="gcard" id="g-%s">' % en.lower().replace(' ', '-').replace("'", '')]
    h.append('<div class="gc-h">%s<span class="ph ph-%s">%s</span><span class="gc-role">%s</span></div>' % (
        chip(en), s['phase'], GG.PHASE_ZH[s['phase']], esc(s['role'])))
    learn = '。'.join(x for x in (GG.learn_line(en), s['learn'].rstrip('。')) if x)
    if learn:
        h.append('<div class="gc-l">%s。</div>' % fmt(learn))
    h.append('<ol class="gc-p">')
    n = 0
    for k in s['picks']:
        if k['alt']:
            tag = '<span class="slot slot-alt">换</span>'
        else:
            n += 1
            tag = '<span class="slot">%d</span>' % n
        lab, cls = SRC[k['src']]
        note = ('<span class="gc-n">%s</span>' % fmt(k['note'])) if k['note'] else ''
        h.append('<li>%s%s<span class="req">%s</span><span class="srcb %s">%s</span>%s</li>' % (
            tag, chip(k['en'], small=True), esc(_req(k['en'])), cls, lab, note))
    h.append('</ol>')
    if s['more']:
        h.append('<div class="gc-m">%s</div>' % fmt(s['more']))
    used = set(k['en'] for k in s['picks'])
    rec = GG.REC[en]
    if rec:
        chips = []
        for r in rec:
            c = chip(r, small=True, noicon=True)
            if r in used:
                c = c.replace('class="chip ', 'class="chip used ', 1)
            chips.append(c)
        h.append('<div class="gc-rec"><span class="lab">游戏内给这个技能推荐的辅助（%d 颗）</span>%s</div>' % (len(rec), ''.join(chips)))
    h.append('</div>')
    return ''.join(h)


def sec_allgems():
    errs = GG.validate()
    assert not errs, errs
    h = [p('这一节<b>不跟角色等级走</b>：每个技能列出它在整套打法里要插的全部辅助宝石，按孔的先后排好。'
           '手上有几个孔、几颗辅助宝石，就从上往下插几颗；提前转、晚转盾墙都照这一张表。'
           '各章里的“技能组”只是这张表在那个等级的样子，宝石从哪张图来也写在各章里。', 'lead')]
    h.append(ul([
        '<b>阶段</b>：<span class="ph ph-ice">冰刺期</span> 转盾墙之前用，转型时下掉；<span class="ph ph-wall">盾墙期</span> 转盾墙之后才用；<span class="ph ph-all">全程</span> 两个阶段都留着。分界是“转没转盾墙”，不是等级。',
        '<b>孔</b>：技能宝石自带 2 个辅助孔。{{s:Lesser Jeweller\'s Orb}} 开到 3 孔，{{s:Greater Jeweller\'s Orb}} 4 孔，{{s:Perfect Jeweller\'s Orb}} 5 孔（数据原文：把技能宝石设为 3 / 4 / 5 个辅助孔）。主线拿到的第一个三孔给盾墙。',
        '<b>“N 级辅助”</b>：切这颗辅助至少要 N 级的 {{s:Uncut Support Gem}}；高级的未切割宝石可以切低级的辅助（大K 在视频里就用 3 级的切过低级辅助）。'
        '未切割辅助宝石开始掉落的区域等级（数据）：1 级从头就有，2 级 16（第二章开头），3 级 33（第三章开头），4 级 45，5 级 55；任务奖励可能给得更早。',
        '<b>颜色</b>：全身每插一颗辅助，就要 5 点对应属性（红 = 力量，绿 = 敏捷，蓝 = 智慧），累加计算。',
        '<b>来源标签</b>：<span class="srcb s-doc">资料</span> 是 大K、阿良的文档和视频里的配法，本文主线只用这些；'
        '<span class="srcb s-data">数据</span> 是资料里空着、我从游戏数据里补的可选项，<b>没有实战验证</b>，辅助宝石有富余再考虑。',
        '<b>每张卡最下面一行</b>是游戏内给这个技能推荐的辅助，照 poe2brain 的数据原样列出，打勾的是上面已经用到的。它只是游戏的推荐名单，不代表都适合这套打法；名字悬停有说明。',
        '同一种辅助要插在两个技能上（比如两个战吼都带 {{s:Raging Cry}}），就要切两颗。',
    ]))
    for ph, title in (('ice', '冰刺期：转盾墙之前'), ('all', '全程：两个阶段都用'), ('wall', '盾墙期：转盾墙之后')):
        h.append('<h3 id="g-%s">%s</h3>' % (ph, title))
        for s in GG.SKILLS:
            if s['phase'] == ph:
                h.append(card(s))
    h.append(callout('info', '转型那一刻要做的事只有三件：把“冰刺期”的四个技能下掉，把“盾墙期”的技能学上，再按上面的顺序把辅助插好。'
                             '辅助宝石不够时的优先级（文档）：盾墙的辅助 → {{s:Raging Cry}} → {{s:Urgent Totems I}} → {{s:Mark of Siphoning}} → {{s:Mark for Death}} → {{s:Tireless}}。'
                             '步骤、洗点和升华后的放法见“28 级转型与技能搭配”；不到 28 级就转，见那一节里的“提前转”。', '转型时怎么用这张表'))
    return ''.join(h)


# ------------------------------------------------------------------ early switch (22-27)
def _str_after(lv):
    """Strength right after the refund at this level (attribute points among the refunded nodes are lost)."""
    lost = sum(5 for kind, when, nid, attr in P.PLAN if nid in P.REFUND and attr == '力量')
    return P.attrs_at(lv)[0] - lost


def _next_points(lv, n=None):
    """The next planned points after level lv (what the refunded points are spent on when switching early)."""
    n = n or len(P.REFUND)
    have = set(P.allocated_until(lv))
    out = []
    for kind, when, nid, attr in P.PLAN:
        if nid in have or nid in P.REFUND:
            continue
        out.append(nid)
        if len(out) == n:
            break
    return out


def early_switch():
    from g_sec1 import _sw_hit
    assert all(_str_after(lv) >= Z.attr_req(7, 100) for lv in range(22, 28)), [(_lv, _str_after(_lv)) for _lv in range(22, 28)]
    assert P.level_of(P.HB) <= 22, 'Honed Blade must already be allocated at the earliest switch'
    eff = next(x for x in Z.SHIELDS if x[0] == 'Effigial Tower Shield')
    ram = next(x for x in Z.SHIELDS if x[0] == 'Rampart Tower Shield')
    nref = len(P.REFUND)
    nxt = _next_points(25)
    fill = [nid for kind, when, nid, attr in P.PLAN if kind == 'R']
    a7, b7 = _sw_hit(7, 150, 0)
    a8, b8 = _sw_hit(8, 280, 20)
    vals = [(lv, _str_after(lv)) for lv in range(22, 28)]
    groups = []
    for lv, v in vals:
        if groups and groups[-1][2] == v:
            groups[-1][1] = lv
        else:
            groups.append([lv, lv, v])
    strs = '，'.join(('%d 级 %d' % (a, v)) if a == b else ('%d–%d 级 %d' % (a, b, v)) for a, b, v in groups)
    h = ['<h3 id="early">提前转：22–27 级任何时候（以 25 级为例）</h3>']
    h.append(p('技能和辅助宝石怎么配，和 28 级转完全一样：照“全期技能与辅助”里“盾墙期”和“全程”的卡片，从上往下插。不一样的只有手上的东西。下表只列差别，没列的步骤照上面的九步做。'))
    h.append(table(['', '28 级转（主线）', '25 级提前转'], [
        ('学盾墙的宝石', 'Tor Gul 给的 8 级技能宝石（48 力量）',
         '任意一颗 7 级以上的 {{s:Uncut Skill Gem}}（7 级盾墙要 41 力量）。主线把 Kabala 给的那颗 7 级用在熊吼上了，所以要<b>第二颗</b>：'
         '7 级未切割技能宝石从区域等级 23 的图开始掉，8 级从 27 开始（数据：掉落等级），{{z:The Titan Grotto}}（区域 27）和 {{z:Deshar}}（区域 28）都会掉。'
         '一颗都没掉，就只能等 26 级 Tor Gul 那颗 8 级。'),
        ('盾', '{{s:Rampart Tower Shield}}（%d 级，%d 力量，白板 %d 护甲）' % (ram[2], ram[3], ram[4]),
         '{{s:Effigial Tower Shield}}（%d 级，%d 力量，白板 %d 护甲）。商店、赌、掉落里挑护甲最高的一面，做法一样：开孔塞 {{s:Iron Rune}}、打满品质。'
         '护甲 150 左右就能转，200 以上更舒服；28 级再换 Rampart。' % (eff[2], eff[3], eff[4])),
        ('力量', str(P.attrs_at(P.REFUND_LV)[0]), '按本文的加点：%s。7 级盾墙和这面盾都够；26 级把盾墙升到 8 级要 48，也够。' % strs),
        ('天赋', '洗 %s，和 28 级那一点一起点出 %s' % (''.join('[[%d|s]]' % i for i in P.REFUND), ''.join('[[%d|s]]' % i for i in fill)),
         '一样只洗 %s 这 %d 点。[[%d|s]] 在 %d 级就点好了，提前转不用为它做任何事。洗出来的点<b>接着加点顺序往后点</b>：25 级转就是 %s（原本 26 级的点），'
         '之后每升一级照顺序往后点，等于整条顺序提前了 %d 点。别的等级转也是同一条规则。' % (
             ''.join('[[%d|s]]' % i for i in P.REFUND), nref, P.HB, P.level_of(P.HB), ''.join('[[%d|s]]' % i for i in nxt), nref)),
        ('辅助宝石', '28 级时还要切 4 颗 1 级、1 颗 2 级', '一样的顺序，少几颗就按优先级：盾墙的辅助 → {{s:Raging Cry}} → {{s:Urgent Totems I}} → {{s:Mark of Siphoning}} → {{s:Mark for Death}} → {{s:Tireless}}。'
         '所以打算提前转的话，从 14 级起新拿到的辅助宝石更要留着别切。'),
        ('精魂宝石、三孔、棱镜', '一样', '一样：{{s:Herald of Ash}} 用挖石场那颗精魂宝石；骨坑的三孔和手里的棱镜都给盾墙。'),
        ('震碎时的单段伤害', '约 %d–%d（8 级宝石、280 护甲、20 品质）' % (round(a8), round(b8)),
         '约 %d–%d（7 级宝石、150 护甲、0 品质）。大约是 28 级转的一半，属正常；盾越好差得越少。' % (round(a7), round(b7))),
        ('转完之后', '打尾王', '26 级：Tor Gul 的 8 级宝石给盾墙升级。28 级：换 {{s:Rampart Tower Shield}}。'),
    ], 'wide es'))
    h.append(ul([
        '<b>值不值得</b>：大K 的看法是提前转换不来通关速度（见“为什么 28 级才转”）。适合提前转的情况：已经捡到或赌到一面护甲不错的塔盾，或者冰刺的手法实在打不顺。',
        '<b>挑时机</b>：大K 说 {{b:Zalmarath, the Colossus}}（24 级前后）火抗高还带重甲，对盾墙不友好（只来自视频）。25 级转正好在它之后。',
        '<b>右手武器</b>：16 级商店的 {{s:Winged Spear}}（25 敏捷）现在就能用。',
        '<b>没学熊吼就想转</b>：只有一颗 7 级宝石时，先学盾墙。碎墙先靠 {{s:Infernal Cry}}、{{s:Pounce}} 和 {{s:Shockwave Totem}}，下一颗 7 级以上的宝石再学熊吼。',
    ]))
    return ''.join(h)
