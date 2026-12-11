# -*- coding: utf-8 -*-
"""Passive-tree diagrams drawn from the coordinates in GGG's passive-tree export (see treelib.py)."""
import math
from g_core import TREE, NODES, ADJ, node, esc

START = 44683
GROUPS = TREE['groups']


def _main(i):
    n = NODES[i]
    if n.get('ascendancyName') or n.get('isOnlyImage'):
        return False
    nm = n.get('name') or ''
    if nm.endswith('Mastery') or n.get('isMastery'):
        return False
    if n.get('classesStart') and i != START:
        return False
    return True


def _kind(i):
    n = NODES[i]
    return ('key' if n.get('isKeystone') else 'not' if n.get('isNotable') else 'jewel' if n.get('isJewelSocket')
            else 'attr' if n.get('isAttribute') else 'small')


def _edge_path(a, b, tx, ty, s):
    na, nb = NODES[a], NODES[b]
    x1, y1, x2, y2 = tx(na['x']), ty(na['y']), tx(nb['x']), ty(nb['y'])
    centre = None
    if na.get('group') == nb.get('group') and na.get('orbit') == nb.get('orbit') and na.get('orbit', 0) > 0:
        g = GROUPS.get(str(na['group']))
        if g:
            centre = (g['x'], g['y'])
    else:
        # an explicit arc between nodes of different groups: the export gives the arc's centre
        for p, q in ((na, b), (nb, a)):
            for c in p.get('connections', []) or []:
                if int(c.get('to', -1)) == q and c.get('orbit') and 'orbitX' in c:
                    centre = (c['orbitX'], c['orbitY'])
    if centre:
        r1 = math.hypot(na['x'] - centre[0], na['y'] - centre[1])
        r2 = math.hypot(nb['x'] - centre[0], nb['y'] - centre[1])
        if r1 > 1 and abs(r1 - r2) < 0.05 * r1:
            a1 = math.atan2(na['y'] - centre[1], na['x'] - centre[0])
            a2 = math.atan2(nb['y'] - centre[1], nb['x'] - centre[0])
            d = (a2 - a1) % (2 * math.pi)
            sweep = 1 if d <= math.pi else 0
            return 'M%.1f %.1fA%.1f %.1f 0 0 %d %.1f %.1f' % (x1, y1, r1 * s, r1 * s, sweep, x2, y2)
    return 'M%.1f %.1fL%.1f %.1f' % (x1, y1, x2, y2)


def _shape(kind, x, y, r, cls):
    if kind == 'key':
        rr = r * 1.25
        return '<path class="%s" d="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1fZ"/>' % (
            cls, x, y - rr, x + rr, y, x, y + rr, x - rr, y)
    if kind == 'jewel':
        return '<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3"/>' % (
            cls, x - r, y - r, 2 * r, 2 * r)
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%.1f"/>' % (cls, x, y, r)


def _tw(s, cjk, lat):
    return sum(cjk if ord(ch) > 0x2e80 else lat for ch in s)


