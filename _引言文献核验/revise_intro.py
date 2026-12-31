from copy import deepcopy
from pathlib import Path
import re

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph


ROOT = Path(r"D:\综述-三要素")
SOURCE = ROOT / "综述引言初稿_GBT7714 - 副本.docx"
OUTPUT = ROOT / "综述引言初稿_GBT7714_组内意见修订版.docx"


def insert_paragraph_before(anchor, text, style=None, citation_groups=()):
    new_p = OxmlElement("w:p")
    anchor._p.addprevious(new_p)
    paragraph = Paragraph(new_p, anchor._parent)
    if style is not None:
        paragraph.style = style
    cursor = 0
    for match in re.finditer(r"\[[0-9,\- ]+\]", text):
        if match.start() > cursor:
            paragraph.add_run(text[cursor:match.start()])
        run = paragraph.add_run(match.group(0))
        run.font.superscript = True
        cursor = match.end()
    if cursor < len(text):
        paragraph.add_run(text[cursor:])
    return paragraph


def apply_reference_style(paragraph, source_paragraph, number, content):
    paragraph.style = source_paragraph.style
    ppr = paragraph._p.pPr
    source_ppr = source_paragraph._p.pPr
    if source_ppr is not None:
        copied_ppr = deepcopy(source_ppr)
        if ppr is not None:
            paragraph._p.replace(ppr, copied_ppr)
        else:
            paragraph._p.insert(0, copied_ppr)
        ppr = copied_ppr
    else:
        ppr = paragraph._p.get_or_add_pPr()
    for tag in ("w:numPr",):
        element = ppr.find(qn(tag))
        if element is not None:
            ppr.remove(element)
    label = paragraph.add_run(f"[{number}]\t")
    body = paragraph.add_run(content)
    for run in (label, body):
        if source_paragraph.runs:
            source_run = source_paragraph.runs[-1]
            if source_run.font.name:
                run.font.name = source_run.font.name
            if source_run.font.size:
                run.font.size = source_run.font.size


doc = Document(SOURCE)
body_start = doc.paragraphs[2]
reference_heading = next(p for p in doc.paragraphs if p.text.strip() == "参考文献")
old_body_paragraphs = doc.paragraphs[2:9]

