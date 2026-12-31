from pathlib import Path
import fitz,json,re,unicodedata as ud
w=Path('C:/Users/ASUS/Desktop/8.23鉴定会议/打印清单')
base=Path('../..')
x=json.loads(Path('../chap45_01a2a1a3/data.json').read_text(encoding="utf-8-sig"))
groups={p['n']:p for p in x['papers']}
d={'report1':w/'1、研制报告 .pdf','report2':w/'2、技术总结报告.pdf',**{'test'+str(i):w/f'8.测试报告/测试报告{i}_15份.pdf' for i in [1,2,3]},'cn':'web/cnpdf'}
d.update({'g'+str(i):p['path'] for i,p in groups.items() if i in (3,17,1,30,22,31,32,5,18,40,58,64)})
t3=base/'第三章文献'
for k,prefix in {'xrd':'Electronically Driven','thz':'Laser ablation of silicon','du':'Towards finer','beta':'Closed-loop','nl':'Internal Nonthermal','low':'Low-damage precision','sli':'High-quality laser slicing','sy':'Synergistic mechanism','shi':'Innovative multiscale'}.items():
 p=next(iter(t3.rglob('*'+prefix[1:]+'*.pdf')),None)
 if p:d[k]=p
for k,prefix in {'yan':'2025 Yan','ha':'2022 Hasegawa','tab':'2022 Tabata'}.items():
 p=next(iter((base/'第二章文献与初稿/新增全文').rglob(prefix+'*.pdf')),None)
 if p:d[k]=p
out=Path('full');out.mkdir(exist_ok=True)
for k,pdf in d.items():
 try:
  with fitz.open(pdf,filetype="pdf") as src:
   vals=[p.get_text() for p in src]
  (out/(k+'.json')).write_text(json.dumps(vals,ensure_ascii=False),encoding='utf-8')
  if k.startswith(('test','rep')): print(k,len(vals),sum(map(len,vals)),re.sub('\\s+','',vals[0])[:75],flush=True)
  else:print(k,len(vals),re.findall(r"10\.\d{4,5}/[-A-Za-z0-9._/]+",vals[0])[:2],flush=True)
 except Exception as e: print(k,e)
Path('files.json').write_text(json.dumps({k:str(Path(v).resolve()) for k,v in d.items()},ensure_ascii=False),encoding='utf-8')
Path('own4.json').write_text(json.dumps({'g'+str(i):groups[i]['doi'] for i in (3,17,1,30,22,31,32,18,40,58,64)}),encoding='utf-8')

