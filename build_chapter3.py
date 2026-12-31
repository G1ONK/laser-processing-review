from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import re

OUT = r"D:\综述-三要素\综述第三章_光控热控冷加工协同闭环.docx"

sections = [
    ("3.1 范式的定义与内涵：从输入控制到材料响应", [
        "面向三维异质集成的激光加工，不仅需要控制激光“照到哪里”，还需要控制能量“如何随时间输入”，并明确材料“应当发生什么响应”。据此，本文将光控、热控和冷加工分别置于空间域、时间/能量域和物质响应域加以讨论。三者并非同类的三个工艺参数：光控和热控主要描述能量输入的组织方式，冷加工则描述目标材料响应及其损伤边界。这里的“热控”也不局限于降低温升，而是指对脉冲持续时间、重复频率、脉冲间隔及能量累积等时间—能量过程进行调节。",
        "本文将“冷加工”作为一种操作性定义：通过激光空间光场与脉冲时序的协同设计，在局域电子与晶格达到热平衡之前，利用光激发载流子引发目标区域的键合状态或晶格稳定性变化，使其形成具有预定加工功能的局域结构重构，从而实现材料改性、去除或分离；同时，将目标区域之外的熔融与再凝固、热影响、亚表面损伤及器件功能退化限制在具体任务允许的范围内。这里的“冷”不表示零温升、无热应力或整个加工过程不存在热效应；它强调目标结构响应具有非平衡、非热驱动特征，并且非目标损伤受到约束。",
        "这一界定需要把“非热效应”“晶格重构”和“低损伤”区分开来。超短脉冲可先激发电子系统，随后能量再传递到晶格；载流子激发对键合和晶格势能面的改变，可能在晶格达到热平衡前引起结构失稳。早期理论研究预测，高密度电子—空穴激发能够软化半导体晶格振动并导致结构不稳定[3]；超快X射线衍射、飞秒时间分辨实验和飞秒电子衍射研究，分别在Ge、InSb和Si中观察或解析了快速结构无序化及其电子驱动特征[4-6]。后续对Si的实时密度泛函理论模拟进一步提出，局域动态不稳定性可参与光致非热熔化的成核[7]。这些研究共同说明，“非热”应依据能量传递与结构演化的时间关系及其物理机制判断，而不能仅凭脉宽短或热影响区小作出推断[1-2]。",
        "在4H-SiC中，已有研究使用实时含时密度泛函理论模拟分析载流子激发下的键长、电子态和晶格无序演化[8]；另一项研究结合截面形貌表征和实时含时密度泛函理论，报告了Si—C键断裂、非热熔化和内部改性层形成，并实现了晶圆分离[9]。这些结果为“非热结构响应可参与半导体激光加工”提供了直接对象证据，但须区分其证据类型：计算结果可支持机制解释，终态显微或光谱表征可证明结构发生变化，二者都不能自动等同于加工过程中的实时晶格观测。另有4H-SiC研究将非平衡双温模型、分子动力学与泵浦—探测实验结合，用于分析热烧蚀和非热烧蚀的能量区间[10]；其中“非热烧蚀”是针对材料去除机制的分类，不能与“非热效应晶格重构”直接画等号。",
        "“冷加工”在现有文献中的用法也尚未统一。2026年一项4H-SiC飞秒激光研究依据其模型和实验结果，将改性、冷加工和热主导加工划分为不同的能量窗口，并定量讨论热效应与非热效应对加工形貌的贡献[11]。但这些阈值受材料、波长、脉冲参数、聚焦条件和模型设定影响，不能推广为跨材料通用的冷加工标准。较早的4H-SiC研究也将飞秒激光加工称为具有“冷加工”特征，同时指出其模型中仍存在高温、飞溅和亚表面空洞等热相关现象[12]。因此，低热影响、非热烧蚀、非热晶格重构和本文所定义的冷加工应分别表述；只有当非热结构响应与目标加工功能之间存在可验证联系，且非目标损伤受到约束时，才适宜将工艺归入本文的“冷加工”范畴。",
    ]),
    ("3.2 耦合机理与闭环结构：光场—能量输入—材料响应", [
        "三要素协同的物理基础，是光场、能量沉积和材料状态之间的动态耦合。入射光场并不直接等同于材料内部的能量沉积分布：聚焦位置、波前、偏振、光斑形态及扫描轨迹决定能量在空间中的初始分布；材料的折射、吸收、非线性电离、载流子生成和等离子体形成，则会改变能量在材料内部的传播与沉积。因而，光控所面对的并非一个固定的“光斑位置”问题，而是一个随材料状态演化的时空能量投送问题。",
        "脉冲宽度、单脉冲能量、重复频率、脉冲间隔、脉冲簇结构及扫描重叠率，进一步决定能量输入的时间结构。电子激发、电子—晶格能量交换、热扩散、冲击或应力波、相变和裂纹扩展可能相继发生，也可能在不同尺度上重叠。高重复频率或脉冲簇可能增强能量累积，也可能同时改变等离子体屏蔽和后续脉冲的吸收条件[15-17]。因此，“热控”的目标不是一味削弱热效应，而是按任务控制非平衡载流子响应、热积累和应力演化之间的竞争关系。",
        "加工目标也不总是消除裂纹或残余应力。4H-SiC隐形切割研究显示，激光改性层的连续性、内部结构和缺陷生成会影响切割效果[13]；飞秒激光与选择性光电化学剥离相结合的研究则报告，激光形成的损伤层可出现非晶Si/C相分离，且该改性层可以成为后续选择性剥离的对象[14]。另一些SiC加工研究通过时空整形的组合脉冲、脉冲簇或局部热应力促进改性与裂纹扩展[15-16,18-20]。这些结果表明，局域相变、应力或裂纹可以是实现分离的工艺手段；是否构成“损伤”，需依据其位置、可控性及对最终器件功能的影响判断。",
        "据此，可将三要素的耦合关系概括为：空间光场决定能量作用区域及其初始分布，脉冲时序调节载流子激发与后续能量传递，材料结构和应力状态决定改性、去除或分离结果；而不断变化的材料状态又会反过来影响后续光的传播和吸收。对于多材料、多界面结构，还需考虑不同材料的吸收、热传导、热膨胀和力学响应差异，以及界面约束对局部温度场和应力场的影响。当前本清单中的直接证据以Si、SiC等单一材料体系为主，将这些机制扩展到复杂异质界面时，应视为需要独立验证的研究问题。",
        "在装备层面，这一关系可进一步组织为“设定目标—调节光场与脉冲—观测加工状态—更新参数”的闭环。在线观测可包括加工几何、反射或透射信号、等离子体发射、声学信号及表面形貌；模型再根据观测结果调整焦点、波前、脉冲能量、时序或扫描路径。飞秒激光脉冲簇研究已利用原位监测分析不同脉冲模式下的烧蚀响应[17]；非半导体材料上的激光体积去除研究则将OCT形貌测量、自适应路径规划和加工过程整合为闭环[21]。这些结果支持闭环控制在过程层面的可行性，但并未证明已经实现针对非热晶格状态的直接在线反馈。对于冷加工，仍需建立过程信号与局部晶格结构、损伤层及功能保持之间的可靠映射。",
    ]),
    ("3.3 多尺度建模支撑：从能量传递到宏观应力", [
        "冷加工涉及电子激发、原子尺度结构演化及宏观热—力响应，单一模型难以同时覆盖这些尺度。综述中的建模链条可概括为：载流子与能量沉积模型描述激光输入及电子—晶格能量交换，分子动力学分析原子结构和缺陷演化，有限元计算更大尺度的温度、应力和变形场。",
        "双温模型及其扩展形式，可用于描述电子系统与晶格之间的能量交换；在半导体中，还需根据材料和加工条件纳入载流子密度、多光子吸收和非平衡输运等因素。模型能够帮助估算不同脉冲条件下的能量沉积与温度演化，但仅凭温度变量本身，通常不足以证明某一晶格结构变化确由非热机制驱动[10,22]。分子动力学可进一步模拟键合变化、相变、空洞、缺陷和裂纹等原子尺度过程；其结果受势函数、初始结构、能量输入方式及模拟尺度限制。有限元模型适合分析三维温度和应力分布、界面约束及构件变形，却不直接解析原子键断裂或晶格重构。",
        "已有4H-SiC研究开始将这些层级衔接起来。Zhao等结合双温模型、Fokker–Planck方程、有限元与分子动力学模拟单脉冲烧蚀，并将模型结果与实验比较；其有限元计算与实验数据之间报告了小于29%的偏差[23]。另一项4H-SiC研究将Keldysh理论与双温、有限差分和有限元方法结合，并通过加工形貌表征对模型进行验证，同时提出依赖单脉冲能量的改性、冷加工和热主导窗口[11]。这些工作提供了多尺度建模的案例，但其误差、工艺窗口和模型适用范围均限于各自材料、参数及验证对象，不能直接视为跨材料的通用预测精度。",
        "在实际建模中，尺度之间的参数传递应明确对应关系：激光传播与吸收模型给出局部能量源项和载流子条件；这些量传递到双温或非平衡输运模型后，形成分子动力学所需的局域温度、能量或应力初始条件；原子尺度模型再将相变、缺陷或损伤信息反馈给宏观有限元模型，修正局部材料参数和力学边界。各层结果需分别通过泵浦—探测信号、反射率变化、时间分辨衍射、Raman、TEM、截面形貌、残余应力及分离强度等实验进行校核。未来的三要素闭环模型还需验证：模拟预测的结构状态是否可被原位观测，状态估计误差是否足以支持加工参数更新，以及模型在不同材料和界面条件下能否维持预测能力。",
    ]),
    ("3.4 范式优势与评价指标体系", [
        "三要素框架的潜在优势，是把加工精度、脉冲能量输入和目标材料响应放在同一评价体系中，减少只按焦斑尺寸、单脉冲能量或表面粗糙度评价工艺的局限。现有研究已分别展示时空整形脉冲对SiC内部改性和切片质量的影响、脉冲簇对热累积和屏蔽效应的调节，以及热辅助条件下受控裂纹对低切缝损耗加工的作用[15-16,20]。这说明联合调控具有调节工艺窗口的潜力，但不能据此直接断言完整的“光控—热控—冷加工”三要素协同已获得普遍验证。",
    ]),
]

