from pathlib import Path
import re,json
import pymupdf
root=Path(__file__).resolve().parents[1]
source=root/'main-ch6.tex'
s=source.read_text()
old=pymupdf.open(root/'main.pdf')
fragments={}
for number in [28,44,45,46]:
    page=old[number-1]
    dest=pymupdf.open();dest.insert_pdf(old,from_page=number-1,to_page=number-1)
    dest.save(root/f'assets/figures/develop-ch6/baseline-page-{number}.pdf')
    lines=['% Original PDF page retained to preserve the comparison baseline.','\\begin{frame}[plain]','\\begin{tikzpicture}[remember picture,overlay,shift={(current page.south west)},x=1mm,y=1mm]',f'\\node[inner sep=0] at (80,45) {{\\includegraphics[width=\\paperwidth,height=\\paperheight]{{assets/figures/develop-ch6/baseline-page-{number}.pdf}}}};']
    factor=25.4/72
    for link in page.get_links():
        if link.get('uri'):
            r=link['from'];uri=link['uri'].replace('%',r'\%').replace('#',r'\#').replace('&',r'\&')
            lines.append(f'\\node[anchor=north west,inner sep=0] at ({r.x0*factor:.5f},{90-r.y0*factor:.5f}) {{\\href{{{uri}}}{{\\phantom{{\\rule{{{r.width*factor:.5f}mm}}{{{r.height*factor:.5f}mm}}}}}}}};')
    lines+=['\\end{tikzpicture}',f'\\note{{Retained original PDF page {number}. The current original source and PDF differed before Chapter 6; this vector snapshot preserves the comparison baseline, including its source links. Original files remain unchanged.}}','\\end{frame}']
    f=root/f'assets/figures/develop-ch6/retained-page-{number}.tex';f.write_text('\n'.join(lines)+'\n');fragments[number]=f'\\input{{assets/figures/develop-ch6/retained-page-{number}.tex}}'
# Source has one fewer frame before Chapter 6 than original PDF: its45 correspondsoriginal46.
frames=list(re.finditer(r'(?m)^[ \t]*\\begin\{frame\}.*?\\end\{frame\}',s,re.S))
for current,original in [(45,46),(44,44),(28,28)]:
    m=frames[current-1]
    replacement=fragments[original]
    if original==46:replacement=fragments[45]+'\n'+replacement
    s=s[:m.start()]+replacement+s[m.end():]
source.write_text(s)
meta={'reason':'Original PDF and source differ before Chapter 6; preserve literal PDF pages outside requested replacement.','vector_snapshot_pages':[28,44,45,46],'all_source_links_recreated':True,'original_files_modified':False}
(root/'build-ch6/baseline-page-preservation.json').write_text(json.dumps(meta,indent=2))
