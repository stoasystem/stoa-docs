"""Regenerate every asset in ../ from the star catalogue and the mapping tables.

    python3 scripts/build.py

Standard library only. Writes planets/, constellations/, mapping.json, tokens.json, tokens.css.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sky, mapping, planets

VB_W, VB_H, PAD = 200, 160, 16
SUBJECT_PLANET = {'math': 'saturn', 'english': 'earth', 'physics': 'jupiter', 'german': 'mars'}
SUBJECT_ZH = {'math': '数学', 'english': '英语', 'physics': '物理', 'german': '德语'}


def out(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)


def dump(rel, obj):
    out(rel, json.dumps(obj, ensure_ascii=False, indent=1) + '\n')


def star_rec(s, P):
    x, y = P(s['xy'])
    return {'hip': int(s['hip']) if s['hip'] else None, 'mag': s['mag'], 'zh': sky.zhname(s), 'bayer': s['bayer'], 'name': s['name'],
            'ra': round(s['ra'], 4), 'dec': round(s['dec'], 4), 'x': round(x, 2), 'y': round(y, 2)}


def radius(mag):
    return max(1.2, min(4.6, 1.0 + (5.6 - mag) * 0.68))


def build_planets():
    for kind in planets.ORDER:
        out('planets/%s.svg' % kind, planets.svg(kind) + '\n')


def build_constellations():
    allc = []
    for cid in sky.ZH:
        c = sky.con(cid)
        P = sky.fit(c, VB_W, VB_H, PAD)
        order = sky.path_order(c)
        idx = {id(s): i for i, s in enumerate(order)}
        lines = [[idx[id(s)] for s in seg] for seg in c['segs']]
        allc.append({
            'id': cid, 'la': c['la'], 'zh': c['zh'], 'visibleAt47N': c['vis'], 'lineStarCount': c['n_line'], 'fieldStarCount': c['n_field'],
            'viewBox': [0, 0, VB_W, VB_H],
            'stars': [star_rec(s, P) for s in order],
            'lines': lines,
            'fieldStars': [star_rec(s, P) for s in c['field']],
        })
        segs = ''.join('<polyline class="l" points="%s"/>' % ' '.join('%.1f,%.1f' % P(s['xy']) for s in seg) for seg in c['segs'])
        dots = ''.join('<circle class="s" cx="%.1f" cy="%.1f" r="%.1f"/>' % (P(s['xy']) + (radius(s['mag']),)) for s in order)
        out('constellations/%s.svg' % cid,
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-label="%s"><style>'
            '.l{fill:none;stroke:var(--stoa-star-line-solid,#5F6578);stroke-width:var(--stoa-stroke-constellation-unlit,1.1);stroke-linecap:round;stroke-linejoin:round}'
            '.s{fill:var(--stoa-color-text,#EDE9DE)}</style>%s%s</svg>\n' % (VB_W, VB_H, c['zh'], segs, dots))
    dump('constellations/constellations.json', {
        'note': 'x/y are stereographic projections centred on each constellation, scaled so the line stars fit the viewBox with %d units of padding; east is left, north is up. Field stars may fall outside the viewBox. stars are ordered as a walk along the figure, which is the order knowledge points occupy them. lines hold indices into stars.' % PAD,
        'latitude': sky.LAT, 'visibleRule': 'full: every line star has declination above %d deg; part: some do; none: none do' % (sky.DEC_LIMIT + 3),
        'constellations': allc})


def build_mapping():
    topics = {}
    for r in mapping.rows():
        c = r['con']
        nodes, _, borrowed = sky.assign(c, r['n'])
        topics[r['id']] = {
            'subject': r['subject'], 'cluster': r['cluster'], 'de': r['de'], 'zh': r['zh'], 'knowledgePoints': r['n'],
            'constellation': c['id'], 'constellationZh': c['zh'], 'fit': r['fit'], 'reason': r['why'], 'visibleAt47N': c['vis'],
            'lineStarCount': c['n_line'], 'borrowedCount': r['borrow'],
            'starOrder': [int(s['hip']) if s['hip'] else None for s in nodes],
            'borrowedStars': [{'hip': int(s['hip']), 'mag': s['mag'], 'zh': sky.zhname(s)} for s in borrowed],
        }
    spare = {}
    for body, (zh, status, subj, alt, why, cons) in mapping.SPARE.items():
        spare[body] = {'zh': zh, 'status': status, 'suggestedSubject': subj, 'alternativeSubject': alt or None, 'reason': why,
                       'lineStarTotal': sum(sky.con(c)['n_line'] for c, _, _ in cons),
                       'reserved': [{'constellation': cid, 'constellationZh': sky.con(cid)['zh'], 'fit': ft, 'reason': rs, 'lineStarCount': sky.con(cid)['n_line'],
                                     'fieldStarCount': sky.con(cid)['n_field'], 'visibleAt47N': sky.con(cid)['vis']} for cid, ft, rs in cons]}
    dump('mapping.json', {
        'fitLevels': mapping.FIT, 'visibility': mapping.VIS,
        'subjects': {s: {'zh': SUBJECT_ZH[s], 'planet': p, 'planetZh': planets.ZH[p], 'reason': mapping.PLANET_WHY[s],
                         'knowledgePoints': sum(t['knowledgePoints'] for t in topics.values() if t['subject'] == s)} for s, p in SUBJECT_PLANET.items()},
        'sun': {'role': '总进度'},
        'clusters': [{'subject': s, 'skyRegionZh': cl, 'topics': ids} for s, cl, ids in mapping.CLUSTERS],
        'topics': topics,
        'sparePlanets': spare,
        'freeConstellations': mapping.FREE,
        'facts': mapping.FACT,
    })


def build_tokens():
    t = planets.TOKENS
    dump('tokens.json', t)
    css = [':root {']
    for group, vals in t.items():
        if group == 'planet':
            for body, pal in vals.items():
                css += ['  --stoa-planet-%s-%s: %s;' % (body, k, v) for k, v in pal.items()]
        else:
            css += ['  --stoa-%s-%s: %s;' % (group, k, v) for k, v in vals.items()]
    css += ['  --stoa-star-line-solid: #5F6578;', '}']
    out('tokens.css', '\n'.join(css) + '\n')


if __name__ == '__main__':
    build_planets(); build_constellations(); build_mapping(); build_tokens()
    n = sum(len(fs) for _, _, fs in os.walk(ROOT))
    print('done: %d files under %s' % (n, ROOT))
