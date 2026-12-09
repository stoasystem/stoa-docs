import json, math, os

SKYDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
_j = lambda n: json.load(open(os.path.join(SKYDIR, n)))

ZH = dict(zip(
    'And Ant Aps Aqr Aql Ara Ari Aur Boo Cae Cam Cnc CVn CMa CMi Cap Car Cas Cen Cep Cet Cha Cir Col Com CrA CrB Crv Crt Cru Cyg Del Dor Dra Equ Eri For Gem Gru Her Hor Hya Hyi Ind Lac Leo LMi Lep Lib Lup Lyn Lyr Men Mic Mon Mus Nor Oct Oph Ori Pav Peg Per Phe Pic Psc PsA Pup Pyx Ret Sge Sgr Sco Scl Sct Ser Sex Tau Tel Tri TrA Tuc UMa UMi Vel Vir Vol Vul'.split(),
    '仙女座 唧筒座 天燕座 宝瓶座 天鹰座 天坛座 白羊座 御夫座 牧夫座 雕具座 鹿豹座 巨蟹座 猎犬座 大犬座 小犬座 摩羯座 船底座 仙后座 半人马座 仙王座 鲸鱼座 蝘蜓座 圆规座 天鸽座 后发座 南冕座 北冕座 乌鸦座 巨爵座 南十字座 天鹅座 海豚座 剑鱼座 天龙座 小马座 波江座 天炉座 双子座 天鹤座 武仙座 时钟座 长蛇座 水蛇座 印第安座 蝎虎座 狮子座 小狮座 天兔座 天秤座 豺狼座 天猫座 天琴座 山案座 显微镜座 麒麟座 苍蝇座 矩尺座 南极座 蛇夫座 猎户座 孔雀座 飞马座 英仙座 凤凰座 绘架座 双鱼座 南鱼座 船尾座 罗盘座 网罟座 天箭座 人马座 天蝎座 玉夫座 盾牌座 巨蛇座 六分仪座 金牛座 望远镜座 三角座 南三角座 杜鹃座 大熊座 小熊座 船帆座 室女座 飞鱼座 狐狸座'.split()))
assert len(ZH) == 88

_cons = {f['id']: f for f in _j('constellations.json')['features']}
_lines = {f['id']: f['geometry']['coordinates'] for f in _j('constellations.lines.json')['features']}
_stars = {str(f['id']): (f['geometry']['coordinates'][0], f['geometry']['coordinates'][1], f['properties']['mag']) for f in _j('stars.6.json')['features']}
_names = _j('starnames.json')
LAT = 47.0
DEC_LIMIT = -(90 - LAT)  # -43


def _vec(ra, dec):
    r, d = math.radians(ra), math.radians(dec)
    return (math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d))


def _nearest(ra, dec, pool):
    v = _vec(ra, dec)
    best, bd, near = None, -2, []
    lim = math.cos(math.radians(0.12))
    for hip in pool:
        s = _stars[hip]
        w = _vec(s[0], s[1])
        d = v[0] * w[0] + v[1] * w[1] + v[2] * w[2]
        if d > bd:
            bd, best = d, hip
        if d > lim:
            near.append(hip)
    if near:  # close pairs: the figure is drawn through the brighter one
        best = min(near, key=lambda h: _stars[h][2])
        return best, 0.0
    return best, math.degrees(math.acos(max(-1, min(1, bd))))


_all = list(_stars)
_cache = {}


