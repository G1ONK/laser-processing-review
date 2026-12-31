import json, re, html, hashlib, unicodedata
from pathlib import Path
from collections import Counter
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(r'D:\综述-三要素')
OUT=Path(__file__).parent
META=json.loads((ROOT/'_引言文献核验'/'selected_introduction_records.json').read_text(encoding='utf-8'))['records']
M={r['id']:r for r in META}
PUBLISHER={r['id']:r for r in json.loads((ROOT/'_引言文献核验'/'publisher_verification.json').read_text(encoding='utf-8'))}
LOCAL={r['id']:r for r in json.loads((OUT/'local_sources_manifest.json').read_text(encoding='utf-8'))['records']}
TITLE='面向异质集成的半导体高精度三维激光冷加工技术与制造装备'

# Stable source IDs are converted into sequential references by first appearance.
DRAFT=[
('P01','1.1','制造对象由单材料平面平台转向异质与垂直集成',
'半导体系统性能的提升，正由单一材料平台上的器件缩尺度，扩展到不同材料、器件与功能单元的异质集成。二维半导体与硅工艺的结合，以及二维材料和三维单晶薄膜的范德华组装，为组合不同材料的电子与光学功能提供了路径{{A02,A01}}；集成非线性与量子光子学的发展，则进一步拓展了材料平台对损耗控制、波导制造和功能集成的要求{{D07}}。高密度层间互连和单晶半导体垂直集成的进展表明，制造对象已从孤立的平面器件拓展为相互连接的功能层与三维结构{{A03,A10}}。相应地，制造技术需要回答的不仅是能否形成预定形貌，还包括能否在加工目标区域的同时，保持相邻材料、既有器件及层间界面的完整性。'),
('P02','1.1','三维异质集成的热预算与晶圆制造约束',
'三维异质集成使工艺兼容性成为制造路线选择的前提。用于上层材料生长、改性与连接的工艺，必须兼顾下层器件和已有互连可承受的热预算。面向硅后道集成的低热预算单层 MoS₂ 生长，以及免高温退火的低损耗 Si₃N₄ 光子工艺，分别从材料制备与光子平台制造角度体现了这一约束{{A04,C11}}。LiNbO₃ 与 Si₃N₄ 的晶圆级键合、面向规模制造的 LiTaO₃ 集成光路，则说明材料功能优势需要与界面构筑、工艺重复性及晶圆成本共同考虑{{A07,A08}}。晶圆级超低损耗 Si₃N₄ 电路的研究进一步表明，单个器件的优异性能还须转化为全片统计意义上的一致性与良率{{A09}}。因此，面向 Si、SiC、III–V 族半导体、铁电晶体、红外探测材料及玻璃等平台的加工技术，需要在各自材料特性之外，考虑其在异质结构中的工艺顺序与相互影响。'),
('P03','1.2','通信与计算对可规模制造的应用牵引',
'通信与计算应用正在把上述制造约束转化为具体的器件和系统需求。三维电子—光子集成可用于降低片间数据传输的能耗与面积开销，III–V 增益材料与低损耗 Si₃N₄ 回路的集成则能够支持高相干片上光源{{A05,A06}}。在制造尺度上，300 mm CMOS 中试线中的 GaAs 激光二极管，以及 InP–LiNbO₃ 晶圆级集成相干接收芯片，分别展示了有源光源和高速接收功能与既有制造平台结合的进展{{B01,B06}}。这些研究将制造能力的评价从局部成形精度延伸到材料兼容性、集成密度和可扩展性，也使工艺积累、装备稳定运行与重复制造能力成为高端器件技术体系的重要组成部分。'),
('P04','1.2','感知与探测的功能要求及材料多样性',
'探测与感知对制造质量的要求同样具有明确的功能指向。薄膜铌酸锂微波光子处理引擎和集成毫米波雷达，将高速电光转换、低损耗光子网络与紧凑系统结合，其发展依赖于材料、微纳加工和器件集成的协同{{B02,B03,D08}}。与 CMOS 单片集成的室温短波红外量子点成像器，为红外探测材料与读出电子学的结合提供了另一类实例{{B04}}；4H-SiC 高品质因数微谐振器则体现了宽禁带半导体在非线性光子器件中的应用潜力{{B05}}。这些平台的材料与工作原理不同，却共同要求制造过程在实现结构功能的同时控制附加损耗和性能离散，因而不能只以加工速度或最小特征尺寸衡量技术价值。'),
('P05','1.3','从结构损伤到器件功能保持的质量边界',
'低损伤制造首先需要识别不同层级的失效。透明硬材料中的局域温度梯度和机械应力可能诱发裂纹，SiC 的加工损伤则需要通过亚表面检测与截面表征加以辨识{{D01,C05}}。在透明材料及其异质连接中，热物性差异、能量沉积不对称和残余应力又会影响熔融区形态与连接质量{{D03}}。因此，切割边缘崩损、体内微裂纹、亚表面缺陷和界面结合状态应分别评价，而不能由表面形貌替代全部质量证据。功能器件还对缺陷提出了更严格且更具体的要求：SiC 色心与纳米光子波导的集成需要保持自旋—光学相干性，而纳秒激光在 SiC 光子晶体腔内写入功能缺陷的研究表明，有效缺陷形成与非晶化损伤之间存在需要辨识的工艺窗口{{C10,C12}}。加工质量由此必须同时关联几何完整性、材料结构与器件功能。'),
('P06','1.3','三维能量投送取决于动态材料响应',
'超快激光为局域去除、内部改性与三维直写提供了灵活手段，但入射光场并不直接等同于材料内部的有效能量沉积分布。在硅和 GaAs 中，强非线性传播与焦前等离子体会改变能量输运，限制体内改性的空间可控性{{C01,C04}}。预电离等离子体种子与同步写入、利用脉冲串管理焦前激发和焦区载流子积累等研究表明，聚焦条件需要与瞬态材料响应共同设计{{C01,C04}}。对于玻璃、LiNbO₃ 和 LiTaO₃ 等透明功能固体，背散射干涉反馈驱动的超隐形切割则展示了同时约束横向作用尺度和纵向能量沉积的可能性{{C02}}。这类进展提示，三维加工精度不仅取决于光学系统的名义分辨率，还取决于光场在动态介质中的传播及其诱导的局域响应。'),
('P07','1.3','脉冲时序与热效应需要按目标管理',
'脉冲宽度的缩短也不能直接等同于热影响的消失。高强度下的等离子体屏蔽和重复照射下的热积累，会使提高加工效率与保持质量之间出现竞争{{D04}}；飞秒脉冲在预制硅微结构中诱导局域相爆炸的结果，也说明超短时间尺度的激发仍可伴随强烈热相变{{C07}}。另一方面，在总入射能量相同的比较条件下，具有 MHz/GHz 两级时序的嵌套脉冲串（BiBurst）硅烧蚀研究显示，改变时序组织能够提高材料去除效率{{C03}}。因此，时序调控的作用不能仅归结为“减热”：不同脉冲间隔可能主要影响载流子积累、能量吸收或热扩散，其收益和代价必须结合材料、作用深度及工艺目标判断。需要抑制的是非目标区域的损伤，而不是不加区分地排除所有热过程。'),
('P08','1.3','从局域精度走向制造产能与系统接口',
'从局域加工走向制造系统，还需要把空间调控能力转化为产能、一致性和可集成性。数字全息多焦点并行双光子聚合展示了三维制造的吞吐量提升路径，半导体/金属薄膜上的表面等离激元干涉加工则展示了晶圆尺度快速纳米结构制造{{C08,C09}}。前者属于增材聚合，后者属于薄膜表面结构加工，其工艺窗口不能直接平移到体半导体切割，但两者均为光场组织与制造效率之间的联系提供了参照。飞秒激光直写光子线路与硅单光子雪崩二极管阵列的直接耦合，进一步将激光加工与系统接口联系起来{{B07}}。由此，装备层面的关键问题是如何协调激光源、光场调制、运动执行和过程监测，使局部最优条件能够稳定地覆盖实际加工范围。'),
('P09','1.4','承认已有综述覆盖范围并界定本文增量',
'已有综述为理解这些问题奠定了基础。透明硬材料的混合激光精密加工综述已系统讨论辅助介质与多步工艺组合{{D01}}；飞秒微纳加工综述已覆盖脉冲整形、高通量制造和功能材料异质集成{{D02}}；超快激光焊接综述则将瞬态激发、时空整形、异质连接与原位监测联系起来{{D03}}。多光子三维光刻及光三维打印的综述进一步讨论了分辨率、制造速率、材料范围和仪器实现之间的关系，转印综述则总结了界面黏附调节及外部刺激辅助集成{{D05,D06,D09}}。在这些认识之上，面向半导体异质集成制造的综述还需要回答：不同材料和工艺中的低损伤指标能否进行有条件的比较，何时单一调控已足够，何时联合调控确有必要，以及局域相互作用的进展如何转化为可监测、可重复的装备能力。'),
('P10','1.4','界定光控 热控 冷加工及其耦合关系',
'基于上述问题，本文以“光控—热控—冷加工”为组织框架，贯通空间能量投送、时间尺度上的能量演化与材料响应。其中，光控关注焦场、波前及加工路径对作用位置和体积分布的调节；热控关注脉冲时序与能量输入对载流子、热量及应力演化的影响；冷加工则被界定为在完成目标去除或局域改性的同时，将非目标热影响、结构损伤与功能退化限制在可接受范围内的加工要求。三者并非相互独立的控制变量：光场与时序共同决定能量沉积，材料响应又反过来改变后续光的传播和吸收。因此，本文不将“冷”等同于严格无温升，也不预设所有工况都需要更复杂的联合调控，而是关注可验证的工艺窗口及协同作用成立的条件。'),
('P11','1.4','评述范围 评价准则与装备实现',
'本文聚焦 Si、SiC、III–V 族半导体及 LiNbO₃/LiTaO₃、玻璃等相关异质集成平台，以低损伤去除和局域改性为主线，兼顾连接、封装与局部热处理的工艺兼容性。在梳理代表性工艺及单要素调控进展的基础上，比较光场、脉冲时序和材料响应的耦合方式，并从损伤层、热影响区、三维形貌精度、产能、良率及器件性能保持等维度讨论评价依据。进一步结合光场调制、激光源时序控制、精密运动、过程监测和反馈控制等装备环节，分析工艺能力向制造系统转化的条件与限制。本文旨在为不同材料、结构及制造任务提供有边界的路线比较，而不将单一材料中的最优参数或局部精度纪录直接推广为通用加工能力。'),
]

