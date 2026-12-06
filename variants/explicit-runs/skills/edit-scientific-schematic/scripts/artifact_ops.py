"""Inspect and narrowly patch editable scientific SVG and PPTX sources. stdlib only."""
import argparse,json,hashlib,zipfile,re,copy
from pathlib import Path
import xml.etree.ElementTree as ET
NS={'s':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','svg':'http://www.w3.org/2000/svg','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def digest(b):return hashlib.sha256(b).hexdigest()
def dump(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
def inspect(path):
 p=Path(path);b=p.read_bytes();out={'file':str(p),'sha256':digest(b)}
 if p.suffix.lower()=='.svg':
  root=ET.fromstring(b);out.update(canvas=root.attrib,objects=[{'tag':e.tag.split('}')[-1],'id':e.get('id'),'attrs':dict(e.attrib),'text':''.join(e.itertext()) if e.tag.endswith('text') else None} for e in root.iter() if e.get('id') or e.tag.endswith('text')])
 elif p.suffix.lower()=='.pptx':
  with zipfile.ZipFile(p) as z:
   bad=z.testzip();out['zip_error']=bad;names=z.namelist();out['parts']={n:digest(z.read(n)) for n in names}
   slides=sorted([n for n in names if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)],key=lambda x:int(re.search(r'slide(\d+)',x).group(1)))
   out['slides']=[]
   for name in slides:
    root=ET.fromstring(z.read(name));objects=[]
    for sp in list(root.findall('.//s:sp',NS))+list(root.findall('.//s:pic',NS))+list(root.findall('.//s:graphicFrame',NS)):
     identity=sp.find('.//s:cNvPr',NS);objects.append({'id':identity.get('id') if identity is not None else None,'name':identity.get('name') if identity is not None else None,'text':[e.text for e in sp.findall('.//a:t',NS)],'xfrm':[dict(e.attrib) for e in sp.findall('.//a:xfrm/*',NS)]})
    rel=name.replace('/slides/','/slides/_rels/')+'.rels';out['slides'].append({'part':name,'objects':objects,'relationships':z.read(rel).decode() if rel in names else None})
 else:out['warning']='unsupported format; inspect with native tool'
 return out
def patch_svg(source,patches,out):
 try:
  from lxml import etree as XML
 except ImportError:XML=ET
 raw=Path(source).read_bytes();root=XML.fromstring(raw);index={}
 for e in root.iter():
  if e.get('id'):
   if e.get('id') in index:raise ValueError('duplicate SVG id '+e.get('id'))
   index[e.get('id')]=e
 changes=[]
 for op in patches:
  if op['id'] not in index:raise ValueError('unknown SVG id '+op['id'])
  e=index[op['id']];before=XML.tostring(e,encoding='unicode')
  if 'text' in op:
   if e.tag.split('}')[-1] not in ('text','tspan'):raise ValueError('text patch requires text/tspan id')
   target=e
   if len(e):
    # Common editable SVG labels wrap all text in one styled tspan without an ID.
    # Preserve that span and its style/position; never flatten mixed styled runs.
    if len(e)==1 and str(e[0].tag).split('}')[-1]=='tspan' and not len(e[0]) and not (e.text or '').strip() and not (e[0].tail or '').strip():target=e[0]
    else:raise ValueError('mixed nested runs: edit a specific tspan to preserve scientific text and formatting')
   target.text=str(op['text'])
  if 'tspan_updates' in op:
   # Explicit indexed edits preserve mixed scientific subscripts and superscripts.
   spans=[child for child in e if str(child.tag).split('}')[-1]=='tspan']
   for edit in op['tspan_updates']:
    position=edit['index']
    if not isinstance(position,int) or not 0<=position<len(spans):raise ValueError('tspan index outside actual source label')
    if len(spans[position]):raise ValueError('target a leaf tspan; nested scientific runs need an explicit path')
    if 'expected' in edit and spans[position].text!=edit['expected']:raise ValueError('source scientific run differs from expected')
    spans[position].text=str(edit['text'])
  for key,value in op.get('attributes',{}).items():
   if key=='id':raise ValueError('preserve stable object id')
   e.set(key,str(value))
  changes.append({'id':op['id'],'before':before,'after':XML.tostring(e,encoding='unicode')})
 Path(out).parent.mkdir(parents=True,exist_ok=True);XML.ElementTree(root).write(str(out),encoding='utf-8',xml_declaration=True)
 return {'source_sha256':digest(raw),'changes':changes,'note':'XML serialization may change prefixes; unrelated object attributes and content retained. Render before claiming visual preservation.'}
def patch_pptx(source,patches,out):
 # Run-level text edits preserve entire untouched ZIP entries, relationships and themes.
 with zipfile.ZipFile(source) as z:
  edits={};changes=[]
  for op in patches:
   part=op['part']
   if not re.fullmatch(r'ppt/(slides|notesSlides)/[^/]+\.xml',part):raise ValueError('patch only slide/notes XML')
   root=edits.setdefault(part,ET.fromstring(z.read(part)))
   candidates=[]
   for sp in root.findall('.//s:sp',NS):
    ident=sp.find('.//s:cNvPr',NS)
    if ident is not None and ident.get('id')==str(op['shape_id']):candidates.append(sp)
   if len(candidates)!=1:raise ValueError('shape id ambiguous or missing')
   runs=candidates[0].findall('.//a:t',NS);idx=int(op.get('run',0));e=runs[idx]
   if 'expected' in op and e.text!=op['expected']:raise ValueError('source text changed; refuse unintended edit')
   changes.append({'part':part,'shape_id':op['shape_id'],'run':idx,'before':e.text,'after':str(op['text'])});e.text=str(op['text'])
  Path(out).parent.mkdir(parents=True,exist_ok=True)
  with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as dest:
   for info in z.infolist():dest.writestr(info,ET.tostring(edits[info.filename],encoding='utf-8',xml_declaration=True) if info.filename in edits else z.read(info.filename))
 return {'changes':changes,'untouched_parts_byte_preserved':True,'note':'Run formatting and relationships retained; inspect actual rendered deck after edits.'}
def main():
 p=argparse.ArgumentParser();p.add_argument('command',choices=['inspect','patch-svg','patch-pptx']);p.add_argument('--source',required=True);p.add_argument('--patches');p.add_argument('--out');p.add_argument('--report',required=True);a=p.parse_args()
 try:
  if a.out and Path(a.out).resolve()==Path(a.source).resolve():raise ValueError('preserve original; use a distinct output path')
  if a.command=='inspect':r=inspect(a.source)
  else:
   patches=json.loads(Path(a.patches).read_text(encoding='utf-8-sig'));r=(patch_svg if a.command=='patch-svg' else patch_pptx)(a.source,patches,a.out)
  dump(a.report,r);return 0
 except Exception as e:dump(a.report,{'status':'partial','error':type(e).__name__+': '+str(e),'action':'keep original source and make a scoped repair'});return 1
if __name__=='__main__':raise SystemExit(main())
