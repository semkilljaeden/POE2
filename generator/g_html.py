# -*- coding: utf-8 -*-
"""HTML building blocks: callouts, skill-link boxes, bar charts, zone cards."""
from g_core import fmt, esc, chip, nchip, node
import g_zones
import g_plan

ICON = {'tip': '✓', 'warn': '!', 'info': 'i', 'crit': '✕'}
LABEL = {'tip': '技巧', 'warn': '注意', 'info': '说明', 'crit': '易错'}


def callout(kind, body, title=None):
    return ('<div class="co co-%s"><span class="co-i" aria-hidden="true">%s</span><div><b class="co-l">%s</b> %s</div></div>'
            % (kind, ICON[kind], esc(title or LABEL[kind]), fmt(body)))


def ul(items, cls=''):
    return '<ul class="%s">%s</ul>' % (cls, ''.join('<li>%s</li>' % fmt(i) for i in items))


def ol(items, cls=''):
    return '<ol class="%s">%s</ol>' % (cls, ''.join('<li>%s</li>' % fmt(i) for i in items))


def p(text, cls=''):
    return '<p class="%s">%s</p>' % (cls, fmt(text))


def setup(title, rows, note=''):
    """rows: [(skill_en, [support_en...], remark)]"""
    out = ['<div class="setup"><div class="setup-t">%s</div>' % fmt(title)]
    for sk, sups, remark in rows:
        s = ''.join('<span class="lk">+</span>' + chip(x, small=True) for x in sups)
        out.append('<div class="setup-r"><div class="setup-s">%s%s</div>%s</div>' % (
            chip(sk), s, ('<div class="setup-n">%s</div>' % fmt(remark)) if remark else ''))
    if note:
        out.append('<div class="setup-f">%s</div>' % fmt(note))
    out.append('</div>')
    return ''.join(out)


def table(head, rows, cls=''):
    h = ''.join('<th>%s</th>' % fmt(x) for x in head)
    b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % fmt(str(c)) for c in r) for r in rows)
    return '<div class="tw"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, h, b)


def bars(rows, maxv, aria, width=760, label_w=250, legend=None, table_head=None):
    """rows: [(label, sublabel, value, value_text, cls('acc'|'mut'), tip)] -> horizontal bar chart (SVG)."""
    rh, bh, top = 38, 18, 8
    H = top + rh * len(rows) + 6
    x0 = label_w
    pw = width - x0 - 110
    o = ['<svg class="chart" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">' % (
        width, H, esc(aria))]
    for i, (lab, sub, v, vt, cls, tip) in enumerate(rows):
        y = top + i * rh
        w = max(2.0, pw * v / float(maxv))
        r = min(4.0, w / 2)
        cy = y + rh / 2.0
        by = cy - bh / 2.0
        d = 'M%.1f %.1fH%.1fQ%.1f %.1f %.1f %.1fV%.1fQ%.1f %.1f %.1f %.1fH%.1fZ' % (
            x0, by, x0 + w - r, x0 + w, by, x0 + w, by + r, by + bh - r, x0 + w, by + bh, x0 + w - r, by + bh, x0)
        o.append('<g class="brow" data-tip="%s"><rect class="bhit" x="0" y="%.1f" width="%d" height="%d"/>' % (
            esc(tip), y, width, rh))
        o.append('<text class="blab" x="%d" y="%.1f" text-anchor="end">%s</text>' % (x0 - 12, cy - (2 if sub else -4), esc(lab)))
        if sub:
            o.append('<text class="bsub" x="%d" y="%.1f" text-anchor="end">%s</text>' % (x0 - 12, cy + 12, esc(sub)))
        o.append('<path class="bar b-%s" d="%s"/>' % (cls, d))
        o.append('<text class="bval" x="%.1f" y="%.1f">%s</text></g>' % (x0 + w + 8, cy + 4.5, esc(vt)))
    o.append('<line class="bbase" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, top, x0, H - 6))
    o.append('</svg>')
    leg = ''
    if legend:
        leg = '<div class="legend">%s</div>' % ''.join(
            '<span class="lg"><i class="sw b-%s"></i>%s</span>' % (c, esc(t)) for c, t in legend)
    tw = ''
    if table_head:
        tw = '<details class="twin"><summary>看数据表</summary>%s</details>' % table(
            table_head, [(esc(lab + ((' · ' + sub) if sub else '')), esc(vt), esc(tip)) for lab, sub, v, vt, cls, tip in rows])
    return '<div class="fig">%s%s%s</div>' % (leg, ''.join(o), tw)


def figure(inner, caption):
    return '<figure class="figure">%s<figcaption>%s</figcaption></figure>' % (inner, fmt(caption))


def points_html(levels, books=()):
    """Passive points belonging to the given character levels / quest books, as an ordered list of chips."""
    rows = []
    for kind, when, nid, attr in g_plan.PLAN:
        if (kind == 'L' and when in levels) or (kind == 'R' and when in levels) or (kind == 'B' and when in books):
            d = node(nid)
            if kind == 'L':
                tag = '<span class="pt pt-l">%d 级</span>' % when
            elif kind == 'B':
                tag = '<span class="pt pt-b">书 · %s</span>' % esc(g_plan.BOOK_ZH[when])
            else:
                tag = '<span class="pt pt-r">洗点重投</span>'
            a = (' <span class="attr">选%s</span>' % attr) if (attr and d['kind'] == 'attr') else ''
            eff = '' if d['kind'] == 'attr' else ' <span class="eff">%s</span>' % esc(d['zh'])
            rows.append('<li>%s%s%s%s</li>' % (tag, nchip(nid, small=True), a, eff))
    return '<ul class="pts">%s</ul>' % ''.join(rows)


def zcard(zones, lv, ts, goals, pts=None, gems=None, tips=None, boss=None, books=(), src='视频'):
    """One card per map (or tightly linked group of maps)."""
    zt = ' <span class="arrow">→</span> '.join(g_zones.zone(z) for z in zones)
    o = ['<article class="zc-card"><header class="zc-h"><div class="zc-t">%s</div>' % zt,
         '<div class="zc-m"><span class="lvb">角色 %s 级</span><span class="ts">%s %s</span></div></header>' % (
             esc(lv), esc(src), esc(ts)), '<div class="zc-b">']
    o.append('<div class="zc-col"><h5>这张图要做的事</h5>%s' % ul(goals))
    if boss:
        o.append('<h5>Boss</h5>%s' % ul(boss))
    o.append('</div><div class="zc-col">')
    if pts or books:
        o.append('<h5>加点</h5>%s' % points_html(pts or (), books))
    if gems:
        o.append('<h5>技能与宝石</h5>%s' % ul(gems))
    if tips:
        o.append('<h5>技巧</h5>%s' % ul(tips))
    o.append('</div></div></article>')
    return ''.join(o)