metrics = [
    ("评价维度", "建议指标", "主要判定目的"),
    ("目标结构响应", "改性层深度与连续性、相组成、键合状态、晶格畸变或缺陷类型", "判断是否形成预定结构状态，而非仅发生无选择的损伤[8-9,13-14,19]"),
    ("几何与分离质量", "三维形貌误差、切缝宽度与材料损失、表面粗糙度、裂纹路径及分离强度", "判断局部响应是否转化为可重复的加工结果[13,15,18-20]"),
    ("非目标损伤", "热影响区、熔融/再凝固层、亚表面空洞或裂纹、残余应力、崩边", "判断低损伤边界是否满足具体任务要求[12-14,19-20]"),
    ("功能保持", "加工前后的电学、光学、介电或量子缺陷性能", "判断局部加工是否损害器件或功能材料的使用性能[25]"),
    ("制造能力", "加工速率、良率、重复性、工艺窗口宽度及长期稳定性", "判断实验室工艺是否具备制造转化条件[18,21]"),
]

sections[-1][1].extend([
    "建议在综述中采用以下评价框架：",
    "要证明三要素协同，需要将单要素、双要素和三要素方案置于可比条件下，并明确控制吸收能量、脉冲数量、扫描速度、焦斑尺寸、重复频率和初始温度等因素。若三要素方案仅以更高总能量、更长加工时间或更多扫描次数取得更好的结果，性能提升不能单独归因于协同效应。较严谨的做法是使用析因设计分别估计主效应和交互效应，同时报告加工质量、损伤与产能之间的权衡。评价指标还应与材料响应类型相匹配：以裂纹扩展实现晶圆分离的工艺，应将可控裂纹与非目标亚表面裂纹分开统计；以缺陷或色心形成实现功能调控的工艺，则应同时评价目标缺陷产率与晶格损伤[18,20,24-25]。",
    "综上，本章提出的三要素协同闭环应被视为一种组织已有机制与工艺证据、并提出可验证研究问题的分析框架。现有文献分别支持非热载流子驱动结构响应、时空能量调节、SiC局域改性与裂纹控制，以及加工过程反馈等环节；但针对复杂三维异质结构，将三要素置于同一对照体系、同时获得非热晶格响应证据、损伤指标和功能保持结果的研究仍有限。因此，后续工作应从可观测的局域结构响应出发，逐步建立输入参数、材料状态、加工质量与制造能力之间可追溯、可比较的关联。",
])

