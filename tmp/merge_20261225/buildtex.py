from pathlib import Path
import subprocess as sp,sys,os,shutil,time
folder=Path.cwd()
loc=folder.parents[1]/'综述合稿_第1至6章'/'LaTeX'
out=Path(sys.argv[1] if len(sys.argv)>1 else 'tex1').resolve()
out.mkdir(exist_ok=True)
for p in loc.iterdir():
 if p.is_file():shutil.copy2(p,out/p.name)
 elif p.is_dir():shutil.copytree(p,out/p.name,dirs_exist_ok=True)
for idx in range(5):
 cmd=['xelatex','-disable-installer','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','main.tex']if idx!=1 else ['bibtex','main']
 r=sp.run(cmd,cwd=out,stdout=sp.PIPE,stderr=sp.STDOUT,timeout=140)
 (out/f'log{idx}.txt').write_bytes(r.stdout)
 txt=r.stdout.decode('utf8','replace')
 print(idx,cmd[0],r.returncode,len(r.stdout),flush=True)
 if r.returncode:
  print(txt[-1550:]);sys.exit(1)
 if idx==4:print(txt[-390:])
shutil.copy2(out/'main.pdf',out/'proof.pdf')
