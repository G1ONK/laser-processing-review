import json, re, hashlib
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from pypdf import PdfReader

ROOT = Path(r'D:\综述-三要素')
WORK = Path(__file__).parent
NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
md = (ROOT/'综述引言初稿_GBT7714.md').read_text(encoding='utf-8')
mapping = json.loads((WORK/'paragraph_citation_map.json').read_text(encoding='utf-8'))
refs = json.loads((WORK/'reference_order.json').read_text(encoding='utf-8'))
manifest = json.loads((WORK/'local_sources_manifest.json').read_text(encoding='utf-8'))
byid = {x['id']: x for x in manifest['records']}
body = md.split('## 1 引言\n\n',1)[1].split('\n\n## 参考文献',1)[0]
paras = body.split('\n\n')
labels = re.findall(r'\[([\d,\-]+)\]', body)
expanded=[]
for label in labels:
    for part in label.split(','):
        a=part.split('-')
        expanded.extend(range(int(a[0]),int(a[-1])+1))
first=list(dict.fromkeys(expanded))
assert first == list(range(1,38)), first
assert paras == [x['text'] for x in mapping]
assert len(refs)==37 and len(set(re.findall(r'DOI: ([^\s]+)\.',md)))==37
assert re.findall(r'^\[(\d+)\] ',md,flags=re.M)==[str(i) for i in range(1,38)]

with ZipFile(ROOT/'综述引言初稿_GBT7714.docx') as z:
    xml=E.fromstring(z.read('word/document.xml'))
    styles=E.fromstring(z.read('word/styles.xml'))
    ps=xml.xpath('/w:document/w:body/w:p',namespaces=NS)
    texts=[''.join(p.xpath('.//w:t/text()',namespaces=NS)) for p in ps]
    assert texts[2:13] == paras
    assert texts[13]=='参考文献'
    assert texts[14:] == [x['reference'] for x in refs]
    numbered=xml.xpath('//w:p[w:pPr/w:numPr]',namespaces=NS)
    assert len(numbered)==37
    bookmarks=xml.xpath('//w:bookmarkStart/@w:name',namespaces=NS)
    assert bookmarks==[f'Ref{i:03d}' for i in range(1,38)]
    anchors=xml.xpath('//w:hyperlink/@w:anchor',namespaces=NS)
    assert set(anchors).issubset(set(bookmarks)) and len(anchors)==len(labels)
    assert len(xml.xpath('//w:hyperlink/w:r/w:rPr/w:vertAlign[@w:val="superscript"]',namespaces=NS))==len(labels)
    assert not styles.xpath('//w:style[@w:styleId="Title"]/w:pPr/w:pBdr',namespaces=NS)
    footer=E.fromstring(z.read('word/footer1.xml'))
    assert footer.xpath('//w:fldSimple[contains(@w:instr,"PAGE")]',namespaces=NS)
    assert not xml.xpath('//w:ins|//w:del',namespaces=NS)
    assert not re.search(r'\ufffd|\{\{|待补|待核|TODO|turn\d+search', '\n'.join(texts))

pdf_path=WORK/'render_qa'/'综述引言初稿_GBT7714.pdf'
pdf=PdfReader(str(pdf_path))
pdftext='\n'.join(p.extract_text() or '' for p in pdf.pages)
assert '[37]' in pdftext
for r in refs:
    doi=re.search(r'DOI: ([^\s]+)\.',r['reference'])[1]
    assert doi in re.sub(r'\s+','',pdftext), doi
