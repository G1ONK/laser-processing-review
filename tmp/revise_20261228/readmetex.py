from formatting import *
info=r"""# 面向异质集成的半导体高精度三维激光冷加工技术与制造装备

本工程为第 1 至 6 章的中文修订稿。第 7 章尚未撰写。第 3 章保留 11 月 29 日总稿的段落与节号，只在原表题下补回表 3-1。原稿中 3.2.1 至 3.2.3 的编号不变。

## 编译

请先解压整个工程，在 main.tex 所在目录编译。文件编码为 UTF-8。使用 XeLaTeX 和 BibTeX。Windows 上可双击 build.cmd，或依次运行以下命令。

```powershell
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
bibtex main
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

输出为 main.pdf。工程随附与本稿一致的 main.bbl。只查看原稿时可直接运行两次 XeLaTeX。修改题录、增加引用或调整顺序后，请重新执行完整编译。编译前请关闭会锁定 main.pdf 的查看器。

在 Windows 和 MiKTeX 环境下排版。需有 ctexart、fontspec、geometry、xcolor、graphicx、array、booktabs、ragged2e、hyperref 及较新的 LaTeX 内核。中文默认宋体、黑体、楷体和仿宋，找不到宋体时尝试 Fandol。西文优先 Times New Roman 和 Arial。字体变化可能改变分页。

## 正文与标记

- main.tex 控制版式和章节顺序。正文在 chapters/01.tex 至 06.tex，保留原稿节号、图号和表号。
- images/fig5-1.pdf 用于排版，images/fig5-1.svg 为可编辑原图。修改原图后请同时更新 PDF。
- 正文直接说明本组前期工作及实验、估算、仿真与产线数据的归属。第 5 章绿色 G 标记用于定位本组案例。黄色“待补”表示缺直接证据，蓝色“待核”表示口径或条件需要核实。45 条批注均保存在相应段落或表格前的 % 注释内。
- 将 main.tex 中单独一行开头的 \\showmarkstrue 改为 \\showmarksfalse 可隐藏审阅标签及页脚图例。隐藏标记不会解决证据缺口。对已经发表的本组结果，投稿前请按目标期刊要求确认披露、引用与复用范围。

## 文献

references.bib 只包含正文使用的 224 条外部英文来源，含 216 篇期刊论文、2 篇会议论文和 6 条机构或产品网页资料。本组论文、内部报告和原备选清单未混入题录。正文按首次引用次序编号，使用通用英文顺序编码样式。期刊名斜体，卷号加粗，题名链接至 DOI 或英文来源。末条在线发表论文保留 DOI，卷号与文章号待更新。

- 使用 \\cite{R001} 或 \\cite{R002,R003}。R001 至 R224 是稳定引用键，后三位对应随附 EndNote 库的记录号及标签 REV-001 至 REV-224。屏幕上的方括号序号会按引用顺序计算，不宜根据序号猜测引用键。
- numeric.tex 负责排序、连续编号压缩及正文跳转，仅使用必选参数。review.bst 负责文末格式。修改作者时请同步维护 author 和 shortauthor 两项。
- Word 和 LaTeX 是独立文件。增删引文后两者不会自动同步。编号、题名、记录号与审阅标记详见交付目录内的“引文修订与内部核对.html”。该内部核对页不属于稿件。
"""
write(tproj/'README.md',info.replace(chr(92)*2,chr(92)))
print((tproj/'README.md').stat().st_size)
zipname=output/'LaTeX工程.zip'
expected={'main.tex','main.bbl','review.bst','numeric.tex','references.bib','README.md','build.cmd','images/fig5-1.pdf','images/fig5-1.svg'}|{f'chapters/{i:02d}.tex'for i in range(1,7)}
contents={x.relative_to(tproj).as_posix():x for x in tproj.rglob('*')if x.is_file()}
assert set(contents)==expected
with zipfile.ZipFile(zipname,'w',zipfile.ZIP_DEFLATED)as z:
 for k,p in sorted(contents.items()):z.write(p,'LaTeX/'+k)
with zipfile.ZipFile(zipname)as z:
 assert not z.testzip()
 for k,p in contents.items():assert p.read_bytes()==z.read('LaTeX/'+k)
 z.extractall('zipfinal')
print('Zip OK',len(contents),zipname.stat().st_size)

