# -*- coding: utf-8 -*-
"""Whole-period ("全期") skill and support plan: which supports go into which skill, in socket order, without levels.

One table feeds both the guide section (g_sec4) and the whole-period Build Planner files (ingame/make_build.py).
Three kinds of entries, kept apart on purpose:
  src 'doc'  - the setup of the source guides (大K's documents and video, 阿良's document)
  src 'data' - optional picks the sources do not have, chosen from the game's own data (untested in play)
  recommended(skill) - the game's "recommended supports" of the skill, straight from the poe2brain database
"""
import json
import re
import g_core
from g_core import REG, con, reg
import g_tips
import g_zones as Z

# ------------------------------------------------------------------ recommended supports (database)
_SKIP = set()


def _has_text(en):
    return any(r[0] for r in con.execute("select description from gems where name=?", (en,)))


def recommended(en):
    """Names of the supports the game recommends for a skill (gems.recommended_supports_json), in the game's order."""
    out = []
    for (js,) in con.execute("select recommended_supports_json from gems where name=?", (en,)):
        for gid in json.loads(js or '[]'):
            r = con.execute("select name from gems where id=?", (gid,)).fetchone()
            if not r or r[0] in out:
                continue
            if not _has_text(r[0]):      # entries without a description are not live gems
                _SKIP.add(r[0])
                continue
            out.append(r[0])
    return out


def tier(en):
    return g_tips._db(en)[1]


def colour(en):
    return g_tips._db(en)[0]