ARTICLE_NUMBERS={'A07':'3499','A09':'2236','B05':'139','B06':'172','B07':'199','C01':'6733','C07':'6688','C08':'1716','C09':'189','C11':'156','D01':'162','D05':'15','D09':'396'}
for id,num in ARTICLE_NUMBERS.items():
    M[id]['pages']=num
    M[id]['issue']=''  # Continuous-publication journals: cite volume and eLocator.

order=[]
def ids(text):
    return [id for match in re.finditer(r'\{\{([^}]+)\}\}',text) for id in match[1].split(',')]
for _,_,_,t in DRAFT:
    for id in ids(t):
        assert id in M
        if id not in order:order.append(id)
assert len(order)==37 and set(order)==set(M)
NUMBER={id:i+1 for i,id in enumerate(order)}

def citation_label(group):
    vals=sorted(set(NUMBER[id] for id in group))
    parts=[];i=0
    while i<len(vals):
        j=i
        while j+1<len(vals) and vals[j+1]==vals[j]+1:j+=1
        if j-i>=2:parts.append(f'{vals[i]}-{vals[j]}')
        else:parts.extend(str(v) for v in vals[i:j+1])
        i=j+1
    return '['+','.join(parts)+']'

def rendered(text):
    return re.sub(r'\{\{([^}]+)\}\}',lambda m:citation_label(m[1].split(',')),text)

