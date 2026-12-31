import site,sys,time,os
from pathlib import Path
site.addsitedir(str(Path('wordhelper').resolve()))
import win32com.client as wc,pythoncom
op=sys.argv[1] if len(sys.argv)>1 else 'review'
dapp=wc.DispatchEx('Word.Application')
dapp.Visible=False;dapp.DisplayAlerts=0;dapp.AutomationSecurity=3
print('started',flush=True)
try:
 doc=dapp.Documents.Open(str(Path(op+'.docx').resolve()),False,True,False)
 print('opened',flush=True)
 try:
  doc.Repaginate();n=doc.ComputeStatistics(2);print(n,flush=True)
  if len(sys.argv)>2 and sys.argv[2]=='emf':
   folder=Path('epages');folder.mkdir(exist_ok=True)
   pane=doc.ActiveWindow.Panes(1)
   for x in range(1,n+1):
    p=pane.Pages(x)
    b=p.EnhMetaFileBits
    (folder/(str(x)+'.emf')).write_bytes(bytes(b));print(x,len(b),flush=True)
  else:
   doc.ExportAsFixedFormat(str(Path(op+'.pdf').resolve()),17,False,0,0,1,n,0,False,False,1,False,True,False)
   print('done',flush=True)
 finally:doc.Close(0)
finally:dapp.Quit(0)