# ------------------------------------------------------------------ hover texts for the recommended supports
# My own short Chinese summaries of the descriptions in the database (written for 0.5.5, revised for 1.0.0), same rule as g_tips.DESC.
_FAM = {
    'Aftershock': '辅助你自己使用的猛击（Slam）：有几率追加一次余震（Aftershock）。',
    'Armour Break': '辅助能击中敌人的技能：击中时按造成的物理伤害的一部分击破护甲（Armour Break）。',
    'Astral Projection': '辅助新星（Nova）技能：技能改为在你瞄准的位置发生，而不是在你身边。',
    'Battershout': '辅助战吼：消耗范围内敌人身上已经完全击破的护甲，在它们身上引发物理伤害爆炸；这个战吼自己不能再击破护甲。',
    'Blind': '辅助能击中敌人的技能：击中时致盲（Blind）。',
    'Bounty': '辅助能击中敌人的技能：被它杀死的敌人给更多药剂和护符充能。',
    'Brambleslam': '辅助猛击（Slam）技能：触发荆棘丛（Brambles），留下会伤害并致残（Maim）敌人的荆棘地面。对召唤物和图腾使用的技能无效。',
    'Branching Fissures': '辅助会在地面制造裂隙（Fissure）的技能：从主裂隙分出额外的次级裂隙，次级裂隙的范围和伤害较低。',
    'Brink': '辅助近战攻击：晕眩累积更快，但它自己不能把敌人击晕。',
    'Brutality': '辅助伤害技能：获得额外物理伤害，代价是元素伤害总降 50%（1.0 改的）。',
    'Cannibalism': '辅助常驻增益技能：技能开着时，击杀回复生命。',
    "Cirel's Cultivation": '传承（Lineage）辅助宝石。辅助图腾技能：这种图腾最多只能有一个，但它会按附近友方图腾的数量获得大幅强化。对召唤物使用的技能无效。',
    'Close Combat': '辅助攻击技能：离敌人越近，伤害越高。',
    'Cold Exposure': '辅助能击中敌人的技能：用它冰冻敌人时同时施加曝露（Exposure）。',
    'Cold Mastery': '辅助冰霜技能：技能等级 +1。不能辅助没有等级的技能。',
    'Fire Mastery': '辅助火焰技能：技能等级 +1。不能辅助没有等级的技能。',
    'Physical Mastery': '辅助物理技能：技能等级 +1。不能辅助没有等级的技能。',
    'Combo Finisher': '辅助你自己使用的近战攻击：要先攒够连击（Combo）才能用，但伤害更高。不能辅助本身就用连击的技能。',
    'Compressed Duration': '辅助有持续时间的技能：持续时间变短。',
    'Cool Headed': '辅助常驻增益技能：技能开着时，你身上的点燃持续时间变短。',
    'Cooldown Recovery': '辅助有冷却的技能：冷却恢复更快。不影响召唤物的技能。',
    'Corrupting Cry': '辅助战吼：触发腐化战吼（Corrupted Cry），给范围内的敌人上腐化之血（Corrupted Blood）。',
    'Crater': '辅助会跳到空中的近战技能：落地时制造裂隙（Fissure）。不能辅助图腾技能，对召唤物使用的技能无效。',
    'Crystalline Shards': '辅助会制造冰晶的技能：冰晶的伤害爆炸会穿刺（Impale）敌人。',
    'Deadly Herald': '辅助捷（Herald）技能：它触发的效果伤害更高，代价是占用更多精魂。',
    'Direstrike': '辅助常驻增益技能：技能开着时，你在低血（Low Life）状态下攻击伤害提高。',
    'Echoing Cry': '辅助战吼：战吼回响两次，范围一次比一次大，但效果降低，而且每次使用前要先移动一段距离。',
    'Efficiency': '辅助任意技能：消耗降低。不能辅助占用精魂的技能。',
    'Embitter': '辅助能用击中造成伤害的技能：所有“获得额外伤害”的来源，在这个技能上都改为获得额外冰霜伤害。',
    'Encroaching Ground': '辅助会制造地面效果的技能：地面效果随时间扩大，有上限。',
    'Enduring Impact': '辅助能击中敌人的技能：造成重晕（Heavy Stun）时有几率获得一个耐力球（Endurance Charge）。',
    'Enraged Warcry': '辅助战吼：消耗怒气来跳过冷却。',
    'Eternal Mark': '辅助印记技能：印记第一次被触发时不会被消耗。',
    'Execute': '辅助能击中敌人的技能：对低血（Low Life）敌人造成更多伤害。',
    'Exposing Cry': '辅助战吼：战吼击中敌人时施加曝露（Exposure）。',
    'Fist of War': '辅助你自己使用的猛击（Slam）：每隔几秒获得一次强力的先祖强化（Ancestral Boost）。',
    'Font of Blood': '辅助图腾技能：图腾周围生成血泉，范围内的友方获得生命偷取。',
    'Frozen Spite': '辅助能击中敌人的技能：击杀被冰冻的敌人时产生冰片（Ice Fragments）。不能辅助图腾技能，对召唤物使用的技能无效。',
    'Hardy Totems': '辅助图腾技能：图腾的生命更高。',
    'Harmonic Remnants': '辅助会产生残迹（Remnant）的技能：可以从更远处拾取残迹。',
    'Heavy Swing': '辅助近战攻击：提高物理伤害，代价是攻击速度。',
    'Heft': '辅助伤害技能：提高击中的最大物理伤害。',
    'Herbalism': '辅助常驻增益技能：技能开着时，药剂的生命回复提高。',
    'Hit and Run': '辅助你自己使用、且没有使用条件的攻击技能：要先移动一段距离才能用，但技能速度大幅提高。',
    'Holy Descent': '辅助会跳到空中的技能：落地时留下奉献地面（Consecrated Ground）。',
    'Lifetap': '辅助任意技能：魔力消耗改为消耗生命。不能辅助占用精魂的技能。',
    'Long Fuse': '辅助有引爆时间的技能：引爆时间大幅延长，引爆伤害大幅提高。',
    'Longshot': '辅助攻击技能：离目标越远，伤害越高。',
    'Mark for Death': '辅助印记技能：被标记的敌人受到的破甲量提高（1.0 改的）。',
    'Premeditation': '辅助能强化其他技能的技能（比如战吼）：被它强化的技能伤害更高。',
    'Mark of Siphoning': '辅助印记技能：你用攻击击中被标记的敌人时偷取魔力。',
    'Momentum': '辅助你自己使用的伤害技能：使用技能时移动了足够的距离，伤害就更高。传送不算移动距离。',
    'Opening Move': '辅助能击中敌人的位移（Travel）技能：击中满血敌人时使其目眩（Daze）。',
    'Overabundance': '辅助有数量上限（Limit）的技能：上限提高，代价是持续时间降低。',
    'Overreach': '辅助造成范围伤害的攻击技能：范围大幅提高，但对近处目标的命中变差。',
    'Precision': '辅助常驻增益技能：技能开着时，命中值提高。',
    'Prolonged Duration': '辅助有持续时间的技能：持续时间变长。',
    'Rage': '辅助近战攻击：击中时获得怒气（Rage）。',
    'Rageforged': '辅助你自己使用或触发的伤害技能：消耗怒气（Rage）来造成更多伤害；怒气不够时没有加成。',
    'Rapid Attacks': '辅助攻击技能：攻击速度更快。',
    'Rapid Casting': '辅助法术：施法更快。',
    'Reinforced Totems': '辅助图腾技能：图腾获得额外的元素抗性。',
    'Second Wind': '辅助有冷却的技能：多出额外的使用次数。不能辅助元技能、瞬发技能和被触发的技能，也不影响召唤物的技能。',
    'Short Fuse': '辅助过一段时间后引爆的技能：引爆前的等待时间缩短。',
    'Skittering Stone': '辅助会造出可被震碎的土石物体的技能：在这些物体附近击杀足够多的敌人后，它们会碎裂并放出飞掠石（Skittering Stone）召唤物。',
    'Splinter Totem': '辅助图腾技能：同时只能有一个图腾，但图腾每用一次攻击或法术就分裂出更小的自己，越分越弱。',
    'Steadfast': '辅助你自己使用的引导技能：引导期间晕眩门槛和异常状态门槛更高。',
    'Stoicism': '辅助你自己使用的攻击技能：伤害逐步叠高，有上限；翻滚或使用位移技能会清零。',
    'Stomping Ground': '辅助位移（Travel）技能：使用技能时，你的脚步震裂地面，放出造成伤害的冲击波。',
    'Stun': '辅助能击中敌人的技能：晕眩累积更快。',
    'Thornskin': '辅助常驻增益技能：技能开着时，荆棘（Thorns）伤害提高。',
    'Upheaval': '辅助会在地面制造裂隙（Fissure）的技能：多造几道裂隙，代价是伤害和速度。',
    'Urgent Totems': '辅助图腾技能：放置图腾的速度大幅加快。',
    'Vanguard': '辅助盾牌技能：用它把敌人击晕时获得守护（Guard）。',
    'Verglas': '辅助你自己使用、能击中敌人的技能：你摧毁冰晶时，这个技能获得一部分伤害的额外冰霜伤害。',
    'Vitality': '辅助常驻增益技能：技能开着时获得生命再生。',
}
# tiers whose description in the database differs from tier I
_SPEC = {
    'Armour Break III': _FAM['Armour Break'] + '用它把护甲完全击破时，有几率获得一个耐力球（Endurance Charge）。',
    'Brutality III': '辅助伤害技能：获得额外物理伤害，代价是元素伤害（1.0 改名为 Pure Brutality，去掉了无视物理减伤的几率）。',
    'Fist of War III': '辅助你自己使用的猛击（Slam）：隔较长时间获得一次非常强力的先祖强化（Ancestral Boost）。',
    'Fortress II': '辅助造直线墙的技能：墙改为围成一圈，但击中伤害降低、范围缩小。',
    'Harmonic Remnants II': _FAM['Harmonic Remnants'][:-1] + '，并有几率多产生一个残迹。',
    'Mark of Siphoning II': '辅助印记技能：你用攻击击中被标记的敌人时偷取生命和魔力。',
    'Rapid Attacks III': '辅助攻击技能：攻击速度更快，代价是伤害。',
    'Second Wind III': _FAM['Second Wind'][:_FAM['Second Wind'].index('不能')] + '技能用掉、进入冷却时回复你的生命。' + _FAM['Second Wind'][_FAM['Second Wind'].index('不能'):],
    'Short Fuse II': '辅助过一段时间后引爆的技能：引爆前的等待时间大幅缩短，代价是伤害。',
    'Stun III': '辅助能击中敌人的技能：晕眩累积大幅加快，代价是伤害。',
    'Urgent Totems III': _FAM['Urgent Totems'][:-1] + '；图腾自己的攻击速度和施法速度也提高。1.0 起不再能获得。',
}
_ROMAN = re.compile(r'^(.*?) (I|II|III)$')