checks={
    'date':'2026-11-24',
    'body_paragraphs':len(paras),
    'body_chinese_characters':len(re.findall(r'[\u4e00-\u9fff]',body)),
    'references':37,
    'citation_groups':len(labels),
    'citation_first_appearance_sequential':True,
    'all_references_cited':True,
    'unique_dois':37,
    'md_docx_body_identical':True,
    'md_docx_reference_text_identical':True,
    'native_reference_numbered_paragraphs':len(numbered),
    'reference_bookmarks':len(bookmarks),
    'all_citation_groups_superscript_and_linked':True,
    'native_page_field':True,
    'no_title_border':True,
    'pdf_page_count':len(pdf.pages),
    'all_37_dois_present_in_rendered_pdf':True,
    'local_pdf_count':manifest['pdf_count'],
    'local_abstract_txt_count':manifest['text_count'],
    'renderer':'Microsoft Word native PDF export followed by pypdfium2 PNG rendering',
    'canonical_renderer_fallback_reason':'LibreOffice soffice.exe unavailable',
    'visual_qa':'pending',
    'files':{str(ROOT/f):hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in ['综述引言初稿_GBT7714.md','综述引言初稿_GBT7714.docx']},
}
(WORK/'validation_report.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8')

note='''# 引言写作与引文核对说明

核对日期：2026年11月24日。

## 本次交付与写作范围

正文见源文件夹中的《综述引言初稿_GBT7714.docx》和同名 Markdown 文件。采用《改版综述大纲.docx》的题目与引言逻辑，形成11个连续段落，不额外增加1.1—1.4小标题。正文包含约2700个汉字，37条参考文献均在正文中实际引用。参考文献按首次出现顺序重新编号，原文献库中的A/B/C/D编号仅用于内部溯源。

引言围绕三维异质集成的制造需求、通信与探测应用牵引、低损伤加工的物理与工程挑战、已有综述的覆盖范围及本文贡献展开。已有综述已涉及脉冲整形、高通量制造、异质集成或过程监测，因此本文的贡献定位为面向异质集成的耦合分析、比较条件、评价指标及装备实现，不宣称首次提出全部相关概念。

## 本地材料与核对深度

本地37个条目实际为35篇PDF和2份摘要TXT。已提取PDF文本，核对题名、DOI及用于引言的摘要、引言和相关证据段落；这不等于逐页精读全部文献。

- 文献[35]《Multiphoton 3D lithography》与[36]《The physics of 3D printing with light》目前仅有摘要TXT。本稿仅用其支持已有综述讨论的主题范围，不据此引入全文中的定量结果或具体工艺结论。
- 文献[17]《Integrated electro-optics on thin-film lithium niobate》本地文件为作者稿式排版，正式题录采用已核验的出版社信息。正式原文页面曾标注Publisher Correction；投稿前若涉及其具体性能数值，应连同更正内容复核。本稿仅作平台背景引用。
- 文献[3]的出版社页面曾标注Author Correction；本稿使用其作为集成非线性与量子光子材料的定性背景。
- PDF页码指文件内从1开始的页序，不等于论文印刷页码。IOP下载件含封面时，文章首页通常为PDF第2页。

## 段落与大纲及引文的对应

| 正文段落 | 对应大纲 | 段落任务 | 参考文献号 |
|---|---|---|---|
'''
for p in mapping:
    nums='、'.join(str(x['number']) for x in p['citations']) or '本文定义与评述范围'
    note+=f"| {p['paragraph']} | {p['outline_section']} | {p['job']} | {nums} |\n"
