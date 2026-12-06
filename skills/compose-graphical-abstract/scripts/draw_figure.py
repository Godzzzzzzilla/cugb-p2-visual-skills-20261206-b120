"""Render an agent-grounded, positioned scientific scene as editable SVG objects."""
import argparse,json,math,hashlib
from pathlib import Path
import xml.etree.ElementTree as E
NS='http://www.w3.org/2000/svg';E.register_namespace('',NS)
def tag(parent,name,attrs=None,text=None):
 e=E.SubElement(parent,'{'+NS+'}'+name,{k:str(v) for k,v in (attrs or {}).items()});e.text=text;return e
def draw(scene,out):
 width=float(scene['width']);height=float(scene['height']);root=E.Element('{'+NS+'}svg',{'viewBox':f'0 0 {width} {height}','width':str(width),'height':str(height)});tag(root,'title',text=scene.get('title',''))
 defs=tag(root,'defs')
 for name,shape in [('arrow','M0,0 L10,5 L0,10 z'),('inhibit','M8,0 L8,10')]:
  marker=tag(defs,'marker',{'id':name,'viewBox':'0 0 10 10','refX':9 if name=='arrow' else 8,'refY':5,'markerWidth':8,'markerHeight':8,'orient':'auto'});tag(marker,'path',{'d':shape,'fill':'#334155' if name=='arrow' else 'none','stroke':'#334155','stroke-width':1.5})
 for region in scene.get('regions',[]):
  g=tag(root,'g',{'id':region['id']});tag(g,'rect',{'x':region['x'],'y':region['y'],'width':region['w'],'height':region['h'],'rx':12,'fill':region.get('fill','#f8fafc'),'stroke':region.get('stroke','#94a3b8')});tag(g,'text',{'x':region['x']+12,'y':region['y']+24,'font-size':16,'font-family':scene.get('font','sans-serif')},region['label'])
 nodes={n['id']:n for n in scene['nodes']};ledger=[]
 if len(nodes)!=len(scene['nodes']):raise ValueError('duplicate node identifiers')
 for edge in scene.get('edges',[]):
  a=nodes[edge['source']];b=nodes[edge['target']];kind=edge.get('kind','association')
  if kind not in ['activate','inhibit','transport','association','bind','order']:raise ValueError('choose explicit supported edge semantics')
  # Model supplies a routed polyline at shape boundaries; no guessed scientific edge.
  pts=edge['points'];attrs={'id':edge['id'],'points':' '.join(str(x)+','+str(y) for x,y in pts),'fill':'none','stroke':edge.get('color','#334155'),'stroke-width':2.2,'data-source':edge['source'],'data-target':edge['target'],'data-kind':kind}
  if kind in ['activate','transport','order']:attrs['data-endpoint-kind']='arrow'
  elif kind=='inhibit':attrs['data-endpoint-kind']='inhibit'
  if edge.get('uncertain'):attrs['stroke-dasharray']='7 4'
  tag(root,'polyline',attrs)
  if edge.get('label'):
   label=edge['label'];tag(root,'text',{'id':edge['id']+'-label','x':label['x'],'y':label['y'],'font-size':14,'font-family':scene.get('font','sans-serif')},label['text'])
  ledger.append({'object_id':edge['id'],'source':edge['source'],'target':edge['target'],'kind':kind,'evidence':edge.get('evidence',[])})
 for n in scene['nodes']:
  g=tag(root,'g',{'id':n['id']});shape=n.get('shape','rect');attrs={'fill':n.get('fill','#e0f2fe'),'stroke':n.get('stroke','#0369a1'),'stroke-width':1.5}
  if shape=='ellipse':attrs.update(cx=n['x']+n['w']/2,cy=n['y']+n['h']/2,rx=n['w']/2,ry=n['h']/2)
  else:attrs.update(x=n['x'],y=n['y'],width=n['w'],height=n['h'],rx=8)
  tag(g,'ellipse' if shape=='ellipse' else 'rect',attrs)
  lines=n['label'].split('\n');size=n.get('font_size',16)
  for i,line in enumerate(lines):tag(g,'text',{'id':n['id']+'-label-'+str(i),'x':n['x']+n['w']/2,'y':n['y']+n['h']/2+(i-(len(lines)-1)/2)*size*1.25+size*.35,'text-anchor':'middle','font-family':scene.get('font','sans-serif'),'font-size':size,'fill':'#0f172a'},line)
  ledger.append({'object_id':n['id'],'label':n['label'],'evidence':n.get('evidence',[])})
 # Explicit native endpoint shapes are drawn last. Some SVG-to-PDF renderers
 # omit SVG markers; node fills must not hide inhibition bars or arrow tips.
 for edge in scene.get('edges',[]):
  kind=edge.get('kind','association')
  if kind not in ['activate','transport','order','inhibit']:continue
  x,y=edge['points'][-1];px,py=edge['points'][-2];dx=x-px;dy=y-py;length=math.hypot(dx,dy)
  if not length:raise ValueError('terminal connector segment has zero length')
  ux,uy=dx/length,dy/length;vx,vy=-uy,ux;color=edge.get('color','#334155')
  if kind=='inhibit':
   cx,cy=x-ux*2,y-uy*2;tag(root,'line',{'id':edge['id']+'-end','x1':cx+vx*8,'y1':cy+vy*8,'x2':cx-vx*8,'y2':cy-vy*8,'stroke':color,'stroke-width':2.8})
  else:
   points=[(x,y),(x-ux*11+vx*4.5,y-uy*11+vy*4.5),(x-ux*11-vx*4.5,y-uy*11-vy*4.5)];tag(root,'polygon',{'id':edge['id']+'-end','points':' '.join(str(a)+','+str(b) for a,b in points),'fill':color})
 for t in scene.get('labels',[]):tag(root,'text',{'id':t['id'],'x':t['x'],'y':t['y'],'font-size':t.get('font_size',14),'font-family':scene.get('font','sans-serif'),'fill':t.get('color','#334155')},t['text'])
 tag(root,'metadata',text=json.dumps({'source_map':ledger},ensure_ascii=False));p=Path(out);p.parent.mkdir(parents=True,exist_ok=True);E.ElementTree(root).write(p,encoding='utf-8',xml_declaration=True)
 p.with_suffix('.sources.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2),encoding='utf-8');return {'svg':str(p),'objects':len(ledger),'rendered':False}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--scene',required=True);p.add_argument('--out',required=True);a=p.parse_args()
 try:print(json.dumps(draw(json.loads(Path(a.scene).read_text(encoding='utf-8-sig')),a.out)))
 except Exception as e:
  target=Path(a.out).with_suffix('.error.json');target.parent.mkdir(parents=True,exist_ok=True);target.write_text(json.dumps({'status':'partial','reason':str(e),'action':'Repair the scene or author the source directly; do not fabricate missing content.'}),encoding='utf-8');raise SystemExit(1)