def _desc(en):
    if en in _SPEC:
        return _SPEC[en]
    m = _ROMAN.match(en)
    fam, num = (m.group(1), m.group(2)) if m else (en, '')
    text = _FAM[fam]
    return text + ('（%s 级）' % num if num in ('II', 'III') else '')


# ------------------------------------------------------------------ the whole-period table
PHASE_ZH = {'ice': '冰刺期', 'all': '全程', 'wall': '盾墙期'}
PHASE_LONG = {'ice': '冰刺期：转盾墙之前用，转型时下掉', 'all': '全程：两个阶段都用', 'wall': '盾墙期：转盾墙之后用'}


def pk(en, src, note='', plan=True, alt=False):
    """One support pick. plan: also written into the Build Planner file. alt: swapped into the previous socket, takes no socket of its own."""
    return dict(en=en, src=src, note=note, plan=plan, alt=alt)


def S(en, phase, role, picks, learn='', more=''):
    return dict(en=en, phase=phase, role=role, picks=picks, learn=learn, more=more)


SKILLS = [
    # ---- before the switch
    S('Glacial Cascade', 'ice', '主输出', [
        pk('Concentrated Area', 'doc', '范围伤害更高。清怪嫌范围小可以先拔下来。转盾墙时拔下来，留给盾墙打 Boss。'),
        pk('Rage I', 'doc', '全身第二颗红色辅助，要 10 力量。打 Boss 时怒气叠得起来；22 级学了熊吼后由熊吼把怒气拉满，它负责续着。'),
        pk('Elemental Armament II', 'doc', '要第 3 孔，没有 II 用 I。主线唯一的三孔留给盾墙，所以一般不插。它来自 大K 文档里不转盾墙的纯空手配置：集中范围 + 元素武装 II + 冰冷同调（那一套里没有盛怒）。', plan=False),
        pk('Cold Attunement', 'doc', '纯空手配置的第三颗。留着盛怒的话它要第 4 孔。', plan=False),
    ], learn='手里有更高级的未切割技能宝石先升它，主线升到 6 级（敏捷、智慧各 20）。'),
    S('Frozen Locus', 'ice', '清怪主力，也是位移', [
        pk('Elemental Armament II', 'doc', '没有 2 级辅助宝石时先用 I。早期打 Boss 可以临时挪到冰刺上，打完挪回来。'),
        pk('Ice Bite I', 'doc', ''),
    ], learn='主线升到 5 级（敏捷、智慧各 17）。'),
    S('Frost Bomb', 'ice', '上曝露（抗性 −20%），打 Boss 全程续着', [
        pk('Potent Exposure', 'doc', '曝露效果更强，打冰抗高的 Boss 必备。'),
        pk('Magnified Area I', 'data', '资料里第 2 孔空着。想插的话：脉冲的范围更大。', plan=False),
    ], learn='5 级宝石版要 28 智慧，不够就停在 4 级，不影响它上曝露。'),
    S('Herald of Ice', 'ice', '清怪：击碎被冰冻的敌人时冰爆', [
        pk('Magnified Area I', 'doc', '转盾墙时拔下来，先给盾墙；盾墙换上 II 以后归 Herald of Ash。'),
        pk('Elemental Armament I', 'doc', '寒冰轨迹换上 II 以后，把 I 挪到这里。'),
    ], learn='占 30 精魂（第一章打迷雾之王给）'),
    # ---- both phases
    S('Pounce', 'all', '冰刺期赶路；盾墙期是起手技，跳上去自动挂印记', [
        pk('Mark of Siphoning', 'doc', '转盾墙后再插：回蓝。冰刺期这个技能不用配辅助。'),
        pk('Mark for Death', 'doc', '转盾墙后再插：被标记的敌人受到的破甲量提高 30%（1.0 改的）。'),
    ], learn='要变狼，靠武器组 II 的魔符。'),
    S('Infernal Cry', 'all', '冰刺期打 Boss 多一段爆发；盾墙期是第二个碎墙战吼', [
        pk('Cooldown Recovery I', 'data', '资料里这个技能没配辅助。辅助宝石有多的再插：冷却更快，墙碎得更勤。', plan=False),
        pk('Second Wind I', 'data', '同上：多出额外的使用次数。', plan=False),
    ], learn='不用追等级。学了 Fortifying Cry（9 级技能宝石）以后由它顶替。'),
    S('Ferocious Roar', 'all', '冰刺期一吼把怒气拉满；盾墙期是主力碎墙手段', [
        pk('Raging Cry', 'doc', '第一颗就切它。'),
        pk('Tireless', 'doc', ''),
        pk('Cooldown Recovery I', 'doc', '要第 3 孔。主线在第三章给熊吼开三孔。'),
    ], more='0.5.5 时第 4 孔可以放 {{s:Enraged Warcry I}}。1.0 把 {{s:Raging Cry}} 并进了 Enraged Warcry 系列，同系列的两颗不能插在同一个技能上，所以这里不再列它。',
        learn='要变熊，同样靠武器组 II 的魔符。技能宝石升级的优先级仅次于盾墙；升 8 级要 28 智慧，不够就不升，它的作用不靠等级。'),
    # ---- after the switch
    S('Shield Wall', 'wall', '主输出', [
        pk('Magnified Area II', 'doc', '清怪用。只要 2 级辅助宝石；手里没有就先用 I（转型时从 Herald of Ice 上拔下来的那颗）。'),
        pk('Concentrated Area', 'doc', '打 Boss 时把增幅光环换成它，打完换回去。', alt=True),
        pk('Fire Attunement', 'doc', ''),
        pk('Rapid Attacks II', 'doc', '要第 3 孔（主线的第一个三孔就给盾墙）。没有 2 级辅助宝石时先用 I。1.0 起是攻击速度 +20%（之前 +25%）。'),
        pk('Close Combat I', 'doc', '要第 4 孔。文档的配置到这里为止。'),
    ], learn='必须装备盾牌。未切割技能宝石每高一级就给它升一级，所有棱镜也给它。',
        more='第 5 孔资料没有写。游戏内推荐里还能选的见下面一行：{{s:Close Combat II}} 可以顶替 I；{{s:Rage II}}、{{s:Heft}} 能不能被墙的爆炸触发，要进游戏确认。'
             '{{s:Brutality I}} 这一系列 1.0 改成了“获得额外物理伤害，元素伤害总降 50%”，和 {{s:Fire Attunement}}（获得额外火焰伤害）方向相反，两者只能选一边。'
             '{{s:Fortress I}} 把墙变成一圈但伤害更低，大K 在视频里切错过，别用。'
             '<b>升华后</b>盾墙放进 {{s:Hollow Form}}，辅助改插 Hollow Form 的格子，顺序照这里；两种放法见“28 级转型与技能搭配”。'),
    S('Shockwave Totem', 'wall', '自动碎墙：图腾砸地是猛击，替你把墙震碎', [
        pk('Urgent Totems I', 'doc', '图腾放得更快。'),
        pk('Prolonged Duration I', 'data', '资料里第 2 孔空着。想插的话：一根图腾站得更久，少补几次。', plan=False),
    ], learn='伤害很低，不用追等级，也不用配伤害辅助。冰刺期没有墙可碎，转型时再学。'),
    S('Herald of Ash', 'wall', '清怪补伤害；转型时顶替 Herald of Ice', [
        pk('Magnified Area I', 'doc', '盾墙换上 II 以后，把 I 挪到这里。'),
        pk('Cannibalism I', 'data', '资料里第 2 孔空着。想插的话：击杀回复生命。', plan=False),
    ], learn='占 30 精魂。主线用莫顿挖石场赛季奖励的那颗精魂宝石'),
    S('Fortifying Cry', 'wall', '第三个战吼：给守护，并顶替 Infernal Cry 的位置', [
        pk('Raging Cry', 'doc', '只有一颗就从熊吼上拔过来；有两颗就两个战吼都带。'),
        pk('Brutality II', 'doc', '1.0 改为：获得 30% 伤害的额外物理伤害，元素伤害总降 50%。'),
    ], more='文档原来在第 3 孔配 {{s:Enraged Warcry I}}（消耗怒气跳过战吼冷却）。1.0 把 {{s:Raging Cry}} 并进了 Enraged Warcry 系列，同系列的两颗不能插在同一个技能上：'
            '想要“跳过冷却”就把 Raging Cry 换成它，两颗不能同时带。',
        learn='9 级技能宝石和盾墙升 9 级抢同一颗：先给盾墙，第二颗再学它。'),
    S('Shield Charge', 'wall', '可选：位移兼碎墙', [
        pk('Vanguard I', 'data', '资料里没配辅助，不插也行。游戏内推荐里的这颗：用它把敌人击晕时获得守护。', plan=False),
    ], learn='有多余的技能宝石再学。右手是锤的话可以改学 Leap Slam。'),
    S('Scavenged Plating', 'wall', '可选：完全击破敌人护甲时给自己叠护甲', [
        pk('Prolonged Duration I', 'data', '资料里没配辅助。想插的话：持续时间更长。', plan=False),
    ], learn='要第二个 +30 精魂（第三章 Ignagduk）和一颗未切割精魂宝石。'),
]
BY_NAME = {s['en']: s for s in SKILLS}

