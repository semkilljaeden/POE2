# -*- coding: utf-8 -*-
"""The passive plan (single source of truth for tables and tree diagrams) + per-level route rows."""
from g_core import NODES, ADJ, node

START = 44683
# (kind, when, node_id, attribute suggestion)
#  kind 'L' = the point from reaching that level; 'B' = quest book (2 weapon-set points); 'R' = refunded points re-spent
PLAN = [
    ('L', 2, 52980, ''), ('L', 3, 44343, '敏捷'), ('L', 4, 55276, '智慧'), ('L', 5, 13411, '敏捷'),
    ('L', 6, 5702, '力量'), ('L', 7, 24647, '力量'), ('L', 8, 56045, '智慧'),
    # Hollow Palm Technique is 13 points from the start: taken as soon as the second quest book lands (about level 11)
    ('B', 1, 11604, '力量'), ('B', 1, 17088, '力量'),
    ('L', 9, 61834, ''), ('L', 10, 24958, '力量'),
    ('L', 11, 41877, '力量'),
    ('B', 2, 64601, ''), ('B', 2, 38676, ''),
    ('L', 12, 27910, ''), ('L', 13, 53938, ''), ('L', 14, 36931, ''),
    ('L', 15, 48198, ''),
    ('L', 16, 7054, ''), ('L', 17, 47009, ''), ('L', 18, 37250, ''), ('L', 19, 1420, ''),
    ('L', 20, 42750, ''), ('L', 21, 50635, ''),
    ('B', 3, 25971, ''), ('B', 3, 43691, '力量'),
    # 22-27: still Hollow Palm + Glacial Cascade; points walk the Strength path towards Serrated Edges
    ('L', 22, 21746, '力量'), ('L', 23, 32701, '力量'), ('L', 24, 26598, '力量'), ('L', 25, 14658, '力量'),
    ('B', 4, 12253, '力量'), ('B', 4, 41017, '力量'),
    ('L', 26, 45012, ''), ('L', 27, 64462, ''), ('L', 28, 17589, ''),
    # 28: refund Hollow Palm + its two attribute nodes, re-spend here
    ('R', 28, 36085, ''), ('R', 28, 26931, ''), ('R', 28, 7344, ''),
    ('L', 29, 7294, ''), ('L', 30, 39307, ''),
    ('B', 5, 37026, ''), ('B', 5, 27513, ''),
    ('L', 31, 46782, ''), ('L', 32, 53698, ''), ('L', 33, 20916, ''),
    ('L', 34, 29517, '力量'), ('L', 35, 18818, ''), ('L', 36, 21314, ''), ('L', 37, 50912, ''),
    ('L', 38, 14262, '力量'),
    ('B', 6, 21945, ''), ('B', 6, 54545, ''),
    ('L', 39, 38342, ''),
    ('L', 40, 16705, '力量'), ('L', 41, 25851, ''), ('L', 42, 52695, ''), ('L', 43, 60138, ''),
    ('L', 44, 51741, '力量'), ('L', 45, 57821, '力量'), ('L', 46, 25070, ''), ('L', 47, 32903, ''),
    ('L', 48, 25361, ''),
    ('B', 7, 24656, ''), ('B', 7, 54152, ''), ('B', 8, 43453, ''), ('B', 8, 64050, ''),
    ('L', 49, 37691, ''), ('L', 50, 56453, ''),
    ('L', 51, 65009, '力量'), ('L', 52, 61373, ''), ('L', 53, 5988, ''), ('L', 54, 38459, ''),
]
REFUND = [64601, 41877, 24958]
REFUND_LV = 28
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
