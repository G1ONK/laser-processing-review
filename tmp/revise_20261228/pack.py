from formatting import *
from zipfile import ZipFile,ZIP_DEFLATED
proj=output/'LaTeX工程.zip'
write(tproj/'README.md',rd('readme.txt').rstrip()+'\n')
cmds=re.findall(r'^(?:xelatex [^\n]+|bibtex main)$',rd('readme.txt'),re.M)
assert len(cmds)==5
build=['@echo off','setlocal','pushd "%~dp0" || exit /b 1','where xelatex >nul 2>nul || goto :missing','where bibtex >nul 2>nul || goto :missing']
for k in cmds:build.extend([k,'if errorlevel 1 goto :failed'])
build.extend(['echo.','echo Complete: main.pdf','popd','exit /b 0',':missing','echo XeLaTeX or BibTeX could not be found in PATH.',':failed','echo Build stopped. Check main.log or main.blg.','popd','pause','exit /b 1'])
(tproj/'build.cmd').write_bytes(('\r\n'.join(build)+'\r\n').encode('ascii'))
allfiles=sorted([p for p in tproj.rglob('*') if p.is_file()])
assert len(allfiles)==15, [str(p) for p in allfiles]
with ZipFile(proj,'w',ZIP_DEFLATED,compresslevel=9)as z:
 for p in allfiles:z.write(p,'LaTeX/'+p.relative_to(tproj).as_posix())
with ZipFile(proj)as z:
 assert z.testzip()is None
 for p in allfiles:assert z.read('LaTeX/'+p.relative_to(tproj).as_posix())==p.read_bytes()
 if len(sys.argv)>1:
  unpack=wd/sys.argv[1]
  assert not unpack.exists()
  z.extractall(unpack)
print(proj.stat().st_size,len(allfiles))
