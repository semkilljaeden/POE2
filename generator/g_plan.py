# -*- coding: utf-8 -*-
"""The passive plan (single source of truth for tables and tree diagrams) + per-level route rows."""
from g_core import NODES, ADJ, node

START = 44683
# (kind, when, node_id, attribute suggestion)
#  kind 'L' = the point from reaching that level; 'B' = quest book (2 weapon-set points); 'R' = refunded points re-spent
PLAN = [
    # 2-6: the attack-damage chain beside the Monk start (new in 1.0), ending in Flow Like Water
    ('L', 2, 10364, ''), ('L', 3, 42857, ''), ('L', 4, 7576, ''), ('L', 5, 33866, ''), ('L', 6, 49220, ''),
    # 7-12: attribute nodes to Hollow Palm Technique: the 15th point, level 12
    ('L', 7, 53960, '力量'), ('L', 8, 8975, '智慧'),
    ('B', 1, 61196, '敏捷'), ('B', 1, 56045, '智慧'),
    ('L', 9, 11604, '敏捷'), ('L', 10, 17088, '力量'), ('L', 11, 16387, '力量'),
    ('B', 2, 24958, '力量'), ('B', 2, 41877, '力量'),
    ('L', 12, 64601, ''),
    # 13-20: straight on from the Hollow Palm stub to Honed Blade (the 1.0 stand-in for Serrated Edges)
    ('L', 13, 33463, '力量'), ('L', 14, 49996, '力量'), ('L', 15, 32183, '力量'), ('L', 16, 12253, '力量'),
    ('L', 17, 41017, '力量'), ('L', 18, 45012, ''), ('L', 19, 64462, ''), ('L', 20, 53150, ''),
    # 21-27: attack damage, area, attack speed
    ('L', 21, 38676, ''), ('B', 3, 27910, ''), ('B', 3, 53938, ''), ('L', 22, 36931, ''),
    ('L', 23, 7054, ''), ('L', 24, 47009, ''), ('L', 25, 37250, ''),
    ('B', 4, 1420, ''), ('B', 4, 42750, ''),
    ('L', 26, 50635, ''), ('L', 27, 25971, ''),
    # 28: refund Hollow Palm Technique only; its point and the level point finish Killer Instinct
    ('L', 28, 37691, ''), ('R', 28, 56453, ''),
    ('L', 29, 58182, ''), ('L', 30, 7344, ''),
    ('B', 5, 7294, ''), ('B', 5, 39307, ''),
    ('L', 31, 37026, ''), ('L', 32, 27513, ''),
    ('L', 33, 16705, '力量'), ('L', 34, 25851, ''), ('L', 35, 52695, ''), ('L', 36, 60138, ''),
    ('L', 37, 51741, '力量'), ('L', 38, 57821, '力量'),
    ('B', 6, 25070, ''), ('B', 6, 32903, ''),
    ('L', 39, 25361, ''),
    ('L', 40, 31286, ''), ('L', 41, 1599, ''), ('L', 42, 35173, ''), ('L', 43, 39881, ''),
    ('L', 44, 5163, ''), ('L', 45, 26726, ''), ('L', 46, 48103, ''),
    ('L', 47, 35696, '力量'), ('L', 48, 2408, '力量'),
    ('B', 7, 56761, ''), ('B', 7, 8560, ''), ('B', 8, 31273, ''), ('B', 8, 17372, ''),
    ('L', 49, 24656, ''), ('L', 50, 54152, ''), ('L', 51, 43453, ''), ('L', 52, 64050, ''),
    ('L', 53, 48531, ''), ('L', 54, 13987, ''),
]
REFUND = [64601]
REFUND_LV = 28
HP = 64601          # Hollow Palm Technique
HB = 53150          # Honed Blade
PATH_A = [10364, 55342, 17248, 53960]   # the shortest way to Hollow Palm (13 points) skips the attack-damage chain


def point_no(nid):
    """1-based position of a node in the plan (the 'Nth point')."""
    return [n for _, _, n, _ in PLAN].index(nid) + 1


