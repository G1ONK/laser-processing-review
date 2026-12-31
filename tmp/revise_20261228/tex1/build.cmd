@echo off
setlocal
pushd "%~dp0" || exit /b 1
where xelatex >nul 2>nul || goto :missing
where bibtex >nul 2>nul || goto :missing
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
if errorlevel 1 goto :failed
bibtex main
if errorlevel 1 goto :failed
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
if errorlevel 1 goto :failed
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
if errorlevel 1 goto :failed
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
if errorlevel 1 goto :failed
echo.
echo Complete: main.pdf
popd
exit /b 0
:missing
echo XeLaTeX or BibTeX could not be found in PATH.
:failed
echo Build stopped. Check main.log or main.blg.
popd
pause
exit /b 1
