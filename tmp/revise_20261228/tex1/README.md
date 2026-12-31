# 面向异质集成的半导体高精度三维激光冷加工技术与制造装备

本工程包含第 1 至 6 章及正文引用的 251 条参考文献。第 7 章留待后续写作。第三章沿用 11 月 29 日总稿的段落与节号，只在原表题下补回表 3-1。第三章原有 3.2.1 至 3.2.3，未另拟 3.2 标题。

## 编译

请先解压整个工程，在 main.tex 所在目录运行命令。文件编码为 UTF-8，使用 XeLaTeX 和 BibTeX。工程随附与本稿一致的 main.bbl，首次阅稿可直接运行两次 XeLaTeX。增删引用、调整顺序或修改题录后，采用完整编译顺序。

```powershell
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
bibtex main
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

输出为 main.pdf。也可以在 Windows 上双击相同目录的 build.cmd。脚本逐步检查退出状态，遇到错误会保留日志。编译前请关闭会锁定 main.pdf 的查看器。

本次使用 Windows、MiKTeX 及系统字体直接编译。若在编辑器中自动构建超时，请使用上述命令或 build.cmd。工程使用 ctexart、fontspec、geometry、xcolor、graphicx、array、booktabs、ragged2e、hyperref 及较新的 LaTeX 内核。中文默认宋体、黑体、楷体和仿宋，找不到宋体时尝试 Fandol。西文优先 Times New Roman 和 Arial。不同系统的字体会影响换行与分页。

## 编辑与审阅

- main.tex 控制版式和章节顺序。正文在 chapters/01.tex 至 06.tex，各级节号、图号和表号沿用原稿的写法，按文字保留。
- 第五章使用 images/fig5-1.pdf 排版。同目录 SVG 为可编辑的原图，若修改请同步导出 PDF。
- 绿色 G 表示本组的工艺、实测、估算、仿真或产线资料。黄色“待补”表示缺直接依据，蓝色“待核”表示口径或适用条件有待核实。每条 Word 批注都写在相应段落或表格前的 % 注释中，另有 5 条合稿核对意见 M01 至 M05。
- 将 main.tex 中单独一行开头的 \showmarkstrue 改为 \showmarksfalse，可临时隐藏标识和页脚图例。此操作不改变资料的证据状态。
- references.bib 共有 363 条题录。C001 至 C251 为本次合稿的引用键，S001 至 S112 为备选键，文末只输出实际引用的条目。将备选文献加入正文后，请重新编译。键名保持稳定，显示序号会按首次出现顺序重新计算。
- 使用 \cite{C001} 或 \cite{C001,C002,C003}。numeric.tex 负责排序、连续编号压缩及正文跳转，仅使用必选参数。review.bst 为本稿的顺序编码样式。author 保存作者信息，shortauthor 保存本文排版用的署名，修改作者时请同步修改两者。
- Word 和 LaTeX 是本次合稿的两份独立稿本。修改任何一版后，另一版不会自动变化。引用键、合稿号、各稿原编号和 EndNote 记录号可在交付目录的“文献与核对”中对照。
