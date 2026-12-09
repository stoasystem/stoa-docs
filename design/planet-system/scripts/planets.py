"""Flat geometric planets and the desaturated colour tokens. Pure SVG shapes: no gradients, no filters."""
import math

TOKENS = {
    'color': {
        'space': '#0B0E17', 'space-raised': '#10141F', 'panel': '#171C2A', 'panel-raised': '#1F2536',
        'line': 'rgba(255,255,255,0.14)', 'line-strong': 'rgba(255,255,255,0.24)',
        'text': '#EDE9DE', 'text-muted': '#AEB3C4', 'text-dim': '#8A90A6',
        'gold': '#D4B06A', 'gold-deep': '#A8894E', 'gold-soft': '#EADBB4', 'gold-ink': '#1F1808',
        'ask': '#9AA3CF', 'ask-ink': '#0B0E17',
        'star-unlit': 'rgba(255,255,255,0.85)', 'star-line': 'rgba(255,255,255,0.3)', 'star-name': '#D2C6A4',
        'shade': '#0B0E17',
    },
    'planet': {
        'sun': {'base': '#E6B94F', 'light': '#F2D88F', 'dark': '#CF9440', 'band': '#CF9440', 'spot': '#C27B34'},
        'mercury': {'base': '#9A938A', 'light': '#BDB6AC', 'dark': '#6E6860', 'band': '#857E75', 'spot': '#6E6860'},
        'venus': {'base': '#D9C08C', 'light': '#EBDDB8', 'dark': '#B09562', 'band': '#C4A570', 'spot': '#B09562'},
        'earth': {'base': '#4C7DB8', 'light': '#86AEDA', 'dark': '#33568A', 'band': '#6DA878', 'spot': '#4E8A5E'},
        'moon': {'base': '#C9C7C0', 'light': '#E2E0DA', 'dark': '#9B9993', 'band': '#A7A59F', 'spot': '#8B8983'},
        'mars': {'base': '#C0694A', 'light': '#DB9676', 'dark': '#8F4832', 'band': '#A05238', 'spot': '#84422E'},
        'jupiter': {'base': '#CFA077', 'light': '#E6CDAF', 'dark': '#9C6E4A', 'band': '#B88458', 'spot': '#B85C42'},
        'saturn': {'base': '#D6BE8E', 'light': '#EADBB6', 'dark': '#AC9264', 'band': '#C4A97A', 'spot': '#AC9264'},
        'uranus': {'base': '#8FC4C4', 'light': '#BADEDC', 'dark': '#5F9696', 'band': '#7DB4B4', 'spot': '#5F9696'},
        'neptune': {'base': '#4A68A8', 'light': '#7B96CC', 'dark': '#30487C', 'band': '#3C5892', 'spot': '#2A3E6C'},
        'pluto': {'base': '#C4AE98', 'light': '#E6DACA', 'dark': '#8E7662', 'band': '#A88C76', 'spot': '#7A5A4A'},
    },
    'shadow': {'hard': '4px 4px 0 rgba(0,0,0,0.35)', 'hard-sm': '2px 2px 0 rgba(0,0,0,0.35)', 'button': '0 4px 0 #A8894E', 'planet-offset': '4 5', 'planet-shade-opacity': '0.26'},
    'radius': {'chip': '16px', 'button': '14px', 'card': '18px', 'panel': '20px', 'pill': '28px'},
    'stroke': {'constellation-lit': '2', 'constellation-unlit': '1.1', 'orbit': '1'},
    'font': {'serif': "'Noto Serif SC', 'Songti SC', serif", 'sans': "'Nunito', 'PingFang SC', 'Noto Sans SC', system-ui, sans-serif"},
}
C = TOKENS['planet']
ORDER = ['sun', 'mercury', 'venus', 'earth', 'moon', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto']
ZH = dict(zip(ORDER, '太阳 水星 金星 地球 月球 火星 木星 土星 天王星 海王星 冥王星'.split()))

CRES = 'M-40,0 a40,40 0 1,0 80,0 a40,40 0 1,0 -80,0Z M-54,-12 a42,42 0 1,0 84,0 a42,42 0 1,0 -84,0Z'
BANDS = {
    'jupiter': [(-30, -22, 'band'), (-14, -6, 'light'), (-1, 8, 'band'), (14, 20, 'light'), (25, 32, 'band')],
    'saturn': [(-23, -15, 'band'), (-5, 4, 'light'), (12, 20, 'band')],
    'venus': [(-28, -20, 'light'), (-10, -3, 'band'), (5, 15, 'light'), (22, 29, 'band')],
    'uranus': [(-7, 7, 'light')],
    'neptune': [(-22, -15, 'band'), (16, 21, 'light')],
}
TILT = {'sun': 0, 'mercury': -8, 'venus': 24, 'earth': -18, 'moon': 0, 'mars': -10, 'jupiter': -6, 'saturn': -14, 'uranus': -8, 'neptune': -12, 'pluto': 0}
LAND = ['M-30,-18 C-22,-30 -6,-28 -4,-18 C-2,-8 -12,-6 -14,4 C-16,12 -26,10 -30,2 C-34,-6 -36,-12 -30,-18Z',
        'M8,-6 C16,-14 30,-10 32,0 C34,10 26,14 22,22 C18,30 8,28 8,18 C8,10 2,2 8,-6Z',
        'M-14,22 C-8,18 0,22 -2,30 C-4,36 -14,36 -18,30 C-20,26 -18,24 -14,22Z']
CLOUD = [(-22, -3, 22, 5), (6, -25, 20, 5), (-2, 12, 16, 4.5)]
PATCH = ['M-26,-6 C-18,-16 -2,-12 2,-4 C6,4 -6,10 -16,8 C-24,6 -30,2 -26,-6Z', 'M10,10 C18,6 28,10 26,18 C24,26 12,26 8,20 C6,16 6,12 10,10Z']
MARIA = ['M-22,-20 C-12,-30 4,-24 2,-12 C0,-2 -14,0 -22,-6 C-28,-10 -28,-16 -22,-20Z', 'M8,2 C18,-4 28,4 24,14 C20,22 8,20 6,12 C5,8 5,4 8,2Z',
         'M-14,14 C-8,10 -2,14 -4,20 C-6,25 -14,24 -16,19 C-17,16 -16,15 -14,14Z']
HEART = 'M16,24 C2,12 -2,4 4,-2 C9,-7 15,-3 16,2 C17,-3 23,-7 28,-2 C34,4 30,12 16,24Z'
CRATER = {
    'mars': [(-8, 24, 4), (16, -16, 5), (-24, 15, 2.6)],
    'mercury': [(-14, -10, 7), (12, 8, 9), (-6, 20, 5), (18, -18, 4), (-25, 10, 3.5), (4, -26, 3)],
    'moon': [(16, -22, 3.5), (-4, 28, 2.8), (27, -6, 2.2), (-28, 6, 2.4)],
    'pluto': [(-20, -18, 3), (-6, 26, 2.4)],
}
RING = {'saturn': (-14, 0.26, [(60, 'light', 7), (51, 'dark', 2.5)]), 'uranus': (72, 0.2, [(56, 'light', 2.2)])}


def stripe(y0, y1):
    return 'M-44,%s L44,%s L44,%s L-44,%sZ' % (y0, y0, y1, y1)


def star(n, r1, r2, rot=0.0):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = rot + math.pi * i / n
        pts.append('%.1f,%.1f' % (r * math.cos(a), r * math.sin(a)))
    return 'M' + ' L'.join(pts) + 'Z'


def body(kind, uid='p', ang=225, shadow=True, ring=True):
    """Inner SVG of one body. Planet radius 40, centre 0,0; everything fits a -72..72 box. Returns (defs, body)."""
    c = C[kind]
    defs = '<clipPath id="%sc"><circle cx="0" cy="0" r="40"/></clipPath><clipPath id="%sf"><rect x="-80" y="0" width="160" height="40"/></clipPath>' % (uid, uid)
    p = lambda d, fill: '<path d="%s" fill="%s"/>' % (d, fill)
    feat = ''.join(p(stripe(y0, y1), c[k]) for y0, y1, k in BANDS.get(kind, []))
    if kind == 'jupiter':
        feat += '<ellipse cx="12" cy="12" rx="9" ry="5.5" fill="%s"/>' % c['spot']
    if kind == 'earth':
        feat += ''.join(p(d, c['band']) for d in LAND)
        feat += ''.join('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="#F4F2EC"/>' % (x, y, w, h, h / 2.0) for x, y, w, h in CLOUD)
        feat += '<ellipse cx="0" cy="-40" rx="18" ry="6" fill="#F4F2EC"/>'
    if kind == 'mars':
        feat += ''.join(p(d, c['band']) for d in PATCH) + '<ellipse cx="0" cy="-40" rx="14" ry="5" fill="#F1E8E0"/>'
    if kind == 'moon':
        feat += ''.join(p(d, c['band']) for d in MARIA)
    if kind == 'neptune':
        feat += '<ellipse cx="-8" cy="-2" rx="9" ry="5.5" fill="%s"/><rect x="-2" y="6" width="14" height="2.6" rx="1.3" fill="#E8ECF4"/>' % c['spot']
    if kind == 'pluto':
        feat += p(PATCH[0], c['band']) + p(HEART, c['light'])
    if kind == 'sun':
        feat += '<circle cx="0" cy="0" r="26" fill="%s"/>' % c['light']
    feat += ''.join('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c['spot']) for x, y, r in CRATER.get(kind, []))
    out = '<circle cx="4" cy="5" r="40" fill="#000000" opacity="0.35"/>' if shadow and kind != 'sun' else ''
    out += '<circle cx="0" cy="0" r="40" fill="%s"/><g clip-path="url(#%sc)"><g transform="rotate(%d)">%s</g>' % (c['base'], uid, TILT[kind], feat)
    if kind != 'sun':
        out += '<path d="%s" fill="%s" fill-rule="evenodd" opacity="0.26" transform="rotate(%d)"/>' % (CRES, TOKENS['color']['shade'], ang - 225)
    out += '</g>'
    if kind != 'sun':
        out += ''.join('<circle cx="%s" cy="%s" r="1.1" fill="#FFFFFF" opacity="0.5"/>' % q for q in [(-20, -22), (-10, -30), (-26, -8)])
    if kind in RING and ring:
        rot, k, parts = RING[kind]
        r = ''.join('<ellipse cx="0" cy="0" rx="%s" ry="%.1f" fill="none" stroke="%s" stroke-width="%s"/>' % (rx, rx * k, c[col], sw) for rx, col, sw in parts)
        out = '<g transform="rotate(%d)">%s</g>%s<g transform="rotate(%d)"><g clip-path="url(#%sf)">%s</g></g>' % (rot, r, out, rot, uid, r)
    if kind == 'sun':
        out = '<path d="%s" fill="%s"/>' % (star(12, 54, 42), c['dark']) + out
    return defs, out


def svg(kind, size=144, uid='p', extra=''):
    """Standalone SVG document, unified viewBox -72 -72 144 144."""
    defs, b = body(kind, uid)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-72 -72 144 144" width="%s" height="%s" role="img" aria-label="%s"%s><defs>%s</defs>%s</svg>'
            % (size, size, ZH[kind], extra, defs, b))