refs = [
"PHILLIPS K C, GANDHI H H, MAZUR E, et al. Ultrafast laser processing of materials: a review[J]. Advances in Optics and Photonics, 2015, 7(4): 684-712. DOI:10.1364/AOP.7.000684.",
"SUNDARAM S K, MAZUR E. Inducing and probing non-thermal transitions in semiconductors using femtosecond laser pulses[J]. Nature Materials, 2002, 1(4): 217-224. DOI:10.1038/nmat767.",
"STAMPFLI P, BENNEMANN K H. Theory for the instability of the diamond structure of Si, Ge, and C induced by a dense electron-hole plasma[J]. Physical Review B, 1990, 42(11): 7163-7173. DOI:10.1103/PhysRevB.42.7163.",
"SIDERS C W, CAVALLERI A, SOKOLOWSKI-TINTEN K, et al. Detection of nonthermal melting by ultrafast X-ray diffraction[J]. Science, 1999, 286(5443): 1340-1342. DOI:10.1126/science.286.5443.1340.",
"ROUSSE A, RISCHEL C, FOURMAUX S, et al. Non-thermal melting in semiconductors measured at femtosecond resolution[J]. Nature, 2001, 410(6824): 65-68. DOI:10.1038/35065045.",
"HARB M, ERNSTORFER R, HEBEISEN C T, et al. Electronically driven structure changes of Si captured by femtosecond electron diffraction[J]. Physical Review Letters, 2008, 100(15): 155504. DOI:10.1103/PhysRevLett.100.155504.",
"LIU W H, LUO J W, LI S S, et al. The seeds and homogeneous nucleation of photoinduced nonthermal melting in semiconductors due to self-amplified local dynamic instability[J]. Science Advances, 2022, 8(27): eabn4430. DOI:10.1126/sciadv.abn4430.",
"YANG S, LAN Y, LI G, et al. Study of photoinduced nonthermal melting of 4H-SiC under femtosecond pulse laser irradiation based on time-dependent density functional theory simulations[J]. Journal of Applied Physics, 2024, 136(24): 245701. DOI:10.1063/5.0221305.",
"ZHANG Q Q, YUE Y F, ZENG Z L, et al. Internal nonthermal melting of 4H-SiC induced by femtosecond laser pulses[J]. ACS Applied Electronic Materials, 2025, 7(14): 6402-6410. DOI:10.1021/acsaelm.5c00608.",
"HAN C N, HAN L W, DONG S H, et al. Femtosecond laser ablation mechanism of 4H-SiC by two-temperature model, molecular dynamic simulations, and pump-probe experiments[J]. Journal of Applied Physics, 2025, 138(24): 243102. DOI:10.1063/5.0300926.",
"ZHENG R S, WANG M D, LIU Y, et al. Novel coupling model with experimental validation for realistic femtosecond laser processing of 4H-SiC[J]. Optics & Laser Technology, 2026, 204: 116521. DOI:10.1016/j.optlastec.2026.116521.",
"HUANG Y H, ZHOU Y Q, LI J M, ZHU F L. Femtosecond laser surface modification of 4H-SiC improves machinability[J]. Applied Surface Science, 2023, 615: 156436. DOI:10.1016/j.apsusc.2023.156436.",
"WANG L F, ZHANG C, LIU F, et al. Ultrafast pulsed laser stealth dicing of 4H-SiC wafer: structure evolution and defect generation[J]. Journal of Manufacturing Processes, 2022, 81: 562-570. DOI:10.1016/j.jmapro.2022.06.064.",
"GENG W H, SHAO Q Q, PEI Y, et al. Slicing of 4H-SiC wafers combining ultrafast laser irradiation and bandgap-selective photo-electrochemical exfoliation[J]. Advanced Materials Interfaces, 2023, 10(21): 2300200. DOI:10.1002/admi.202300200.",
"DU J B, ZHAO S S, LU X Y, et al. Towards finer 4H-SiC slicing: a spatiotemporally tailored combined pulse[J]. Optics Letters, 2025, 50(20): 6305. DOI:10.1364/OL.575499.",
"LI G X, ZHU Q J, FAN R G, et al. Synergistic mechanism of thermal accumulation and shielding effects in burst-mode femtosecond laser ablation of SiC[J]. Optics & Laser Technology, 2026, 198: 114917. DOI:10.1016/j.optlastec.2026.114917.",
"YANG H F, FENG Y B, SHEN H. Study on mechanism of biburst mode in femtosecond laser ablation through in-situ monitoring[J]. Optics & Laser Technology, 2024, 175: 110836. DOI:10.1016/j.optlastec.2024.110836.",
"QING Z L, LIU B, LUO Y E, et al. High-quality laser slicing of single-crystal semiconductors guided by energy-dependent phase transition and crack propagation: a 4H-SiC case study[J]. International Journal of Machine Tools and Manufacture, 2026, 215: 104365. DOI:10.1016/j.ijmachtools.2026.104365.",
"XIE X Z, LIU T, LV K J, et al. The internal modified layer structure of silicon carbide induced by ultrafast laser and its application in stealth dicing[J]. Precision Engineering, 2024, 88: 895-904. DOI:10.1016/j.precisioneng.2024.05.006.",
"LIU X F, HONG M H. Heat-assisted pulsed laser processing induced nano-cracks for low kerf-loss and high-surface quality SiC wafer slicing[J]. Optics & Laser Technology, 2025, 189: 113040. DOI:10.1016/j.optlastec.2025.113040.",
"BUSER M, MENOLD T, MICHALOWSKI A. Closed-loop laser volume ablation with adaptive scan paths[J]. Lasers in Manufacturing and Materials Processing, 2024, 11(3): 649-660. DOI:10.1007/s40516-024-00264-7.",
"RETHFELD B, IVANOV D S, GARCIA M E, et al. Modelling ultrafast laser ablation[J]. Journal of Physics D: Applied Physics, 2017, 50(19): 193001. DOI:10.1088/1361-6463/50/19/193001.",
"ZHAO J G, HAN X, DONG F, LIU S. Innovative multiscale simulation with experimental validation of ultrafast laser processing in silicon carbide (4H-SiC)[J]. Journal of Manufacturing Processes, 2025, 137: 252-262. DOI:10.1016/j.jmapro.2025.02.002.",
"YUE J Y, GAO J L, QIU J Q, et al. Internal modification of 4H-SiC for controlled cleavage induced by ultrafast laser: effects of pulse width, pulse energy, and repetition frequency[J]. Materials Science in Semiconductor Processing, 2026, 214: 110935. DOI:10.1016/j.mssp.2026.110935.",
"LIU X H, LUO J X, YE J D, et al. Color centers and crystal structural transformations induced by femtosecond laser writing in 4H-SiC[J]. Journal of Applied Physics, 2025, 137(12): 123101. DOI:10.1063/5.0256732.",
]