# ------------------------------------------------------------------ registration (names, hover texts)
REC = {s['en']: recommended(s['en']) for s in SKILLS}
_new = []
for _s in SKILLS:
    for _n in [p['en'] for p in _s['picks']] + REC[_s['en']]:
        if _n not in REG:
            reg(_n, 'support')
            _new.append(_n)
for _n in ("Greater Jeweller's Orb", "Perfect Jeweller's Orb"):
    if _n not in REG:
        reg(_n, 'cur')
for _n in _new:
    if _n not in g_tips.DESC:
        g_tips.DESC[_n] = _desc(_n)


def skill_tier(en):
    """Lowest uncut gem level that can make the skill (database)."""
    return next((r[0] for r in con.execute(
        "select support_tier from gems where name=? and gem_kind in ('active','spirit','meta') and support_tier is not null", (en,))), None)


def skill_attrs(en):
    for (js,) in con.execute("select tags_json from gems where name=? and tags_json != '[]'", (en,)):
        tags = json.loads(js)
        return [z for k, z in g_tips.ATTR if k in tags]
    return []


def learn_line(en):
    """'最低 7 级技能宝石（角色 22 级）· 7 级时要 41 力量' from the database tier and the game's requirement formula."""
    t = skill_tier(en)
    kind = REG[en]['kind']
    word = '未切割精魂宝石' if kind == 'spirit' else '未切割技能宝石'
    if not t:
        return ''
    lv = Z.GEM_REQ_LEVEL[t]
    out = '最低 %d 级%s' % (t, word) + ('（角色 %d 级）' % lv if lv > 1 else '')
    attrs = skill_attrs(en)
    if kind != 'spirit' and attrs and t >= 3:
        req = Z.attr_req(t, 100 if len(attrs) == 1 else 50)
        if req:
            out += ('，%d 级时%s各要 %d' % (t, '、'.join(attrs), req)) if len(attrs) > 1 else ('，%d 级时要 %d %s' % (t, req, attrs[0]))
    return out


def validate():
    errs = []
    for s in SKILLS:
        slots = [p for p in s['picks'] if not p['alt']]
        if len(slots) > 5:
            errs.append('%s: more than 5 sockets' % s['en'])
        if len([p for p in s['picks'] if p['plan']]) > 5:
            errs.append('%s: more than 5 supports for the planner file' % s['en'])
        names = [p['en'] for p in s['picks']]
        if len(set(names)) != len(names):
            errs.append('%s: a support is listed twice' % s['en'])
        for p in s['picks']:
            if REG[p['en']]['kind'] != 'support':
                errs.append('%s: %s is not a support' % (s['en'], p['en']))
            if p['src'] == 'data' and p['plan']:
                errs.append('%s: a data pick must not go into the planner file (%s)' % (s['en'], p['en']))
            if p['src'] == 'data' and p['en'] not in REC[s['en']]:
                errs.append('%s: data pick %s is not among the game\'s recommended supports' % (s['en'], p['en']))
    return errs
