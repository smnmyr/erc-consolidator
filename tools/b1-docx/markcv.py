"""Highlight an entire section of a built B1.docx in yellow (no tracked changes).

  python3 markcv.py in.docx out.docx "Heading text"

Every run from the paragraph whose text starts with the given heading
to the end of the body is highlighted (same rPr insertion rules as mark.py).
"""
import zipfile, re, sys, html

AFTER_HL = ('<w:u ', '<w:u/', '<w:effect', '<w:bdr', '<w:shd', '<w:fitText', '<w:vertAlign',
            '<w:rtl', '<w:cs', '<w:em', '<w:lang', '<w:eastAsianLayout', '<w:specVanish', '<w:oMath')

def hl_rpr(r):
    if '<w:highlight' in r: return r
    m = re.search(r'<w:rPr>(.*?)</w:rPr>', r, flags=re.S)
    if not m:
        m2 = re.match(r'(<w:r[^>]*>)', r)
        return r[:m2.end()] + '<w:rPr><w:highlight w:val="yellow"/></w:rPr>' + r[m2.end():]
    inner = m.group(1)
    pos = min([inner.find(t) for t in AFTER_HL if t in inner] or [len(inner)])
    inner = inner[:pos] + '<w:highlight w:val="yellow"/>' + inner[pos:]
    return r[:m.start(1)] + inner + r[m.end(1):]

src, dst, heading = sys.argv[1:4]
zin = zipfile.ZipFile(src)
x = zin.read('word/document.xml').decode('utf8')

start = None
for m in re.finditer(r'<w:p(?:>| [^>]*>)(?:(?!</w:p>).)*?</w:p>', x, flags=re.S):
    t = html.unescape(''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', m.group(0), flags=re.S)))
    if t.strip().startswith(heading):
        start = m.start(); break
assert start is not None, 'heading not found: ' + heading

head, tail = x[:start], x[start:]
tail = re.sub(r'<w:r(?:>| [^>]*>)(?:(?!</w:r>).)*?</w:r>',
              lambda m: hl_rpr(m.group(0)) if '<w:t' in m.group(0) else m.group(0), tail, flags=re.S)

with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = (head + tail).encode('utf8') if item.filename == 'word/document.xml' else zin.read(item.filename)
        zout.writestr(item, data)
print('highlighted from:', heading)