def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), fill)
    tc_pr.append(shd)

def renumber_citations(text):
    def replace(match):
        nums = []
        for chunk in match.group(1).split(','):
            if '-' in chunk:
                start, end = map(int, chunk.split('-'))
                nums.extend(range(start, end + 1))
            else:
                nums.append(int(chunk))
        mapped = []
        for old in nums:
            if old not in citation_map:
                citation_map[old] = len(citation_map) + 1
            mapped.append(citation_map[old])
        mapped = sorted(set(mapped))
        result = []
        i = 0
        while i < len(mapped):
            j = i
            while j + 1 < len(mapped) and mapped[j+1] == mapped[j]+1:
                j += 1
            if j - i >= 2:
                result.append(f'{mapped[i]}-{mapped[j]}')
            else:
                result.extend(str(x) for x in mapped[i:j+1])
            i = j + 1
        return '[' + ','.join(result) + ']'
    return re.sub(r'\[([0-9]+(?:[-,][0-9]+)*)\]', replace, text)

citation_map = {}

def set_cell_margins(cell, top=100, start=110, bottom=100, end=110):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in('w:tcMar')
    if tc_mar is None:
        tc_mar = OxmlElement('w:tcMar')
        tc_pr.append(tc_mar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tc_mar.find(qn(f'w:{m}'))
        if node is None:
            node = OxmlElement(f'w:{m}')
            tc_mar.append(node)
        node.set(qn('w:w'), str(v))
        node.set(qn('w:type'), 'dxa')

def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement('w:tblHeader')
    tbl_header.set(qn('w:val'), 'true')
    tr_pr.append(tbl_header)

def remove_paragraph_borders(paragraph_properties):
    if paragraph_properties is None:
        return
    borders = paragraph_properties.find(qn('w:pBdr'))
    if borders is not None:
        paragraph_properties.remove(borders)

def set_run_font(run, name='宋体', size=11, bold=None, color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn('w:eastAsia'), name)
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if color:
        run.font.color.rgb = RGBColor.from_string(color)

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(2.35), Cm(2.25)
sec.left_margin, sec.right_margin = Cm(2.7), Cm(2.5)
sec.header_distance, sec.footer_distance = Cm(1.1), Cm(1.1)

styles = doc.styles
normal = styles['Normal']
normal.font.name = '宋体'; normal._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
normal.font.size = Pt(11)
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.space_after = Pt(5)
normal.paragraph_format.first_line_indent = Cm(0.74)
for stylename, size, color in [('Title', 18, '000000'), ('Heading 1', 15, '000000'), ('Heading 2', 12, '000000')]:
    st = styles[stylename]
    st.font.name = '黑体'; st._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    st.font.size = Pt(size); st.font.bold = True; st.font.color.rgb = RGBColor.from_string(color)
    st.paragraph_format.keep_with_next = True
    st.paragraph_format.space_before = Pt(12 if stylename != 'Title' else 0)
    st.paragraph_format.space_after = Pt(6)
    if stylename == 'Title':
        remove_paragraph_borders(st._element.pPr)

title = doc.add_paragraph(style='Title')
remove_paragraph_borders(title._p.get_or_add_pPr())
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_after = Pt(15)
r = title.add_run('第3章 新范式：光控—热控—冷加工三要素协同闭环')
set_run_font(r, '黑体', 18, True, '000000')

for heading, paras in sections:
    hp = doc.add_paragraph(style='Heading 1')
    hp.paragraph_format.keep_with_next = True
    run = hp.add_run(heading)
    set_run_font(run, '黑体', 15, True, '000000')
    for text in paras:
        p = doc.add_paragraph(style='Normal')
        p.paragraph_format.widow_control = True
        if text == '建议在综述中采用以下评价框架：':
            p.paragraph_format.keep_with_next = True
        p.add_run(renumber_citations(text))
        if text.startswith('本文将“冷加工”'):
            # Bold the operational-definition lead-in without changing its wording.
            p.runs[0].bold = False
            prefix = '本文将“冷加工”作为一种操作性定义：'
            full = p.text
            p.clear()
            lead = p.add_run(prefix); lead.bold = True
            p.add_run(full[len(prefix):])
        if text == '建议在综述中采用以下评价框架：':
            table = doc.add_table(rows=1, cols=3)
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.autofit = False
            borders = OxmlElement('w:tblBorders')
            for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
                border = OxmlElement(f'w:{edge}')
                border.set(qn('w:val'), 'single')
                border.set(qn('w:sz'), '4')
                border.set(qn('w:color'), 'D9D9D9')
                borders.append(border)
            table._tbl.tblPr.append(borders)
            widths = [Cm(3.1), Cm(7.2), Cm(5.0)]
            for row_i, rowdata in enumerate(metrics):
                row = table.rows[0] if row_i == 0 else table.add_row()
                for ci, val in enumerate(rowdata):
                    cell = row.cells[ci]
                    cell.width = widths[ci]
                    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                    set_cell_margins(cell)
                    cp = cell.paragraphs[0]
                    cp.paragraph_format.first_line_indent = Cm(0)
                    cp.paragraph_format.line_spacing = 1.15
                    cp.paragraph_format.space_after = Pt(0)
                    if row_i == 0:
                        set_cell_shading(cell, '18324A')
                    elif row_i % 2 == 0:
                        set_cell_shading(cell, 'EEF3F6')
                    crun = cp.add_run(renumber_citations(val))
                    set_run_font(crun, '宋体', 9.5 if row_i else 10, row_i == 0, 'FFFFFF' if row_i == 0 else None)
                if row_i == 0:
                    set_repeat_table_header(row)

heading = doc.add_paragraph(style='Heading 1')
heading.paragraph_format.keep_with_next = True
rr = heading.add_run('参考文献')
set_run_font(rr, '黑体', 15, True, '000000')
for old, i in citation_map.items():
    reference = refs[old-1]
    p = doc.add_paragraph(style='Normal')
    p.paragraph_format.first_line_indent = Cm(-0.78)
    p.paragraph_format.left_indent = Cm(0.78)
    p.paragraph_format.line_spacing = 1.1
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.widow_control = True
    run = p.add_run(f'[{i}] {reference}')
    set_run_font(run, '宋体', 9.5)

# Running header and page number field.
header = sec.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
header.paragraph_format.space_after = Pt(0)
r = header.add_run('综述第三章  |  光控—热控—冷加工')
set_run_font(r, '宋体', 8.5, False, '6B7780')
footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
footer.paragraph_format.space_before = Pt(0)
run = footer.add_run('— '); set_run_font(run, '宋体', 9, False, '6B7780')
field = OxmlElement('w:fldSimple'); field.set(qn('w:instr'), 'PAGE')
footer._p.append(field)
run = footer.add_run(' —'); set_run_font(run, '宋体', 9, False, '6B7780')

doc.core_properties.title = '第3章 新范式：光控—热控—冷加工三要素协同闭环'
doc.core_properties.subject = '面向半导体三维异质集成激光制造的综述章节草稿'
doc.core_properties.keywords = '光控; 热控; 冷加工; 非热晶格重构; 半导体异质集成'
doc.save(OUT)
print(OUT)
