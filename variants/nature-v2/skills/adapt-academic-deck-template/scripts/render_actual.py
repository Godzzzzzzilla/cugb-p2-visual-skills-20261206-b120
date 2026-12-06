"""Headless actual-artifact export. Never substitutes a mock-up for a slide render."""
import argparse,json,subprocess,shutil,os
from pathlib import Path
def execute(args,log):
 try:r=subprocess.run(args,capture_output=True,text=True,errors='replace',timeout=120);log.append({'command':args,'code':r.returncode,'output':(r.stdout+r.stderr)[-7000:]});return r.returncode==0
 except Exception as e:log.append({'command':args,'error':str(e)});return False
def render(source,out):
 source=Path(source).resolve();out=Path(out).resolve();out.mkdir(parents=True,exist_ok=True);log=[];pdf=None
 if source.suffix.lower()=='.svg':
  inkscape=shutil.which('inkscape')
  for ext in ['pdf','png']:
   dest=out/(source.stem+'.'+ext)
   if inkscape:execute([inkscape,str(source),'--export-type='+ext,'--export-filename='+str(dest)],log)
   if not dest.exists():
    try:
     import cairosvg
     getattr(cairosvg,'svg2'+ext)(url=str(source),write_to=str(dest),dpi=180);log.append({'backend':'cairosvg','format':ext})
    except Exception as e:log.append({'backend':'cairosvg','error':str(e)})
   if ext=='pdf' and not dest.exists():
    try:
     import fitz
     with fitz.open(str(source)) as doc:dest.write_bytes(doc.convert_to_pdf())
     log.append({'backend':'pymupdf-svg','format':'pdf','caution':'Inspect marker/filter/font fidelity; use another declared renderer if scientific details are lost.'})
    except Exception as e:log.append({'backend':'pymupdf-svg','error':str(e)})
   if ext=='pdf' and dest.exists():pdf=dest
 elif source.suffix.lower()=='.pptx':
  office=shutil.which('soffice') or shutil.which('libreoffice')
  if office:
   profile=(out/'office-profile').as_uri();execute([office,'-env:UserInstallation='+profile,'--headless','--convert-to','pdf','--outdir',str(out),str(source)],log)
   candidate=out/(source.stem+'.pdf');pdf=candidate if candidate.exists() else None
  else:log.append({'missing':'LibreOffice/soffice; try declared platform Office renderer instead'})
 elif source.suffix.lower()=='.pdf':pdf=source
 pages=[]
 if pdf:
  try:
   import fitz
   with fitz.open(pdf) as doc:
    for i,p in enumerate(doc):
     dest=out/(source.stem+'-page-'+str(i+1)+'.png');p.get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False).save(dest);pages.append(str(dest))
  except Exception as e:log.append({'page_render_error':str(e)})
 report={'source':str(source),'pdf':str(pdf) if pdf else None,'actual_page_previews':pages,'log':log,'status':'success' if pdf and pages else 'partial','visual_inspection_done':False,'note':'Open every actual preview to check science, fonts, clipping and readability. Missing rendering is a named limitation, never a fabricated pass.'}
 (out/'render_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');return report
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',required=True);p.add_argument('--out',required=True);a=p.parse_args()
 try:print(json.dumps(render(a.source,a.out),ensure_ascii=False))
 except Exception as e:
  Path(a.out).mkdir(parents=True,exist_ok=True);Path(a.out,'render_report.json').write_text(json.dumps({'status':'partial','error':str(e)}),encoding='utf-8');raise SystemExit(1)
