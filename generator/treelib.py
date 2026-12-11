# -*- coding: utf-8 -*-
"""Loads GGG's official passive-tree export (grindinggear/poe2-skilltree-export, tag 1.0.0, data.json)
and normalises it to the shape the rest of the generator expects."""
import json, os, re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = '1.0.0'
TREE = os.environ.get("POE2_TREE_JSON") or os.path.join(REPO, "treedata", "1_0", "data.json")


def clean(s):
    """'[Hit|Hits]' -> 'Hits', '[Strength]' -> 'Strength'."""
    s = re.sub(r'\[([^\]|]*)\|([^\]]*)\]', r'\2', s or '')
    return re.sub(r'\[([^\]]*)\]', r'\1', s).strip()


def load():
    t = json.load(open(TREE, encoding='utf-8'))
    asc = {}
    for c in t['classes']:
        for a in c.get('ascendancies', []):
            asc[a['id']] = a.get('name') or a['id']
    nodes = {}
    for k, n in t['nodes'].items():
        if k == 'root':
            continue
        i = int(k)
        m = dict(n)
        m['stringId'] = n.get('id')
        m['id'] = i
        m['name'] = clean(n.get('name'))
        lines = []
        for s in n.get('stats', []):
            for ln in clean(s).split('\n'):
                ln = ln.strip().lstrip('•').strip()
                if ln:
                    lines.append(ln)
        m['stats'] = lines
        m['isAttribute'] = bool(n.get('isGenericAttribute'))
        if n.get('ascendancyId'):
            m['ascendancyId'] = n['ascendancyId']
            m['ascendancyName'] = asc.get(n['ascendancyId'], n['ascendancyId'])
        if n.get('classStartIndex') is not None:
            m['classesStart'] = n['classStartIndex']
        nodes[i] = m
    adj = {i: set() for i in nodes}
    for i, n in nodes.items():
        for j in list(n.get('out', [])) + list(n.get('in', [])):
            if j == 'root':
                continue
            j = int(j)
            if j in nodes:
                adj[i].add(j); adj[j].add(i)
    t['ascendancyNames'] = asc
    return t, nodes, adj
