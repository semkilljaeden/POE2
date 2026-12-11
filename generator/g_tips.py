# -*- coding: utf-8 -*-
"""Hover intros for skill / spirit / support gems.

The Chinese text is my own short summary of each gem's description in poe2brain (written for 0.5.5, revised for 1.0.0);
tier, colour and attribute come straight from the same database."""
import json
from g_core import REG, con, esc, _names_html

GEM_KINDS = ('skill', 'spirit', 'support')
LEVEL_OF = {1: 1, 2: 3, 3: 6, 4: 10, 5: 14, 6: 18, 7: 22, 8: 26, 9: 31, 10: 36, 11: 41, 12: 46, 13: 52}
ATTR = [('strength', '力量'), ('dexterity', '敏捷'), ('intelligence', '智慧')]
COLOR = {'r': ('红色', '力量'), 'g': ('绿色', '敏捷'), 'b': ('蓝色', '智慧')}
ASCENDANCY = {'Hollow Focus': 'Hollow Focus Technique', 'Hollow Form': 'Hollow Form Technique',
              'Hollow Resonance': 'Hollow Resonance Technique'}
META = ('Pounce', 'Ferocious Roar', 'Hollow Form')

DESC = {
    # --- active skills
    'Glacial Cascade': '长杖上挑，放出一道冰裂，沿途分段爆发，末端升起一根大冰刺。末端冰刺打中被冰冻的敌人会造成高额伤害，同时消耗掉冰冻；打中冰晶会把冰晶引爆。',
    'Frost Bomb': '放一个脉动的冰霜法球，每次脉动给附近敌人上元素曝露（Exposure）。持续时间结束时引爆，对周围造成冰霜伤害，并留下一个冰霜灌注（Cold Infusion）。',
    'Frozen Locus': '向后跳并用长杖砸地，召出一块冰晶，你和敌人都能打它；冰晶被打碎时产生冰爆。可以在使用其他技能的同时放。',
    'Contagion': '给单个敌人上一个持续混沌伤害的减益。目标带着它死亡时，传染会连同诅咒和其他持续混沌伤害一起扩散到附近敌人，并刷新持续时间。',
    'Essence Drain': '射出一发投射物，给命中的敌人附加强力的持续混沌伤害。',
    'Earthquake': '猛击地面，对范围内造成伤害，并留下一片会减速敌人的锯齿地面（Jagged Ground）；过一段时间锯齿地面喷发，再打一次余震（Aftershock）。不能叠在已有的锯齿地面上，同时存在的数量也有上限。只能用单手锤或双手锤放。',
    'Mobility': '辅助可以边移动边使用的技能：使用它们时走得更快（出手时的移动速度惩罚总降 25%）。',
    'Overabundance I': '辅助有数量上限（Limit）的技能：上限 +1，代价是持续时间总降 50%。',
    'Killing Palm': '冲向敌人打一掌，血量够低的直接终结（Cull）；终结成功后会接着冲向范围内其他可终结的目标。这一击每杀一个敌人给一个暴击球（Power Charge），稀有度越高给得越多。',
    'Shattering Palm': '冲向敌人打一掌并放出一圈寒气，给附近敌人裹上冰片。之后对它们打出足够伤害会把冰片震碎，产生造成攻击伤害的冰爆。',
    'Wave of Frost': '向后空翻，同时向前放出一道冰冻波，把已经快被冻住（Primed for Freeze）的敌人立刻冻结。',
    'Shield Wall': '把盾砸进地面，立起一道土墙。敌人可以攻击墙段；你的猛击（Slam）、战吼（Warcry）和重盾冲锋（Shield Charge）会把所有墙段瞬间震碎。墙段碎裂时爆炸，伤害它前方和周围的敌人。',
    'Infernal Cry': '战吼：附近有敌人时，强化之后的近战攻击。范围内的敌人变得不稳定，死亡时会自燃爆炸。可以消耗一个耐力球（Endurance Charge）跳过冷却。',
    'Fortifying Cry': '战吼：给自己守护（Guard）；之后盾牌攻击造成伤害时触发盾波（Shield Wave）。可以消耗一个耐力球（Endurance Charge）跳过冷却。',
    'Shockwave Totem': '立一根图腾，反复猛击（Slam）周围地面，伤害附近敌人。锯齿地面（Jagged Ground）被这个猛击打到会喷发，伤害站在上面的敌人；图腾自己不会制造锯齿地面。变身状态下也能放。',
    'Shield Charge': '按住朝目标方向冲锋，撞到敌人就停下，对范围内敌人造成伤害，被撞到的敌人受到额外伤害。冲锋期间举着盾，格挡所有可以格挡的攻击。',
    'Leap Slam': '跳起来用锤砸向落点，伤害并击退敌人；落点上的敌人会被推开。',
    'Thunderous Leap': '跳起来把长矛插向目标位置，放出带闪电的冲击波。',
    'Raise Shield': '举盾，格挡所有可以格挡的攻击。敌人贴近时，格挡后立刻松开会打出盾击，伤害并击晕敌人。举盾时格挡下来的攻击不会让你轻晕，但格挡太多伤害会被重晕。',
    'Freezing Mark': '标记一个目标，让它更容易被冰冻。目标被冻住时印记触发并被消耗，你获得一个附加冰霜伤害的增益。',
    'Gathering Storm': '向后空翻并按住，给长杖充闪电；松开后冲向目标位置，伤害沿途敌人。在完美时机松开，会从穿过的敌人身上放出冲击波。',
    'Whirling Assault': '一边前进，一边用连续的回旋打击攻击周围的敌人。',
    'Hollow Focus': '常驻：身边周期性出现虚幻的钟（最多 3 口）。你的击中会立刻打碎钟，产生冲击波伤害附近敌人，并让快被击晕的敌人重晕。打钟必定暴击。',
    'Hollow Form': '按住，在目标位置附近造出你的分身；分身把插在这个技能里的近战攻击放一次就消失。分身不能放引导（国服叫“吟唱”）技能和有使用条件的技能。消耗一个暴击球（Power Charge）可以多造 2 个分身。自身攻击速度是武器的 70%；分身放的技能攻速总降 30%、伤害总降 15%。',
    'Hollow Resonance': '在背上挂一口虚幻的钟。你用其他技能打出暴击时钟会鸣响，伤害附近敌人。',
    'Pounce': '变成狼人跳向目标位置，伤害落点周围的敌人，并对击中的最高稀有度敌人触发掠食者印记（Predator\'s Mark）；如果里面插了印记技能，就改为触发那个印记。',
    'Ferocious Roar': '变成熊咆哮：附近有敌人时立刻获得怒气（Rage），并强化之后的攻击，使其击破护甲。也可以在里面插一个人形态的战吼，改为触发那个战吼，并提高它的伤害和范围。可以消耗一个耐力球（Endurance Charge）跳过冷却。',
    # --- spirit (persistent) skills
    'Herald of Ice': '常驻：用攻击击碎（Shatter）被冰冻的敌人时产生冰爆，对周围敌人造成攻击伤害。捷技能自己的爆炸不算。',
    'Herald of Ash': '常驻：用攻击大幅过量击杀（Overkill）敌人时产生爆炸，按溢出的伤害点燃附近敌人。捷技能自己的爆炸不算。',
    'War Banner': '常驻：攻击敌人积累荣耀（Glory），攒满后可以插下一面战旗，光环让你和附近友军获得攻击伤害、攻击速度和命中。',
    'Wind Dancer': '常驻：周期性叠层，每层提供更多闪避。被敌人击中时消耗全部层数，伤害并击退周围敌人。',
    'Scavenged Plating': '常驻：完全击破敌人护甲时获得层数（普通怪 1 层、魔法 2 层、稀有 5 层、传奇 10 层），每层给你护甲和荆棘伤害，持续一段时间。',
    # --- support gems
    'Elemental Armament I': '辅助攻击技能：造成更多元素伤害。',
    'Elemental Armament II': '辅助攻击技能：造成更多元素伤害（比 I 更高）。',
    'Concentrated Area': '辅助范围技能：范围变小，范围伤害变高。',
    'Magnified Area I': '辅助范围技能：范围变大。',
    'Magnified Area II': '辅助范围技能：范围变大（比 I 更大）。',
    'Rage I': '辅助近战攻击：击中时获得怒气（Rage）。',
    'Ice Bite I': '辅助伤害技能和你自己使用的战吼：用它冰冻敌人后，短时间内你的伤害获得冰霜附加。',
    'Cold Attunement': '辅助伤害技能：获得额外冰霜伤害，但火焰和闪电伤害降低。',
    'Fire Attunement': '辅助伤害技能：获得额外火焰伤害，但冰霜和闪电伤害降低。',
    'Longshot I': '辅助攻击技能：离目标越远，伤害越高。',
    'Cooldown Recovery I': '辅助有冷却的技能：冷却恢复速度提高 30%（1.0 从 25% 上调）。',
    'Ancestral Call I': '辅助你自己使用的打击（Strike）技能：每隔几秒获得一次强力的先祖强化。不能辅助引导技能。',
    'Prolonged Duration II': '辅助有持续时间的技能：持续时间变长。',
    'Rapid Attacks I': '辅助攻击技能：攻击速度更快。',
    'Rapid Attacks II': '辅助攻击技能：攻击速度提高 20%（1.0 从 25% 下调）。',
    'Tireless': '辅助战吼（1.0 起也能辅助其他“强化之后若干次技能”的技能）：被它强化的攻击，有几率不消耗强化次数。',
    'Raging Cry': '辅助战吼：使用时按范围内怪物的强度获得怒气（Rage）。1.0 起和 Enraged Warcry 算同一个系列，两者不能插在同一个技能上。',
    'Urgent Totems I': '辅助图腾技能：放置图腾的速度大幅加快。',
    'Mark of Siphoning': '辅助印记技能：你用攻击击中被标记的敌人时偷取魔力。',
    'Mark for Death': '辅助印记技能：被你标记的敌人受到的破甲量提高 30%（1.0 改的；之前是物理伤害直接击破护甲）。',
    'Brutality II': '辅助伤害技能：获得相当于伤害 30% 的额外物理伤害，元素伤害总降 50%（1.0 改的）。',
    'Enraged Warcry I': '辅助战吼：消耗怒气来跳过冷却。',
    'Close Combat I': '辅助攻击技能：离敌人越近，伤害越高。',
    'Freeze': '辅助能击中敌人的技能：更容易把敌人冰冻。',
    'Fortress I': '辅助造直线墙的技能：墙改为围成一圈，但击中伤害降低。',
    'Potent Exposure': '辅助会施加曝露（Exposure）的技能：曝露效果提高 30%（1.0 从 20% 上调）。',
}