new_paragraphs = [
    (
        "半导体与集成电路技术构成现代信息系统的物质基础，其产业规模与应用范围持续扩展：全球半导体销售额于2024年达到6276亿美元，较上年增长19.1%[37]。与此同时，计算、通信、探测与感知对器件性能、能耗、集成密度和功能复杂度提出了更高要求，推动制造对象从单一材料和单层器件转向多材料、多界面及垂直堆叠的异质集成结构。三维电子—光子互连、片上光源以及集成微波光子处理与雷达系统，展示了材料、器件和系统协同设计带来的功能拓展[1, 3-5, 8]；CMOS单片集成的室温短波红外量子点成像器、300 mm CMOS中试线制造的GaAs激光器，以及InP–LiNbO₃晶圆级相干接收芯片，则分别体现了探测、发光和高速接收器件与既有制造平台的结合[2, 6, 9]。4H-SiC高品质因数微谐振器也体现了宽禁带半导体在非线性光子器件中的应用潜力[7]。二维半导体与硅工艺、范德华组装及高密度层间互连进一步扩展了材料和结构组合方式[10-13]。异质集成由此成为拓展单一材料功能边界的重要路径，也使精密制造必须同时应对材料物性差异、界面完整性、既有器件热预算与结构精度等约束[14-20]。",
        ((107, 111), (406, 422), (512, 524), (609, 618), (686, 694), (774, 783), (865, 875)),
    ),
    (
        "激光加工可通过组织光场空间分布和调节脉冲时间结构，在材料表面或内部实现局域去除、结构改性、连接与三维直写，为复杂异质结构的选择性制造提供了可编程的能量投送方式[21, 22]。聚焦条件、波前与扫描路径影响作用位置和体积分布；脉宽、重复频率及脉冲串则改变能量沉积的时间尺度。能量吸收后产生的载流子激发、晶格响应、热量和应力共同参与材料去除或改性。对于透明材料，或在特定波长与强度下可通过非线性吸收耦合的材料，能量还可沉积于体内焦区，实现内部改性、隐形切割和三维直写[23-30]。数字全息多焦点加工与晶圆尺度激光纳米结构制造，则分别展示了并行三维写入和大面积高速加工的潜力[31, 32]。本文将“冷加工”作为工作术语，指以非热效应驱动的晶格结构重构作为目标改性机制，并将非目标热影响及伴生缺陷限制在可接受范围内的加工状态。这里的“非热效应”是指光激发载流子直接改变键合与晶格动力学、使结构演化不单由平衡热积累支配；“冷”不表示材料没有温升，也不等同于采用超短脉冲。半导体中的非热熔化及其载流子—晶格动力学研究为这一机制边界提供了物理依据[38, 39]。",
        ((187, 193), (450, 457), (681, 687)),
    ),
    (
        "实现上述目标仍需处理光场设定与实际能量沉积之间的偏差，以及非热结构演化与热效应并存所带来的工艺权衡。材料内的非线性传播、载流子激发、热积累和应力传递会共同改变改性结果；超短脉冲并不意味着没有热影响，强烈局域激发甚至可触发相爆炸等热结构变化[23-28, 33]。因此，本文把光控、热控与冷加工作为相互关联的分析要素：光控调节能量作用的空间位置和范围，热控管理脉冲时序及热量演化，冷加工则规定目标晶格重构和非目标损伤的质量边界。三者的协同价值需要由目标结构、热影响区、缺陷和器件功能保持等可测指标判定，而不能由单一脉宽或个别精度纪录推定。",
        ((271, 279),),
    ),
    (
        "已有研究与综述分别讨论了透明硬材料的混合激光精密加工、飞秒微纳加工中的脉冲整形与高通量制造、超快激光焊接的时空调制及过程监测，以及多光子三维光刻、光三维打印和转印集成等主题[16, 17, 27, 34-36]。在这些进展基础上，面向半导体异质集成制造，仍需进一步厘清不同材料和工艺中的低损伤指标在何种条件下可以比较、单一调控何时足以满足要求，以及联合调控在何种情况下能够带来可验证的协同收益。",
        ((216, 225),),
    ),
    (
        "本文以“光控—热控—冷加工”协同为组织框架，围绕高精度三维激光加工中的空间能量投送、时间能量调制与非热晶格结构响应展开讨论。首先梳理相关工艺类型及单一调控策略的进展与局限；继而分析三要素的耦合机制、协同逻辑及其评价方法；随后讨论实现协同调控所需的关键技术与制造装备；最后结合典型器件制造场景，考察相关工艺在异质集成关键工序中的作用，并总结过程监测、稳定性与规模化应用面临的挑战。",
        (),
    ),
]

for paragraph in old_body_paragraphs:
    paragraph._element.getparent().remove(paragraph._element)

for text, spans in new_paragraphs:
    insert_paragraph_before(reference_heading, text, body_start.style, spans)

existing_refs = [p for p in doc.paragraphs if p.style.name == "EndNote Bibliography"]
reference_template = existing_refs[-1]

references = [
    (
        37,
        "Semiconductor Industry Association. Global semiconductor sales increase 19.1% in 2024[EB/OL]. (2025-02-07)[2026-11-25]. https://www.semiconductors.org/global-semiconductor-sales-increase-19-1-in-2024/.",
    ),
    (
        38,
        "Liu W H, Luo J W, Li S S, et al. The seeds and homogeneous nucleation of photoinduced nonthermal melting in semiconductors due to self-amplified local dynamic instability[J]. Science Advances, 2022, 8(27): eabn4430. DOI:10.1126/sciadv.abn4430.",
    ),
    (
        39,
        "Zijlstra E S, Kalitsov A, Zier T, et al. Squeezed thermal phonons precurse nonthermal melting of silicon as a function of fluence[J]. Physical Review X, 2013, 3(1): 011005. DOI:10.1103/PhysRevX.3.011005.",
    ),
]

last_ref = existing_refs[-1]
for number, content in references:
    new_p = OxmlElement("w:p")
    last_ref._p.addnext(new_p)
    paragraph = Paragraph(new_p, last_ref._parent)
    apply_reference_style(paragraph, reference_template, number, content)
    last_ref = paragraph

doc.core_properties.title = "面向异质集成的半导体高精度三维激光冷加工技术与制造装备——引言修订版"
doc.save(OUTPUT)
print(OUTPUT)