def initials(given):
    return ' '.join(t[0].upper() for t in re.split(r'[\s.\-]+',given.strip()) if t)

def author_ibt(id):
    vals=PUBLISHER[id].get('authors') or M[id]['authors']
    formatted=[]
    for x in vals[:3]:
        if ',' in x:
            family,given=x.split(',',1)
        else:
            parts=x.split(); family=parts[-1];given=' '.join(parts[:-1])
        formatted.append(f'{family.strip().upper()} {initials(given)}')
    if len(vals)>3:formatted.append('et al')
    return ', '.join(formatted)

def reference(id):
    r=M[id]
    assert r.get('volume') and r.get('pages'),id
    vol=str(r['volume'])+(f"({r['issue']})" if r.get('issue') else '')
    return f"{author_ibt(id)}. {html.unescape(r['title'])}[J]. {html.unescape(r['journal'])}, {r['year']}, {vol}: {r['pages']}. DOI: {r['doi']}."

REFERENCES=[reference(id) for id in order]
BODY=[rendered(t) for *_,t in DRAFT]

md='# '+TITLE+'\n\n## 1 引言\n\n'+'\n\n'.join(BODY)+'\n\n## 参考文献\n\n'+'\n\n'.join(f'[{i}] {r}' for i,r in enumerate(REFERENCES,1))+'\n'
MD=ROOT/'综述引言初稿_GBT7714.md'
MD.write_text(md,encoding='utf-8')

