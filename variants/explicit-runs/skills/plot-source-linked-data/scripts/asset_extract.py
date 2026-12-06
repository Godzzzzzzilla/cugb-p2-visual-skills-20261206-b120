"""Extract only the paper panels selected by the actual talk/figure plan."""
import argparse,json,hashlib
from pathlib import Path
def extract(plan,out):
 import fitz
 out=Path(out);out.mkdir(parents=True,exist_ok=True);records=[]
 for item in plan:
  source=Path(item['source']);index=int(item['page'])-1
  with fitz.open(source) as doc:
   page=doc[index];rect=fitz.Rect(item['clip']) if item.get('clip') else page.rect
   if not page.rect.contains(rect):raise ValueError('crop rectangle outside source page')
   dpi=int(item.get('dpi',180));pix=page.get_pixmap(clip=rect,matrix=fitz.Matrix(dpi/72,dpi/72),alpha=False)
   name=item['id']+'.png';pix.save(str(out/name));text=page.get_text('text',clip=rect)
   records.append({'id':item['id'],'asset':str(out/name),'source':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'physical_page':index+1,'clip_points':list(rect),'dpi':dpi,'text_in_crop':text,'caption':item.get('caption'),'verified_scientific_context':False})
 (out/'asset_manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8');return records
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--plan',required=True);p.add_argument('--out',required=True);a=p.parse_args()
 try:print(json.dumps(extract(json.loads(Path(a.plan).read_text(encoding='utf-8-sig')),a.out),ensure_ascii=False))
 except Exception as e:
  Path(a.out).mkdir(parents=True,exist_ok=True);Path(a.out,'asset_error.json').write_text(json.dumps({'status':'partial','error':str(e),'action':'Check page/crop and extract the affected asset without discarding valid assets.'}),encoding='utf-8');raise SystemExit(1)
