"""Minimal stdlib SVG line/bar charts."""
def _scale(v, lo, hi, a, b):
    return a if hi==lo else a + (v-lo)*(b-a)/(hi-lo)

def line_chart(series, width=720, height=320, title="", y_label=""):
    """series: list of (label, [values], color)"""
    ml, mr, mt, mb = 60, 20, 36, 40
    pw, ph = width-ml-mr, height-mt-mb
    allv = [v for _, vals, _ in series for v in vals] or [0]
    lo, hi = min(0, min(allv)), max(allv)
    if hi==lo: hi = lo+1
    n = max(len(vals) for _, vals, _ in series)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="white"/>',
             f'<text x="{width/2}" y="22" text-anchor="middle" font-size="15" font-family="sans-serif">{title}</text>']
    for i in range(5):
        yv = lo + (hi-lo)*i/4; y = _scale(yv, lo, hi, mt+ph, mt)
        parts.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="#ddd"/>')
        parts.append(f'<text x="{ml-6}" y="{y+4:.1f}" text-anchor="end" font-size="11" font-family="sans-serif">{yv:.1f}</text>')
    parts.append(f'<text x="16" y="{mt+ph/2}" font-size="12" font-family="sans-serif" transform="rotate(-90 16 {mt+ph/2})" text-anchor="middle">{y_label}</text>')
    for label, vals, color in series:
        pts = " ".join(f"{_scale(i,0,max(1,n-1),ml,ml+pw):.1f},{_scale(v,lo,hi,mt+ph,mt):.1f}" for i,v in enumerate(vals))
        parts.append(f'<polyline fill="none" stroke="{color}" stroke-width="2" points="{pts}"/>')
    lx = ml
    for label, _, color in series:
        parts.append(f'<rect x="{lx}" y="{height-18}" width="12" height="4" fill="{color}"/>')
        parts.append(f'<text x="{lx+16}" y="{height-14}" font-size="11" font-family="sans-serif">{label}</text>')
        lx += 16 + 9*len(label) + 30
    parts.append("</svg>")
    return "\n".join(parts)

def bar_chart(labels, values, width=720, height=320, title="", y_label="", color="#2e7d32"):
    ml, mr, mt, mb = 60, 20, 36, 50
    pw, ph = width-ml-mr, height-mt-mb
    hi = max(values) if values else 1; hi = hi*1.15 if hi>0 else 1
    bw = pw/max(1,len(values))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="white"/>',
             f'<text x="{width/2}" y="22" text-anchor="middle" font-size="15" font-family="sans-serif">{title}</text>']
    for i in range(5):
        yv = hi*i/4; y = _scale(yv, 0, hi, mt+ph, mt)
        parts.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="#ddd"/>')
        parts.append(f'<text x="{ml-6}" y="{y+4:.1f}" text-anchor="end" font-size="11" font-family="sans-serif">{yv:.1f}</text>')
    parts.append(f'<text x="16" y="{mt+ph/2}" font-size="12" font-family="sans-serif" transform="rotate(-90 16 {mt+ph/2})" text-anchor="middle">{y_label}</text>')
    for i,(lab,v) in enumerate(zip(labels, values)):
        x = ml + i*bw + bw*0.15; y = _scale(v, 0, hi, mt+ph, mt)
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw*0.7:.1f}" height="{mt+ph-y:.1f}" fill="{color}"/>')
        parts.append(f'<text x="{x+bw*0.35:.1f}" y="{y-4:.1f}" text-anchor="middle" font-size="11" font-family="sans-serif">{v:.2f}</text>')
        parts.append(f'<text x="{x+bw*0.35:.1f}" y="{mt+ph+18}" text-anchor="middle" font-size="11" font-family="sans-serif">{lab}</text>')
    parts.append("</svg>")
    return "\n".join(parts)