doc=Document()
sec=doc.sections[0]
sec.page_width=Cm(21);sec.page_height=Cm(29.7)
sec.top_margin=Cm(2.5);sec.bottom_margin=Cm(2.5)
sec.left_margin=Cm(2.6);sec.right_margin=Cm(2.6)
sec.header_distance=Cm(1.1);sec.footer_distance=Cm(1.2)

def style_font(style,latin,cjk,size):
    style.font.name=latin;style.font.size=Pt(size);style.font.color.rgb=RGBColor(0,0,0)
    fonts=style.element.get_or_add_rPr().get_or_add_rFonts()
    fonts.set(qn('w:ascii'),latin);fonts.set(qn('w:hAnsi'),latin);fonts.set(qn('w:eastAsia'),cjk)
style_font(doc.styles['Normal'],'Times New Roman','宋体',12)
normal=doc.styles['Normal'].paragraph_format
normal.first_line_indent=Pt(24);normal.line_spacing=1.5;normal.space_after=Pt(5)
normal.widow_control=True
style_font(doc.styles['Title'],'Times New Roman','黑体',16)
title_ppr=doc.styles['Title'].element.get_or_add_pPr()
for border in list(title_ppr.findall(qn('w:pBdr'))):
    title_ppr.remove(border)
doc.styles['Title'].paragraph_format.space_after=Pt(18)
doc.styles['Title'].paragraph_format.keep_with_next=True
style_font(doc.styles['Heading 1'],'Times New Roman','黑体',14)
doc.styles['Heading 1'].paragraph_format.space_before=Pt(0)
doc.styles['Heading 1'].paragraph_format.space_after=Pt(10)
doc.styles['Heading 1'].paragraph_format.keep_with_next=True
doc.core_properties.title=TITLE
doc.core_properties.subject='综述引言'
doc.core_properties.author=''
doc.core_properties.last_modified_by=''

p=doc.add_paragraph(TITLE,'Title');p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.first_line_indent=Pt(0)
p=doc.add_paragraph('1 引言','Heading 1');p.paragraph_format.first_line_indent=Pt(0)

def add_cite(p,group):
    # Superscript, black, internally linked to the first cited reference.
    vals=sorted(set(NUMBER[id] for id in group))
    h=OxmlElement('w:hyperlink');h.set(qn('w:anchor'),f'Ref{vals[0]:03d}');h.set(qn('w:history'),'1')
    r=OxmlElement('w:r');rp=OxmlElement('w:rPr')
    fs=OxmlElement('w:sz');fs.set(qn('w:val'),'19');rp.append(fs)
    va=OxmlElement('w:vertAlign');va.set(qn('w:val'),'superscript');rp.append(va)
    co=OxmlElement('w:color');co.set(qn('w:val'),'000000');rp.append(co)
    rf=OxmlElement('w:rFonts');rf.set(qn('w:ascii'),'Times New Roman');rf.set(qn('w:hAnsi'),'Times New Roman');rp.append(rf)
    r.append(rp);tx=OxmlElement('w:t');tx.text=citation_label(group);r.append(tx);h.append(r);p._p.append(h)

for *_,raw in DRAFT:
    p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    pos=0
    for m in re.finditer(r'\{\{([^}]+)\}\}',raw):
        p.add_run(raw[pos:m.start()]);add_cite(p,m[1].split(','));pos=m.end()
    p.add_run(raw[pos:])

p=doc.add_paragraph('参考文献','Heading 1')
p.paragraph_format.first_line_indent=Pt(0)

# Native Word numbering for the reference list, rather than typed labels.
numbering=doc.part.numbering_part.element
existing_abs=[int(x.get(qn('w:abstractNumId'))) for x in numbering.findall(qn('w:abstractNum'))]
abs_id=max(existing_abs+[0])+1
an=OxmlElement('w:abstractNum');an.set(qn('w:abstractNumId'),str(abs_id))
ml=OxmlElement('w:multiLevelType');ml.set(qn('w:val'),'singleLevel');an.append(ml)
lvl=OxmlElement('w:lvl');lvl.set(qn('w:ilvl'),'0')
for name,val in [('start','1'),('numFmt','decimal'),('lvlText','[%1]'),('lvlJc','left'),('suff','space')]:
    x=OxmlElement('w:'+name);x.set(qn('w:val'),val);lvl.append(x)
