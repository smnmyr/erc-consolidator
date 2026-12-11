"""Port Section a and Part I of a built/edited B1 docx back to the markdown that md2blocks.py reads.
Italic runs become *...*, bold runs **...**; headings map to the b.N markers; the figure and the
reference list / CV come from a reference markdown (same citation numbering as the docx).
Usage: python3 docx2md.py in.docx refs-and-cv-source.md out.md"""
import sys, re, zipfile, html
from xml.etree import ElementTree as ET
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
src, refsrc, out = sys.argv[1:4]
root = ET.fromstring(zipfile.ZipFile(src).read('word/document.xml'))
body = root.find(W + 'body')

def para_md(p):
    segs = []  # (text, italic, bold)
    for r in p.iter(W + 'r'):
        rpr = r.find(W + 'rPr')
        it = rpr is not None and rpr.find(W + 'i') is not None
        bd = rpr is not None and rpr.find(W + 'b') is not None
        txt = ''
        for el in r:
            if el.tag == W + 't': txt += el.text or ''
            elif el.tag == W + 'tab': txt += '\t'
        if not txt: continue
        if segs and segs[-1][1] == it and segs[-1][2] == bd: segs[-1] = (segs[-1][0] + txt, it, bd)
        else: segs.append((txt, it, bd))
    o = ''
    for txt, it, bd in segs:
        # keep leading/trailing spaces outside the markers
        lead = len(txt) - len(txt.lstrip(' ')); trail = len(txt) - len(txt.rstrip(' '))
        core = txt.strip(' ')
        if not core: o += txt; continue
        m = ('***' if it and bd else '**' if bd else '*' if it else '')
        o += ' ' * lead + m + core + m + ' ' * trail
    return o

def style(p):
    ppr = p.find(W + 'pPr')
    if ppr is None: return None, False
    ps = ppr.find(W + 'pStyle'); num = ppr.find(W + 'numPr') is not None
    v = ps.get(W + 'val') if ps is not None else None
    if v: v = {'berschrift1': 'Heading1', 'berschrift2': 'Heading2', 'berschrift3': 'Heading3'}.get(v, v)
    return v, num

md = []
state = None
for p in body.findall(W + 'p'):
    st, num = style(p)
    text = para_md(p).strip()
    has_img = p.find('.//' + W + 'drawing') is not None
    if st == 'Heading2' and text == 'Abstract':
        md += ['## Section a — Abstract and panel note (max 1 page)', '', '### Abstract (target ≤ 2,000 characters)', '']; state = 'a'; continue
    if st == 'Heading2' and text.startswith('Panel and descriptors'):
        md += ['### Cross-panel note: Panel and descriptors', '']; continue
    if st == 'Heading1' and text.startswith('Section a:'):
        md += ['---', '', '## Section b — Extended synopsis (max 5 pages)', '']; state = 'b'; continue
    if st == 'Heading2' and text.startswith('References'):
        break
    if state is None: continue
    if st == 'Heading2':
        m = re.match(r'(\d)\. (.*)', text); md += [f'### b.{m.group(1)} {m.group(2)}', '']; continue
    if has_img:
        md += ['![Figure 1](../draft/figures/fig1-islands.svg)', '']; continue
    if not text: continue
    if num: md += ['- ' + text, '']
    else: md += [text, '']
ref = open(refsrc).read()
i = ref.index('### References (not counted')
open(out, 'w').write('\n'.join(md) + '\n' + ref[i:])
print('paragraphs:', sum(1 for l in md if l.strip()))
