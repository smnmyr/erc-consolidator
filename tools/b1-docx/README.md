Builds `draft/B1.docx` and `draft/B2.docx` in the ERC 2027 Part B layout (A4,
Times New Roman 11 pt, single spacing, 2 cm side and 1.5 cm top/bottom
margins; header "Mayer | Part Bn | ISLANDS"; Information for Applicants
StG/CoG 2027, v11.0, §2.3). `work/` is a gitignored scratch directory.

    cd tools/b1-docx && npm install docx

## B1

    python3 -I docx2md.py <pi.docx> ../../draft/B1.md work/new.md   # port a PI-edited docx
    python3 renum.py ../../draft/B1.md
    python3 md2blocks.py ../../draft/B1.md work/b1-blocks.json
    node build.js work/b1-blocks.json work/b1-built.docx
    python3 mark.py work/b1-built.docx work/b1-hl.docx --diff <pi.docx>
    python3 markcv.py work/b1-hl.docx ../../draft/B1.docx "Section b: Curriculum Vitae and Track Record"

- Back up the PI's docx before porting it; the port drops HTML comments, so
  re-add the submission TODOs (e.g., the HyperMCP citation in §2.6).
- `renum.py` renumbers citations by first appearance and drops uncited
  entries; new references are cited as `[@key]` with a matching `[@key] ...`
  entry in the reference list.
- `mark.py --diff` highlights in yellow every word that is new relative to the
  PI's last saved docx; yellow still present in the PI's version carries over.
  Never use tracked changes. `markcv.py` highlights the whole CV (rework flag).
- Layout: cover page (title, PI, host, duration, abstract, cross-panel note),
  then Part I, references, and CV, each from a new page.

## B2 (Part II of the Scientific Proposal)

    python3 md2blocks_b2.py ../../draft/B2.md work/b2-blocks.json
    node build_b2.js work/b2-blocks.json work/b2-built.docx
    python3 mark.py work/b2-built.docx ../../draft/B2.docx --diff <previous B2.docx>

Part II (max 7 pages) is followed by the references and the ongoing-grants
annex, each on a new page; neither counts towards the limit. Markdown pipe
tables become Word tables.

## PDF and page count

No LibreOffice; export through Word from WSL (copy the docx to
`/mnt/c/Users/SMayer/AppData/Local/Temp/` first):

    powershell.exe -NoProfile -Command "$w=New-Object -ComObject Word.Application; $d=$w.Documents.Open('C:\...\x.docx',$false,$true); $d.ExportAsFixedFormat('C:\...\x.pdf',17); $d.Close(0); $w.Quit()"

Part I length = full pages before the References page plus the non-empty
lines of the last Part I page minus the header line (`pdftotext -layout`).

## Other tools

- `fig1.py out.svg` draws Figure 1; render the PNG fallback with
  `inkscape out.svg --export-type=png --export-dpi=300`.
- `italicize.py` italicizes key terms at first use per section.
- `dumpc.py x.docx` dumps paragraphs with Word comment anchors.
