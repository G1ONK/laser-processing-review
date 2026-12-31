from copy import deepcopy
from pathlib import Path
import re

from docx import Document
from docx.shared import RGBColor


ROOT = Path(r"D:\综述-三要素")
SOURCE = ROOT / "综述引言初稿_GBT7714 - 副本.docx"
OUTPUT = ROOT / "综述引言初稿_GBT7714_背景压缩重修版.docx"


def replace_paragraph(paragraph, text):
    """Replace paragraph text while retaining its paragraph formatting."""
    for run in list(paragraph.runs):
        run._element.getparent().remove(run._element)
    run = paragraph.add_run(text)
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.font.name = "Times New Roman"
    return run


doc = Document(SOURCE)
paras = doc.paragraphs

# Combine the three opening background paragraphs. Black-text claims and their
# citations are retained; red examples are summarized and linked to the same sources.
opening = (
    "半导体与集成电路技术构成了现代信息系统的物质基础，推动了计算、通信、探测与感知能力的提升。"
    "从信息处理与高速互连，到光电转换与环境感知，应用需求的发展对器件的性能、能耗、集成密度及功能复杂度提出了日益紧密的要求。"
    "产业规模也体现出这一领域的持续扩张：据半导体行业协会统计，2025年全球半导体销售额达到7917亿美元，较2024年增长25.6%[37]。"
    "近年来，三维电子—光子互连、片上光源、集成光子处理与雷达、红外成像及宽禁带半导体光子器件等进展，展示了半导体平台在计算、通信与感知系统中实现跨材料、跨功能集成的广阔前景[1-9]。"
    "这些实例表明，器件功能的拓展正使技术竞争从单一材料或单个器件性能，转向材料组合、界面质量、结构制造与系统集成能力的协同优化。"
    "在这一过程中，如何将具有不同物理特性和功能优势的材料制成紧凑、高效且可靠的器件系统，正成为先进集成电路技术的重要课题。"
    "异质集成（Heterogeneous Integration, HI）是实现这一目标的主流思路。"
    "通过在空间上组合不同材料、器件与功能层，异质集成能够利用各材料平台的互补优势，拓展单一材料体系的功能范围。"
    "二维半导体与硅工艺的结合、二维材料与三维单晶薄膜的范德华组装，以及具有高密度层间互连的垂直器件结构，体现了这一方向的持续发展[10-13]。"
    "半导体制造对象从相对独立的材料与平面结构，扩展为包含多种材料、多重界面和不同空间尺度的复杂体系。"
    "这种集成方式的演进也改变了精密制造的要求。异质结构中的不同材料具有各自的光学、热学与力学特性，针对局部区域施加的加工能量，可能通过热扩散、应力传递及界面作用影响相邻结构。"
    "后续工艺还必须兼顾已有器件与互连的热预算，保持材料界面及功能单元的完整性[14-16]。"
    "因此，制造过程需要兼顾几何精度、材料结构完整性与器件性能的协同优化。表面形貌良好或局部尺寸达标，尚不足以说明加工过程满足异质集成的要求[17-20]。"
    "如何在复杂空间结构中选择性地作用于目标区域，并控制其对周围材料和器件的影响，成为连接材料功能与集成系统性能的关键制造问题。"
)
replace_paragraph(paras[2], opening)

# Remove the now-merged second and third opening paragraphs.
for paragraph in (paras[4], paras[3]):
    paragraph._element.getparent().remove(paragraph._element)

# Remove red editorial placeholders and repair the sentence without defining cold processing.
paras = doc.paragraphs
laser = next(p for p in paras if p.text.startswith("自己定义冷加工"))
replace_paragraph(
    laser,
    "激光精密加工为解决上述问题提供了灵活的技术手段[21]。其重要特点是在空间（即光场）和时间（即能量）两个维度组织能量输入。"
    "聚焦条件、波前和扫描路径决定能量作用的位置与范围，脉宽、重复频率和脉冲串则影响能量输入的时间结构。"
    "光能进入材料后，经吸收转化为载流子激发和热量等响应，进而引发材料去除、结构改性或局部连接[22]。"
    "对于透明材料，以及在特定波长和强度下具有适当吸收机制的材料，能量还可集中于体内焦区，从而实现内部改性、隐形切割和三维直写[23-28]。"
    "这种非接触、可编程的能量投送方式，使激光加工可以适应不同形状和位置的局部加工任务，并为脆性材料加工、内部结构构筑及异质材料连接提供了传统表面加工难以实现的路径。"
    "已有研究展示了硅光子结构的激光写入、GaAs内部加工、透明固体的超隐形切割，以及通过脉冲串调节硅材料去除过程的不同可能性[23-25, 29, 30]。"
    "数字全息多焦点加工和晶圆尺度表面纳米结构制造，则展示了并行加工与扩大加工面积的路线[31, 32]。"
)