def _db(en):
    rows = con.execute("select gem_kind, color, support_tier, tags_json from gems where name=?", (en,)).fetchall()
    color = next((r[1] for r in rows if r[1]), None)
    tier = next((r[2] for r in rows if r[2]), None)
    tags = []
    for r in rows:
        if r[3] and r[3] != '[]':
            tags = json.loads(r[3])
            break
    return color, tier, tags


def _plain_names(en):
    e = REG[en]
    return e['i'] if e['i'] == e['c'] else '%s／%s' % (e['i'], e['c'])


def meta_line(en):
    e = REG[en]
    color, tier, tags = _db(en)
    parts = []
    if e['kind'] == 'support':
        parts.append('辅助宝石')
        if color in COLOR:
            parts.append('%s（每插一颗，%s需求 +5）' % COLOR[color])
        if tier:
            parts.append('%d 级未切割辅助宝石起' % tier)
        return ' · '.join(parts)
    if en in ASCENDANCY:
        parts.append('武圣升华技能' + ('（元技能，里面再插一个技能）' if en in META else ''))
        parts.append('升华点 %s %s' % (_plain_names(ASCENDANCY[en]), ASCENDANCY[en]))
        return ' · '.join(parts)
    if en == 'Raise Shield':
        return '装备盾牌自带的技能'
    if e['kind'] == 'spirit':
        parts.append('精魂技能（常驻，占用精魂）')
    elif en in META:
        parts.append('元技能（里面还能再插技能）')
    else:
        parts.append('主动技能')
    attrs = ' / '.join(z for k, z in ATTR if k in tags)
    if attrs:
        parts.append(attrs)
    if tier:
        word = '精魂宝石' if e['kind'] == 'spirit' else '技能宝石'
        lv = LEVEL_OF.get(tier)
        parts.append('%d 级%s起' % (tier, word) + ('（角色 %d 级）' % lv if lv else ''))
    return ' · '.join(parts)


def tips():
    out = {}
    missing = []
    for en, e in REG.items():
        if e['kind'] not in GEM_KINDS:
            continue
        if en not in DESC:
            missing.append(en)
            continue
        title = '%s<span class="te">%s</span>' % (_names_html(e['i'], e['c'], 'tz'), esc(en))
        if e.get('nick'):
            title += '<span class="te">俗称“%s”</span>' % esc(e['nick'])
        out[en] = [title, esc(meta_line(en)), esc(DESC[en])]
    assert not missing, 'no hover text for: %s' % missing
    return out


def tips_json():
    return json.dumps(tips(), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
