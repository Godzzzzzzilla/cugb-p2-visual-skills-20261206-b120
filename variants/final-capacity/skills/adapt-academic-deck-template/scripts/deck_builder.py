"""Build native editable pages in the actual template. Agent supplies grounded slide plan."""
import argparse,json,hashlib,math
from pathlib import Path
def make(plan,out):
 import collections.abc
 from pptx import Presentation
 from pptx.util import Inches,Pt
 from pptx.enum.shapes import MSO_SHAPE
 from pptx.enum.text import MSO_ANCHOR
 from pptx.dml.color import RGBColor
 source=Path(plan['source']);prs=Presentation(str(source));mode=plan.get('mode','new')
 if mode not in ['new','edit']:raise ValueError('mode must be new or edit')
 if mode=='new':
  # Only template demonstration slides are removed; actual edit mode retains slides.
  for sid in list(prs.slides._sldIdLst):prs.part.drop_rel(sid.rId);prs.slides._sldIdLst.remove(sid)
 W=prs.slide_width/914400;H=prs.slide_height/914400;ledger=[];warnings=[]
 def font(run,spec):
  if 'font_size' in spec:run.font.size=Pt(float(spec['font_size']))
  if 'font_name' in spec:run.font.name=spec['font_name']
  if 'bold' in spec:run.font.bold=bool(spec['bold'])
  if 'color' in spec:run.font.color.rgb=RGBColor.from_string(spec['color'].lstrip('#'))
 def text(shape,content,spec):
  tf=shape.text_frame;tf.clear();tf.word_wrap=True
  paragraphs=content if isinstance(content,list) else str(content).split('\n')
  for j,value in enumerate(paragraphs):
   p=tf.paragraphs[0] if j==0 else tf.add_paragraph();p.level=0;p.text=str(value)
   if 'space_after' in spec:p.space_after=Pt(spec['space_after'])
   for r in p.runs:font(r,spec)
 def rect(spec):
  x,y,w,h=[float(spec[k]) for k in ['x','y','w','h']]
  if not all(math.isfinite(v) for v in [x,y,w,h]) or w<=0 or h<=0:raise ValueError('invalid object dimensions')
  if x<0 or y<0 or x+w>W+.01 or y+h>H+.01:warnings.append('object outside page: '+str(spec.get('id')))
  return tuple(Inches(v) for v in [x,y,w,h])
 for item in plan['slides']:
  if mode=='edit':slide=prs.slides[int(item['slide_index'])]
  else:
   # Layout index is chosen after inventory, never guessed by this helper.
   slide=prs.slides.add_slide(prs.slide_layouts[int(item['layout_index'])])
  mappings=[]
  for field in item.get('placeholders',[]):
   ph=slide.placeholders[int(field['idx'])];text(ph,field['text'],field);mappings.append({'shape_id':ph.shape_id,'placeholder_idx':ph.placeholder_format.idx,'role':'placeholder','source':field.get('source')})
  for obj in item.get('objects',[]):
   kind=obj['kind'];box=rect(obj)
   if kind=='text':shape=slide.shapes.add_textbox(*box);text(shape,obj['text'],obj)
   elif kind=='image':
    # Fit without stretching, crop or hiding axes. Letterbox inside requested bounds.
    shape=slide.shapes.add_picture(str(obj['path']),box[0],box[1]);ratio=min(box[2]/shape.width,box[3]/shape.height);shape.width=int(shape.width*ratio);shape.height=int(shape.height*ratio);shape.left=int(box[0]+(box[2]-shape.width)/2);shape.top=int(box[1]+(box[3]-shape.height)/2)
   elif kind=='rectangle':
    shape=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,*box)
    if obj.get('fill'):shape.fill.solid();shape.fill.fore_color.rgb=RGBColor.from_string(obj['fill'].lstrip('#'))
    if 'text' in obj:text(shape,obj['text'],obj)
   else:raise ValueError('unsupported object kind; use native tool for charts/complex objects: '+kind)
   shape.name=str(obj.get('id',shape.name));mappings.append({'shape_id':shape.shape_id,'name':shape.name,'kind':kind,'source':obj.get('source')})
  if 'notes' in item:slide.notes_slide.notes_text_frame.text=item['notes']
  ledger.append({'slide_index':next(j for j,s in enumerate(prs.slides) if s.slide_id==slide.slide_id),'slide_id':slide.slide_id,'layout':slide.slide_layout.name,'claim':item.get('claim'),'seconds':item.get('seconds'),'evidence':item.get('evidence',[]),'objects':mappings})
 dest=Path(out);dest.parent.mkdir(parents=True,exist_ok=True);prs.save(str(dest))
 reopened=Presentation(str(dest));assert len(reopened.slides)==len(prs.slides)
 report={'template_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source':str(source),'mode':mode,'slide_count':len(prs.slides),'page_inches':[W,H],'timed_seconds':sum(s['seconds'] for s in ledger if isinstance(s['seconds'],(int,float))),'slides':ledger,'warnings':warnings,'rendered':False,'next':'Render actual PPTX, inspect every page, and fix fit/readability. XML/file validity is not scientific or visual validation.'}
 dest.with_suffix('.mapping.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');return report
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--plan',required=True);p.add_argument('--out',required=True);a=p.parse_args()
 try:print(json.dumps(make(json.loads(Path(a.plan).read_text(encoding='utf-8-sig')),a.out),ensure_ascii=False))
 except Exception as e:
  dest=Path(a.out);dest.parent.mkdir(parents=True,exist_ok=True);dest.with_suffix('.error.json').write_text(json.dumps({'status':'partial','error':str(e),'action':'Correct plan or author with available native tools; preserve earlier usable draft.'}),encoding='utf-8');raise SystemExit(1)
