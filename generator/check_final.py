import sys, re, json, io
p = sys.argv[1]
t = io.open(p, encoding='utf-8').read()
print('bytes', len(t.encode('utf-8')))
print('leftover {{ :', t.count('{{'), '| data-g chips:', t.count('data-g="'), '| data-tip:', t.count('data-tip="'))
m = re.search(r'window\.GT=(\{.*?\});</script>', t, re.S)
gt = json.loads(m.group(1).replace('<\/', '</'))
print('GT entries', len(gt))
used = set(re.findall(r'data-g="([^"]+)"', t))
print('chips without tip:', sorted(used - set(gt)), '| tips never used:', sorted(set(gt) - used))
for a in ('id="sw28"', 'id="m-hf"', 'id="m-totem"', 'id="asc"', 'id="s7"', 'id="lv28"'):
    print(a, t.count(a))
for s in ('22 级转盾墙', '22 级开始转', '存疑', '你补充', '按你的打法', '28 级转型实操', 'undefined', 'None</'):
    idx = [mm.start() for mm in re.finditer(re.escape(s), t)]
    ctx = [re.sub(r'<[^>]+>', '', t[max(0, i - 30):i + 40]).replace('\n', ' ') for i in idx[:3]]
    print(repr(s), len(idx), ctx)