def con(cid):
    """Real data of one constellation: projected stars, lines, field stars."""
    if cid in _cache:
        return _cache[cid]
    segs_raw = _lines.get(cid, [])
    key = lambda p: (round(p[0], 3), round(p[1], 3))
    verts = {}
    for seg in segs_raw:
        for p in seg:
            verts.setdefault(key(p), p)
    # centre = mean vector of line vertices
    vs = [_vec(*p) for p in verts.values()]
    m = [sum(v[i] for v in vs) / len(vs) for i in range(3)]
    n = math.sqrt(sum(x * x for x in m))
    m = [x / n for x in m]
    ra0 = math.atan2(m[1], m[0]); dec0 = math.asin(m[2])

    def proj(ra, dec):  # stereographic, east to the left as seen in the sky
        r, d = math.radians(ra), math.radians(dec)
        k = 2 / (1 + math.sin(dec0) * math.sin(d) + math.cos(dec0) * math.cos(d) * math.cos(r - ra0))
        x = k * math.cos(d) * math.sin(r - ra0)
        y = k * (math.cos(dec0) * math.sin(d) - math.sin(dec0) * math.cos(d) * math.cos(r - ra0))
        return (-x, -y)

    vid = {}
    for k_, p in verts.items():
        hip, sep = _nearest(p[0], p[1], _all)
        s = _stars[hip] if sep < 0.5 else (p[0], p[1], 5.5)
        vid[k_] = dict(hip=hip if sep < 0.5 else None, mag=s[2], ra=p[0], dec=p[1], xy=proj(p[0], p[1]))
    line_hips = {v['hip'] for v in vid.values() if v['hip']}
    field = []
    for hip, s in _stars.items():
        nm = _names.get(hip)
        if nm and nm.get('c') == cid and hip not in line_hips:
            field.append(dict(hip=hip, mag=s[2], ra=s[0], dec=s[1], xy=proj(s[0], s[1])))
    field.sort(key=lambda s: s['mag'])
    segs = [[vid[key(p)] for p in seg] for seg in segs_raw]
    line = sorted(vid.values(), key=lambda s: s['mag'])
    for s in line + field:
        nm = _names.get(s['hip'] or '', {})
        s['zh'] = nm.get('zh', ''); s['bayer'] = nm.get('bayer', ''); s['name'] = nm.get('name', '')
    decs = [v['dec'] for v in vid.values()]
    vis = 'full' if min(decs) > DEC_LIMIT + 3 else ('part' if max(decs) > DEC_LIMIT + 3 else 'none')
    p = _cons[cid]['properties']
    out = dict(id=cid, zh=ZH[cid], la=p['la'], rank=p['rank'], line=line, field=field, segs=segs, vis=vis, n_line=len(line), n_field=len(field))
    _cache[cid] = out
    return out


def path_order(c):
    """Order line stars as a walk along the figure (DFS from an end star), so the learning route follows the drawn lines."""
    adj = {}
    idx = {id(s): s for s in c['line']}
    for seg in c['segs']:
        for a, b in zip(seg, seg[1:]):
            adj.setdefault(id(a), []).append(b); adj.setdefault(id(b), []).append(a)
    ends = [s for s in c['line'] if len(adj.get(id(s), [])) == 1] or c['line']
    start = min(ends, key=lambda s: (s['xy'][0], s['xy'][1]))
    seen, order = set(), []
    def dfs(s):
        seen.add(id(s)); order.append(s)
        for t in sorted(adj.get(id(s), []), key=lambda t: t['mag']):
            if id(t) not in seen:
                dfs(t)
    dfs(start)
    for s in c['line']:
        if id(s) not in seen:
            dfs(s)
    return order


def fit(c, w, h, pad=24, extra=()):
    """Scale projected coords into a w x h box. Returns function xy -> (px, py)."""
    pts = [s['xy'] for s in c['line']] + [s['xy'] for s in extra]
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    sx = (w - 2 * pad) / max(1e-6, x1 - x0); sy = (h - 2 * pad) / max(1e-6, y1 - y0)
    k = min(sx, sy)
    ox = pad + ((w - 2 * pad) - k * (x1 - x0)) / 2; oy = pad + ((h - 2 * pad) - k * (y1 - y0)) / 2
    return lambda xy: (ox + (xy[0] - x0) * k, oy + (xy[1] - y0) * k)


_FIX = {'搖': '摇', '萁': '箕', '鈎': '钩', '構': '构'}


def zhname(s):
    """Simplified Chinese star name, first alias only."""
    n = (s.get('zh') or '').split(' ')[0]
    return ''.join(_FIX.get(ch, ch) for ch in n)


def assign(c, n):
    """n knowledge points -> stars: walk the figure first, then borrow the brightest field stars. Returns (nodes, unused line stars, borrowed)."""
    order = path_order(c)
    return order[:n], order[n:], c['field'][:max(0, n - len(order))]