def _hit(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def tree_svg(view, old, new, labels=None, refunded=(), optional=(), width=1040, aria=''):
    """view=(x0,y0,x1,y1) in tree units. old=[ids]. new=[(id, tag)]. refunded=[ids].
    labels={id: 'R'|'L'|'T'|'B'|'N'} forces a label side ('N' = no label)."""
    labels = labels or {}
    x0, y0, x1, y1 = view
    s = width / float(x1 - x0)
    H = (y1 - y0) * s
    tx = lambda x: (x - x0) * s
    ty = lambda y: (y - y0) * s
    m = 400
    inview = [i for i in NODES if _main(i) and x0 - m <= NODES[i]['x'] <= x1 + m and y0 - m <= NODES[i]['y'] <= y1 + m]
    inset = set(inview)
    newset = set(i for i, _ in new)
    oldset = (set(old) | {START}) - newset
    refset = set(refunded)
    out = ['<svg class="tree" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">' % (
        width, round(H), esc(aria))]
    ctx, olde, newe, refe = [], [], [], []
    for a in inview:
        for b in ADJ[a]:
            if b <= a or b not in inset:
                continue
            pth = _edge_path(a, b, tx, ty, s)
            ina = a in oldset or a in newset
            inb = b in oldset or b in newset
            if (a in newset and inb) or (b in newset and ina):
                newe.append(pth)
            elif a in oldset and b in oldset:
                olde.append(pth)
            elif (a in refset and (b in refset or inb)) or (b in refset and (a in refset or ina)):
                refe.append(pth)
            else:
                ctx.append(pth)
    out.append('<path class="t-ce" d="%s"/>' % ''.join(ctx))
    if refe:
        out.append('<path class="t-re" d="%s"/>' % ''.join(refe))
    out.append('<path class="t-ole" d="%s"/>' % ''.join(olde))
    out.append('<path class="t-ne" d="%s"/>' % ''.join(newe))
    for i in inview:
        if i in oldset or i in newset or i in refset:
            continue
        k = _kind(i)
        r = {'key': 6.5, 'not': 5, 'jewel': 4.5}.get(k, 2.6)
        out.append(_shape(k, tx(NODES[i]['x']), ty(NODES[i]['y']), r, 't-cn'))

    # ---- highlighted nodes: geometry first, so labels can avoid them
    marks = []  # (id, x, y, r, kind, cls, tag, priority)
    for i in old:
        if i in inset and i not in newset:
            k = _kind(i)
            marks.append((i, tx(NODES[i]['x']), ty(NODES[i]['y']), {'key': 10, 'not': 8, 'jewel': 7}.get(k, 5), k, 't-on', None, 2))
    for i in refunded:
        if i in inset:
            k = _kind(i)
            marks.append((i, tx(NODES[i]['x']), ty(NODES[i]['y']), {'key': 12, 'not': 11}.get(k, 10), k, 't-rn', '洗', 1))
    for i, tag in new:
        if i in inset:
            k = _kind(i)
            marks.append((i, tx(NODES[i]['x']), ty(NODES[i]['y']), {'key': 12.5, 'not': 11.5, 'jewel': 10.5}.get(k, 10), k, 't-nn', tag, 0))
    sx, sy = tx(NODES[START]['x']), ty(NODES[START]['y'])
    start_in = (0 <= sx <= width and 0 <= sy <= H)
    boxes = [(x - r - 2, y - r - 2, x + r + 2, y + r + 2, i) for i, x, y, r, k, c, t, pr in marks]
    if start_in:
        boxes.append((sx - 13, sy - 13, sx + 13, sy + 34, START))
    placed = []
    label_svg = []
    for i, x, y, r, k, cls, tag, pr in sorted(marks, key=lambda q: q[7]):
        if k not in ('not', 'key', 'jewel'):
            continue
        if not (0 <= x <= width and 0 <= y <= H):
            continue
        d = node(i)
        both = d['i'] if d['i'] == d['c'] else d['i'] + '／' + d['c']
        w = max(_tw(both, 12.8, 7.2), _tw(d['en'], 10.5, 5.9)) + 4
        cand = {'R': (x + r + 7, y - 14, x + r + 7 + w, y + 15), 'L': (x - r - 7 - w, y - 14, x - r - 7, y + 15),
                'T': (x - w / 2, y - r - 33, x + w / 2, y - r - 4), 'B': (x - w / 2, y + r + 4, x + w / 2, y + r + 33)}
        forced = labels.get(i)
        if forced == 'N':
            continue
        order = [forced] if forced else ['R', 'L', 'T', 'B']
        choice = None
        for pos in order:
            bx = cand[pos]
            inside = bx[0] >= 3 and bx[2] <= width - 3 and bx[1] >= 3 and bx[3] <= H - 3
            clash = any(_hit(bx, ob) for ob in boxes if ob[4] != i) or any(_hit(bx, pb) for pb in placed)
            if forced or (inside and not clash):
                choice = pos
                break
        if choice is None:
            if pr == 2:
                continue  # an already-allocated node: skip its label rather than clutter
            for pos in ['R', 'L', 'T', 'B']:
                bx = cand[pos]
                if bx[0] >= 3 and bx[2] <= width - 3 and bx[1] >= 3 and bx[3] <= H - 3:
                    choice = pos
                    break
            choice = choice or 'L'
        bx = cand[choice]
        placed.append(bx)
        if d['i'] == d['c']:
            zh = esc(d['i'])
        else:
            zh = '<tspan class="zi">%s</tspan><tspan class="zsep">／</tspan><tspan class="zc">%s</tspan>' % (esc(d['i']), esc(d['c']))
        if choice == 'R':
            ax, ay, anc = bx[0], y - 2, 'start'
        elif choice == 'L':
            ax, ay, anc = bx[2], y - 2, 'end'
        else:
            ax, ay, anc = x, bx[1] + 13, 'middle'
        label_svg.append('<text class="t-lab" x="%.1f" y="%.1f" text-anchor="%s">%s</text>'
                         '<text class="t-len" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (ax, ay, anc, zh, ax, ay + 13, anc, esc(d['en'])))

    if start_in:
        out.append('<circle class="t-start" cx="%.1f" cy="%.1f" r="11"/>' % (sx, sy))
        lx = max(6.0, sx - 14)
        out.append('<text class="t-lab" x="%.1f" y="%.1f" text-anchor="start">起点 Monk</text>' % (lx, sy + 28))
    for i, x, y, r, k, cls, tag, pr in sorted(marks, key=lambda q: -q[7]):
        d = node(i)
        en_stats = ' | '.join(d['stats'])
        pre = ''
        if tag:
            pre = ('第 %s 级 · ' % tag) if str(tag).isdigit() else (str(tag) + ' · ')
        tipt = '%s%s %s：%s' % (pre, d['i'], d['en'], ('%s（%s）' % (d['zh'], en_stats)) if d['zh'] else en_stats)
        out.append('<g data-tip="%s">' % esc(tipt))
        out.append(_shape(k, x, y, r, cls))
        if tag:
            out.append('<text class="%s" x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (
                't-rtag' if cls == 't-rn' else 't-tag', x, y + 3.8, esc(tag)))
        out.append('</g>')
    out.extend(label_svg)
    out.append('</svg>')
    return ''.join(out)
