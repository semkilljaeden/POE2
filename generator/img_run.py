# -*- coding: utf-8 -*-
"""Turn the picture-edition pages (g_build.py with IMG_DIR set) into PNG files with headless Edge.

usage: img_run.py <pages dir> <output dir> <temp dir> <edge profile dir> <port> [w=1160] [scale=2] [maxh=5600] [only=0,3]

The pages must be served at http://127.0.0.1:<port>/ .  Each page measures itself (#measure=MAXH,HARD -> groups of
blocks that fit in one picture, with their exact heights) and then shows one group per screenshot
(#kids=a-b&i=k&n=N&maxh=MAXH), so no picture cuts through a block and nothing has to be cropped afterwards.
w=1160 is the desktop layout; w=640 switches the pages to their one-column phone layout.
"""
import sys, os, io, re, json, subprocess, struct, shutil

PAGES, OUT, TMP, PROF, PORT = sys.argv[1:6]
OPT = dict(a.split('=', 1) for a in sys.argv[6:])
W, SCALE, MAXH = int(OPT.get('w', 1160)), int(OPT.get('scale', 2)), int(OPT.get('maxh', 5600))
ONLY = set(int(x) for x in OPT['only'].split(',')) if OPT.get('only') else None
HARD = 15800 // SCALE          # tallest picture the browser is asked for, in CSS px
EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"


def edge(args, timeout=240):
    cmd = [EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run', '--user-data-dir=' + PROF] + args
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=timeout)


def png_size(path):
    with open(path, 'rb') as f:
        b = f.read(24)
    assert b[:8] == bytes([137, 80, 78, 71, 13, 10, 26, 10]), 'not a PNG: ' + path
    return struct.unpack('>II', b[16:24])


def slug(title):
    return re.sub(r'[\\/:*?"<>|\s：]+', '', title)


man = json.load(io.open(os.path.join(PAGES, 'manifest.json'), encoding='utf-8'))
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)
for fn in os.listdir(OUT):
    if re.match(r'^[0-9][0-9]_.*[.]png$', fn) and (ONLY is None or int(fn[:2]) in ONLY):
        os.remove(os.path.join(OUT, fn))
problems = []
total = count = 0
for pg in man:
    if ONLY is not None and pg['no'] not in ONLY:
        continue
    url = 'http://127.0.0.1:%s/%s' % (PORT, pg['file'])
    r = edge(['--window-size=%d,1000' % W, '--virtual-time-budget=20000', '--dump-dom', url + '#measure=%d,%d' % (MAXH, HARD)])
    dom = r.stdout.decode('utf-8', 'replace')
    m = re.search(r'data-groups="([^"]*)"', dom)
    bad = re.search(r'data-bad="([0-9]+)/([0-9]+)"', dom)
    over = re.search(r'data-over="([0-9]+)"', dom)
    if not m:
        problems.append('page %d: no measurement' % pg['no'])
        continue
    if not bad or int(bad.group(1)):
        problems.append('page %d: images not loaded: %s' % (pg['no'], bad.group(0) if bad else '?'))
    if not over or int(over.group(1)):
        problems.append('page %d: something is wider than the page: %s' % (pg['no'], over.group(0) if over else '?'))
    groups = []
    for g in m.group(1).split(';'):
        ab, h = g.split(':')
        a, b = ab.split('-')
        groups.append((int(a), int(b), int(h)))
    for k, (a, b, h) in enumerate(groups):
        if h > HARD:
            problems.append('page %d part %d: %d px is taller than the %d px limit' % (pg['no'], k + 1, h, HARD))
        tmp = os.path.join(TMP, 'shot_%d_%02d_%d.png' % (W, pg['no'], k))
        if os.path.exists(tmp):
            os.remove(tmp)
        edge(['--window-size=%d,%d' % (W, h), '--force-device-scale-factor=%d' % SCALE, '--virtual-time-budget=20000',
              '--screenshot=' + tmp, url + '#kids=%d-%d&i=%d&n=%d&maxh=%d' % (a, b, k, len(groups), MAXH)])
        if not os.path.exists(tmp):
            problems.append('page %d part %d: no screenshot' % (pg['no'], k + 1))
            continue
        pw, ph = png_size(tmp)
        if (pw, ph) != (W * SCALE, h * SCALE):
            problems.append('page %d part %d: size %dx%d, expected %dx%d' % (pg['no'], k + 1, pw, ph, W * SCALE, h * SCALE))
        name = '%02d_%s%s.png' % (pg['no'], slug(pg['title']), ('_%d' % (k + 1)) if len(groups) > 1 else '')
        dst = os.path.join(OUT, name)
        shutil.move(tmp, dst)
        size = os.path.getsize(dst)
        total += size
        count += 1
        print('%-40s %5d x %-6d %6.2f MB  units %d-%d' % (name, pw, ph, size / 1048576.0, a, b))
        sys.stdout.flush()
print('%d pictures, %.1f MB, layout width %d px x%d' % (count, total / 1048576.0, W, SCALE))
print('PROBLEMS:', problems if problems else 'none')