def level_of(nid):
    k, w, _, _ = [r for r in PLAN if r[2] == nid][0]
    return w if k in ('L', 'R') else BOOKS[w][2]

# book index -> (quest source in poe2brain quest_rewards, zone, level it is typically picked up at)
BOOKS = {
    1: ("The Crowbell", "Hunting Grounds", 8), 2: ("Una's Lute", "Ogham Farmlands", 11),
    3: ("Kabala", "Keth", 21), 4: ("The Final Letter", "Deshar", 25),
    5: ("Mighty Silverfist", "Jungle Ruins", 30), 6: ("Blood Sacrifice", "Aggorat", 38),
    7: ("Blind Beast", "Isle of Kin", 48), 8: ("Hinekora", "Trial of the Ancestors", 48),
}
BOOK_ZH = {1: "鸦铃", 2: "Una 的鲁特琴盒", 3: "凯斯城蛇女", 4: "最后的信", 5: "大力银拳", 6: "献祭之心",
           7: "盲兽", 8: "辛格拉（祖灵试炼）"}


def validate():
    """Every node must touch an already-allocated node when it is taken; refund must not strand anything."""
    alloc = {START}
    problems = []
    for kind, when, nid, _ in PLAN:
        if kind == 'R' and REFUND[0] in alloc:
            for r in REFUND:
                alloc.discard(r)
            # connectivity after refund
            seen = {START}
            stack = [START]
            while stack:
                u = stack.pop()
                for v in ADJ[u]:
                    if v in alloc and v not in seen:
                        seen.add(v); stack.append(v)
            if seen != alloc:
                problems.append('refund strands: %s' % sorted(alloc - seen))
        if nid in alloc:
            problems.append('dup %d' % nid)
        if not (ADJ[nid] & alloc):
            problems.append('not adjacent: %s %s %d %s' % (kind, when, nid, NODES[nid].get('name')))
        alloc.add(nid)
    return problems, alloc


def points_by_level():
    """level -> list of (kind, when, nid, attr) including books attached to their typical level."""
    out = {}
    for row in PLAN:
        kind, when, nid, attr = row
        lv = when if kind in ('L', 'R') else BOOKS[when][2]
        out.setdefault(lv, []).append(row)
    return out


def tag(kind, when):
    if kind == 'L':
        return str(when)
    if kind == 'B':
        return '书'
    return '洗'


def allocated_until(level, include_refunds=True):
    """nodes held when the character has finished everything attached to <= level."""
    alloc = []
    for kind, when, nid, _ in PLAN:
        lv = when if kind in ('L', 'R') else BOOKS[when][2]
        if lv > level:
            continue
        if kind == 'R' and include_refunds:
            for r in REFUND:
                if r in alloc:
                    alloc.remove(r)
        alloc.append(nid)
    return alloc


def attrs_at(level):
    """(str, dex, int) after everything attached to <= level (Monk base 7/11/11)."""
    import re
    tot = {'力量': 7, '敏捷': 11, '智慧': 11}
    key = {'Strength': '力量', 'Dexterity': '敏捷', 'Intelligence': '智慧'}
    A = '(Strength|Dexterity|Intelligence)'
    for nid in allocated_until(level):
        d = node(nid)
        attr = [a for k, w, n, a in PLAN if n == nid][0]
        if d['kind'] == 'attr':
            if attr:
                tot[attr] += 5
            continue
        for s in d['stats']:
            m = re.match('[+]([0-9]+) to ' + A + '$', s)
            if m:
                tot[key[m.group(2)]] += int(m.group(1))
            m = re.match('[+]([0-9]+) to ' + A + ' and ' + A + '$', s)
            if m:
                tot[key[m.group(2)]] += int(m.group(1)); tot[key[m.group(3)]] += int(m.group(1))
            m = re.match('[+]([0-9]+) to all Attributes$', s)
            if m:
                for k in tot:
                    tot[k] += int(m.group(1))
    return tot['力量'], tot['敏捷'], tot['智慧']
