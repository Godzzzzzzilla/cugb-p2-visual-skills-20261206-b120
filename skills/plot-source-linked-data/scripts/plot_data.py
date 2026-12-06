"""Simple CSV plotting with exact row mapping; adapt for actual case requirements."""
import argparse,csv,json,math
from pathlib import Path
def plot(source,x,ys,kind,out,xlabel,ylabel,yerrs=None):
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 matplotlib.rcParams.update({'svg.fonttype':'none','pdf.fonttype':42,'font.size':11})
 with open(source,encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 yerrs=yerrs or []
 if yerrs and len(yerrs)!=len(ys):raise ValueError("one error column per series is required")
 errors={y:[] for y in ys};data={y:[] for y in ys};mapping=[];xs=[]
 for i,row in enumerate(rows):
  if any(row.get(k,'').strip()=='' for k in [x]+ys):raise ValueError('Missing value at CSV row '+str(i+2)+'; explicitly decide treatment')
  xv=float(row[x]) if kind!='bar' else row[x];xs.append(xv)
  for y in ys:
   value=float(row[y])
   if not math.isfinite(value):raise ValueError('non-finite source value; decide treatment explicitly')
   error_column=yerrs[ys.index(y)] if yerrs else None
   error=float(row[error_column]) if error_column else None
   if error is not None and (not math.isfinite(error) or error<0):raise ValueError('invalid supplied error range')
   errors[y].append(error);data[y].append(value);mapping.append({'series':y,'point':i,'csv_row':i+2,'x_column':x,'x_raw':row[x],'y_column':y,'y_raw':row[y],'value':value,'error_column':error_column,'error_value':error})
 fig,ax=plt.subplots(figsize=(7.2,4.6),constrained_layout=True)
 for j,y in enumerate(ys):
  if kind=='bar':
   width=.8/len(ys);ax.bar([i-.4+width/2+j*width for i in range(len(xs))],data[y],width=width,label=y,yerr=errors[y] if yerrs else None,capsize=3)
  elif yerrs:ax.errorbar(xs,data[y],yerr=errors[y],fmt='o' if kind=='scatter' else '-o',label=y,capsize=3)
  elif kind=='scatter':ax.scatter(xs,data[y],label=y)
  else:ax.plot(xs,data[y],marker='o',label=y)
 if kind=='bar':ax.set_xticks(range(len(xs)));ax.set_xticklabels(xs);ax.axhline(0,color='#555555',linewidth=.6)
 ax.set_xlabel(xlabel or x);ax.set_ylabel(ylabel or ', '.join(ys));ax.legend(frameon=False)
 
 for spine in ['top','right']:ax.spines[spine].set_visible(False)
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 for ext in ['svg','pdf','png']:fig.savefig(out/('figure.'+ext),dpi=300)
 plt.close(fig);(out/'data_mapping.json').write_text(json.dumps(mapping,indent=2,ensure_ascii=False),encoding='utf-8')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--csv',required=True);p.add_argument('--x',required=True);p.add_argument('--y',nargs='+',required=True);p.add_argument('--kind',choices=['bar','line','scatter'],default='line');p.add_argument('--out',required=True);p.add_argument('--yerr',nargs='+');p.add_argument('--xlabel');p.add_argument('--ylabel');a=p.parse_args()
 try:plot(a.csv,a.x,a.y,a.kind,a.out,a.xlabel,a.ylabel,a.yerr)
 except Exception as e:
  Path(a.out).mkdir(parents=True,exist_ok=True);Path(a.out,'plot_error.json').write_text(json.dumps({'status':'partial','reason':str(e)}),encoding='utf-8');raise SystemExit(1)
