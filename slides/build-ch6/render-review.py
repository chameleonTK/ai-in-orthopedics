from pathlib import Path
import pymupdf
from PIL import Image,ImageDraw

root=Path(__file__).resolve().parent
pdf=root.parent/'main-ch6.pdf'
doc=pymupdf.open(pdf)
out=root/'review';out.mkdir(exist_ok=True)
for start in range(64,86,6):
    ims=[]
    for i in range(start,min(start+6,86)):
        pm=doc[i].get_pixmap(matrix=pymupdf.Matrix(1.7,1.7))
        im=Image.frombytes('RGB',(pm.width,pm.height),pm.samples)
        im.save(out/f'page-{i+1:02}.png');ims.append(im)
    w,h=ims[0].size
    sh=Image.new('RGB',(w*2,h*3),'#dddddd')
    for j,im in enumerate(ims):sh.paste(im,((j%2)*w,(j//2)*h))
    sh.save(out/f'sheet-{1+(start-64)//6:02}.png')
print(f'{len(doc)} deck pages; 22 changed pages rendered in {out}')