pp=OxmlElement('w:pPr');ind=OxmlElement('w:ind');ind.set(qn('w:left'),'450');ind.set(qn('w:hanging'),'450');pp.append(ind);lvl.append(pp)
an.append(lvl);numbering.append(an)
nrp=OxmlElement('w:rPr')
nrf=OxmlElement('w:rFonts');nrf.set(qn('w:ascii'),'Times New Roman');nrf.set(qn('w:hAnsi'),'Times New Roman');nrp.append(nrf)
nsz=OxmlElement('w:sz');nsz.set(qn('w:val'),'21');nrp.append(nsz);lvl.append(nrp)
existing_num=[int(x.get(qn('w:numId'))) for x in numbering.findall(qn('w:num'))]
num_id=max(existing_num+[0])+1
nu=OxmlElement('w:num');nu.set(qn('w:numId'),str(num_id));aid=OxmlElement('w:abstractNumId');aid.set(qn('w:val'),str(abs_id));nu.append(aid);numbering.append(nu)

for i,text in enumerate(REFERENCES,1):
    p=doc.add_paragraph()
    pf=p.paragraph_format;pf.first_line_indent=Pt(-22.5);pf.left_indent=Pt(22.5)
    pf.line_spacing=1.15;pf.space_after=Pt(7);pf.keep_together=True
    numpr=OxmlElement('w:numPr');il=OxmlElement('w:ilvl');il.set(qn('w:val'),'0');numpr.append(il)
    nid=OxmlElement('w:numId');nid.set(qn('w:val'),str(num_id));numpr.append(nid);p._p.get_or_add_pPr().append(numpr)
    bs=OxmlElement('w:bookmarkStart');bs.set(qn('w:id'),str(100+i));bs.set(qn('w:name'),f'Ref{i:03d}');p._p.append(bs)
    r=p.add_run(text);r.font.size=Pt(10.5)
    be=OxmlElement('w:bookmarkEnd');be.set(qn('w:id'),str(100+i));p._p.append(be)

fp=sec.footer.paragraphs[0];fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
fp.paragraph_format.first_line_indent=Pt(0)
r=fp.add_run();r.font.name='Times New Roman';r.font.size=Pt(10)
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),' PAGE ')
fr=OxmlElement('w:r');ft=OxmlElement('w:t');ft.text='1';fr.append(ft);field.append(fr);fp._p.append(field)
DOCX=ROOT/'综述引言初稿_GBT7714.docx'
doc.save(DOCX)

# Reference-manager export contains the same records, in first-citation order.
enw=[]
for id in order:
    r=M[id];enw.extend(['%0 Journal Article']+['%A '+a for a in r['authors']]+['%T '+html.unescape(r['title']),'%J '+html.unescape(r['journal']),'%D '+str(r['year']),'%V '+str(r['volume'])])
    if r.get('issue'):enw.append('%N '+str(r['issue']))
    enw.extend(['%P '+str(r['pages']),'%R '+r['doi'],'%U https://doi.org/'+r['doi'],''])
(OUT/'引言参考文献.enw').write_text('\n'.join(enw),encoding='utf-8')

# Persist paragraph-to-source links to make every citation auditable.
mapping=[]
for pid,section,job,raw in DRAFT:
    unique=list(dict.fromkeys(ids(raw)))
    mapping.append({'paragraph':pid,'outline_section':section,'job':job,'text':rendered(raw),'citations':[{'number':NUMBER[id],'id':id,'doi':M[id]['doi'],'local_file':LOCAL[id]['file'],'source_type':LOCAL[id]['source_type']} for id in unique]})
(OUT/'paragraph_citation_map.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'reference_order.json').write_text(json.dumps([{'number':i+1,'id':id,'reference':REFERENCES[i]} for i,id in enumerate(order)],ensure_ascii=False,indent=2),encoding='utf-8')

bodychars=sum(len(re.findall(r'[\u4e00-\u9fff]',t)) for t in BODY)
print(json.dumps({'files':[str(MD),str(DOCX)],'paragraphs':len(BODY),'cjk_characters_body':bodychars,'body_characters_including_english_and_citations':sum(len(t) for t in BODY),'references':len(REFERENCES),'order':order},ensure_ascii=False,indent=2))
