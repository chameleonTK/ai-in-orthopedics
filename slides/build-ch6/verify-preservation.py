from pathlib import Path
import json,hashlib
import pymupdf
root=Path(__file__).resolve().parents[2]
old=pymupdf.open(root/'slides/main.pdf');new=pymupdf.open(root/'slides/main-ch6.pdf')
meta={'original_pages':len(old),'new_pages':len(new),'replacement_original':[65,75],'replacement_new':[65,86]}
base=json.loads((root/'slides/build-ch6/current-baseline.json').read_text())
meta['original_artifact_hashes_unchanged']={name:hashlib.sha256((root/name).read_bytes()).hexdigest()==h for name,h in base.items()}
prefix=[];tail=[];links=[];dims=[]
for oi,ni in [(i,i) for i in range(64)]+[(i,i+11) for i in range(75,len(old))]:
    a,b=old[oi],new[ni]
    if a.rect!=b.rect:dims.append([oi+1,ni+1])
    # Only the retained trailing pages' page numeral changes.
    clip=None if oi<64 else pymupdf.Rect(0,0,a.rect.width-18,a.rect.height)
    pa=a.get_pixmap(clip=clip);pb=b.get_pixmap(clip=clip)
    if pa.samples!=pb.samples:(prefix if oi<64 else tail).append([oi+1,ni+1])
    au=sorted(x['uri'] for x in a.get_links() if x.get('uri'))
    bu=sorted(x['uri'] for x in b.get_links() if x.get('uri'))
    if au!=bu:links.append({'old':oi+1,'new':ni+1,'old_links':au,'new_links':bu})
meta['retained_prefix_raster_differences']=prefix
meta['retained_tail_raster_differences_excluding_page_numeral']=tail
meta['retained_page_dimensions_differences']=dims
meta['retained_page_uri_differences']=links
meta['new_slide_uri_counts']={str(i+1):len([x for x in new[i].get_links() if x.get('uri')]) for i in range(64,86)}
meta['passed']=all(meta['original_artifact_hashes_unchanged'].values()) and len(new)==95 and not prefix and not tail and not dims and not links
(root/'slides/build-ch6/preservation-result.json').write_text(json.dumps(meta,indent=2))
print(json.dumps(meta,indent=2))