# Keep the three-factor framework while leaving the meaning of "cold processing"
# open for the authors' later decision.
challenge = next(p for p in doc.paragraphs if p.text.startswith("然而（however）"))
replace_paragraph(
    challenge,
    "然而，预设的入射光场并不直接对应材料内部的能量沉积分布，超短脉冲也不能等同于热影响的消失。"
    "高强度下的等离子体屏蔽和重复照射下的热积累，使得加工效率与热损伤之间出现竞争[26]；飞秒脉冲在预制硅微结构中诱导局域相爆炸的结果，也说明超短时间尺度的激发仍可伴随强烈热相变[33]。"
    "非线性传播、载流子激发、热积累及应力演化共同决定了最终的加工结果，使三维精度、损伤控制与制造效率之间形成相互制约的关系[23-28]。"
    "这意味着，面向三维异质集成的激光制造，需要将光场调控（光控）、能量输入及其時間演化（热控）与冷加工置于统一的分析框架中，明确不同调控手段的作用边界及其协同条件。"
)

# The word "時間" above is normalized to standard Chinese typography.
replace_paragraph(
    challenge,
    challenge.text.replace("時間", "时间")
)

# Remove red emphasis from retained review-context prose and clear any leftover
# red text across the document so the delivered draft is clean.
for paragraph in doc.paragraphs:
    for run in paragraph.runs:
        color = run.font.color.rgb if run.font.color and run.font.color.rgb else None
        if color and str(color).upper() in {"EE0000", "FF0000"}:
            run.font.color.rgb = RGBColor(0, 0, 0)

# Add the authoritative 2025 industry statistic as the first cited GB/T 7714 source.
refs_heading = next(i for i, p in enumerate(doc.paragraphs) if p.text.strip() == "参考文献")
ref_paragraphs = [p for p in doc.paragraphs[refs_heading + 1 :] if p.text.strip()]
if not any("Global annual semiconductor sales increase" in p.text for p in ref_paragraphs):
    first_ref = ref_paragraphs[0]
    new_p = doc.add_paragraph()
    if first_ref._p.pPr is not None:
        new_p._p.insert(0, deepcopy(first_ref._p.pPr))
    new_p.style = first_ref.style
    replace_paragraph(
        new_p,
        "[1]\tSEMICONDUCTOR INDUSTRY ASSOCIATION. Global annual semiconductor sales increase 25.6% to $791.7 billion in 2025[EB/OL]. (2026-02-06)[2026-11-25]. https://www.semiconductors.org/global-annual-semiconductor-sales-increase-25-6-to-791-7-billion-in-2025/.",
    )
    heading = next(p for p in doc.paragraphs if p.text.strip() == "参考文献")
    heading._p.addnext(new_p._p)

# The new source is cited first, so increment body citations and reference-list
# labels only. Bibliographic dates, volumes and page numbers remain untouched.
heading = next(p for p in doc.paragraphs if p.text.strip() == "参考文献")
heading_index = next(i for i, p in enumerate(doc.paragraphs) if p.text.strip() == "参考文献")
body_paragraphs = doc.paragraphs[:heading_index]
opening_paragraph = next(p for p in body_paragraphs if p.text.startswith("半导体与集成电路技术"))
opening_paragraph.runs[0].text = opening_paragraph.runs[0].text.replace("[37]", "[SIA]")

def shift_reference_numbers(match):
    return "[" + re.sub(r"\d+", lambda m: str(int(m.group(0)) + 1), match.group(1)) + "]"

for paragraph in body_paragraphs:
    for run in paragraph.runs:
        run.text = re.sub(r"\[(\d+(?:[-,]\s*\d+)*)\]", shift_reference_numbers, run.text)
opening_paragraph.runs[0].text = opening_paragraph.runs[0].text.replace("[SIA]", "[1]")

for paragraph in doc.paragraphs[heading_index + 1 :]:
    match = re.match(r"^(\[)(\d+)(\])", paragraph.text)
    if match and "Global annual semiconductor sales increase" not in paragraph.text:
        old_num = match.group(2)
        new_text = paragraph.text[: match.start(2)] + str(int(old_num) + 1) + paragraph.text[match.end(2) :]
        replace_paragraph(paragraph, new_text)

doc.save(OUTPUT)
print(OUTPUT)
