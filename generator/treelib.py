import json, math, os
TREE = os.path.join(os.environ.get("POB2_SRC") or os.path.expanduser("~/.cache/poe2brain/pob2/PathOfBuilding-PoE2/src"), "TreeData/0_5/tree.json")
def load():
    t = json.load(open(TREE, encoding='utf-8'))
    radii = t['constants']['orbitRadii']
    angles = t['constants']['orbitAnglesByOrbit']
    groups = t['groups']
    nodes = {}
    for nid, n in t['nodes'].items():
        g = n.get('group')
        if g is None: continue
        grp = groups[g-1] if g-1 < len(groups) else None
        if not grp: continue
        o = n.get('orbit', 0); oi = n.get('orbitIndex', 0)
        try:
            ang = angles[o][oi]
        except Exception:
            ang = 0
        r = radii[o] if o < len(radii) else 0
        n['x'] = grp['x'] + r*math.sin(ang)
        n['y'] = grp['y'] - r*math.cos(ang)
        n['id'] = int(nid)
        nodes[int(nid)] = n
    # adjacency
    adj = {i:set() for i in nodes}
    for i, n in nodes.items():
        for c in n.get('connections', []):
            j = c['id']
            if j in nodes:
                adj[i].add(j); adj[j].add(i)
    return t, nodes, adj