note+='''
## 关键证据与使用边界

| 文献 | 本稿支持的内容 | 需要保留的边界与核对位置 |
|---|---|---|
| [6]、[7] | 异质集成中的热预算与工艺兼容性 | 分别涉及材料生长和光子工艺，不是激光冷切割效果的直接证据。 |
| [13]、[14] | 有源器件与既有制造平台结合的进展 | 300 mm CMOS中试线或晶圆级平台的结果，不等于本文所述装备已在生产线上验证。 |
| [18] | 红外材料与CMOS读出电子学的集成 | 室温短波红外量子点成像器，不替代制冷型红外焦平面探测器的专门证据。 |
| [20] | 透明硬材料的裂纹风险与混合激光加工 | 相关讨论见PDF第2—3页；不可把某一材料或组合工艺的结果推广到全部材料。 |
| [21] | SiC亚表面损伤的检测与表征需求 | PDF第2页摘要及后续表征内容；该研究不是本文中激光损伤成因的直接证据。 |
| [22] | 异质连接中的热物性失配、残余应力及过程调控 | 重点相关内容见PDF第7、14—15、22页；焊接需要的局域熔融不应一概视为应消除的缺陷。 |
| [23] | 制造质量需要包含自旋—光学相干性保持 | PDF第1—2页；该波导与色心集成论文不是激光写入工艺的直接证据。 |
| [24] | 功能缺陷形成与非晶化损伤之间的工艺窗口 | PDF第1、5页；该研究使用纳秒激光，不应改写成飞秒加工成果。 |
| [25]、[26] | 体内写入中的非线性传播、焦前激发与载流子效应 | [25]相关内容见PDF第2、4、8页；[26]文章首页为PDF第2页。载流子积累不能直接等同于热积累。 |
| [27] | 透明功能固体超隐形切割的空间约束 | 材料与切割相关内容见PDF第6、8页；“反馈”在此涉及背散射干涉物理机制，不等同于外部传感器闭环控制。 |
| [28]—[30] | 超短脉冲仍有热效应，脉冲串可以改变效率与响应 | [30]的BiBurst由MHz/GHz两级时序组成，比较结论限定于文献实验条件，不推导“所有材料中同时提高效率和质量”。 |
| [31]、[32] | 并行光场组织与制造效率的关系 | 分别属于双光子增材聚合和薄膜表面纳米结构加工；不直接迁移其工艺窗口至体半导体切割。 |
| [33] | 激光直写光子线路与探测阵列的系统接口 | 支持集成接口实例，不支持本文三要素装备已经完成整机闭环或量产验证。 |
| [34]—[37] | 已有综述的主题覆盖范围 | [35]、[36]仅有摘要；不据此宣称已全面比较其全部章节或排除其他未检索综述。 |

## 术语与贡献表述

1. “三维异质集成”指多材料、器件或功能层的垂直与异质组合；“三维激光加工”指空间能量投送与局域成形、去除或改性能力，两者在正文中通过制造需求联系，不能互相替代。
2. “光控—热控—冷加工”作为本文的组织与分析框架。光控、时序/能量调控与材料响应相互耦合；“冷加工”在本稿中是低损伤质量要求，不被当作与光场、温度完全独立的第三个控制变量。
3. “冷”不等于零温升。评价应区分目标区域必要的相变或改性与非目标区域损伤，并包含热影响、亚表面损伤、界面状态及器件性能保持。
4. 单一调控是否足够、联合调控是否产生协同收益，需要在材料、能量、时间和装备条件具有可比性的前提下判断；不能由案例并列直接推出普遍优越性。
5. 大纲中的自主供给、产线与航天任务、整机性能和具体量化指标需要专门证据。现有37篇文献不足以替代作者自己的项目材料和产业事实，故未将其写成本文已经验证的成果。

## 引用格式与后续衔接

正文与文末按GB/T 7714顺序编码制整理：正文方括号编号，Word中为上标；文末列前三位作者，超过三位加“et al”，采用期刊文献类型标识[J]，包含年份、卷期、页码或文章号及DOI。文章号按出版社题录保留，不把DOI中的年份自动当作正式卷期年份。

Word参考文献使用原生自动编号，正文引用链接到相应引文组的首条参考文献。正文上标为静态引用文本，尚未绑定EndNote或Zotero自动域；后续增删文献时应统一更新正文与文末序号。内部目录保存同序EndNote tagged文件《引言参考文献.enw》，便于后续导入文献管理器。

本次引文序号对应引言草稿，续写后续章节时建议保留当前文献身份信息，按全稿首次出现顺序统一编号。
'''
note+='\n## 新编号与原文献库编号\n\n| 引言编号 | 原编号 | DOI | 本地材料 |\n|---|---|---|---|\n'
for r in refs:
    src=byid[r['id']]
    note+=f"| [{r['number']}] | {r['id']} | {src['doi']} | {'PDF' if src['source_type']=='pdf' else '摘要TXT'} |\n"
(ROOT/'引言写作与引文核对说明.md').write_text(note,encoding='utf-8')
print(json.dumps(checks,ensure_ascii=False,indent=2))
