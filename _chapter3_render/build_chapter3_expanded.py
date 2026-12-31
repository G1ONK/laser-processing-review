from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import re

OUT = r"D:\综述-三要素\第三章_激光加工三要素控制逻辑_扩展重写版.docx"

# References are keyed by stable IDs; in-text citations are numbered by first appearance.
refs = {
    "PHILLIPS": "PHILLIPS K C, GANDHI H H, MAZUR E, et al. Ultrafast laser processing of materials: a review[J]. Advances in Optics and Photonics, 2015, 7(4): 684-712. DOI:10.1364/AOP.7.000684.",
    "GAMALY": "GAMALY E G. The physics of ultra-short laser interaction with solids at non-relativistic intensities[J]. Physics Reports, 2011, 508(4-5): 183-337. DOI:10.1016/j.physrep.2011.07.002.",
    "LIN": "LIN Z Y, HONG M H. Femtosecond laser precision engineering: from micron, submicron, to nanoscale[J]. Ultrafast Science, 2021, 2021: 9783514. DOI:10.34133/2021/9783514.",
    "JIANG": "JIANG L, WANG A D, LI B, et al. Electrons dynamics control by shaping femtosecond laser pulses in micro/nanofabrication: modeling, method, measurement and application[J]. Light: Science & Applications, 2018, 7: 17134. DOI:10.1038/lsa.2017.134.",
    "SUNDARAM": "SUNDARAM S K, MAZUR E. Inducing and probing non-thermal transitions in semiconductors using femtosecond laser pulses[J]. Nature Materials, 2002, 1(4): 217-224. DOI:10.1038/nmat767.",
    "STAMPFLI": "STAMPFLI P, BENNEMANN K H. Theory for the instability of the diamond structure of Si, Ge, and C induced by a dense electron-hole plasma[J]. Physical Review B, 1990, 42(11): 7163-7173. DOI:10.1103/PhysRevB.42.7163.",
    "SIDERS": "SIDERS C W, CAVALLERI A, SOKOLOWSKI-TINTEN K, et al. Detection of nonthermal melting by ultrafast X-ray diffraction[J]. Science, 1999, 286(5443): 1340-1342. DOI:10.1126/science.286.5443.1340.",
    "ROUSSE": "ROUSSE A, RISCHEL C, FOURMAUX S, et al. Non-thermal melting in semiconductors measured at femtosecond resolution[J]. Nature, 2001, 410(6824): 65-68. DOI:10.1038/35065045.",
    "HARB": "HARB M, ERNSTORFER R, HEBEISEN C T, et al. Electronically driven structure changes of Si captured by femtosecond electron diffraction[J]. Physical Review Letters, 2008, 100(15): 155504. DOI:10.1103/PhysRevLett.100.155504.",
    "LIU22": "LIU W H, LUO J W, LI S S, et al. The seeds and homogeneous nucleation of photoinduced nonthermal melting in semiconductors due to self-amplified local dynamic instability[J]. Science Advances, 2022, 8(27): eabn4430. DOI:10.1126/sciadv.abn4430.",
    "BROWN": "BROWN S B, GLEASON A E, GALTIER E, et al. Direct imaging of ultrafast lattice dynamics[J]. Science Advances, 2019, 5(3): eaau8044. DOI:10.1126/sciadv.aau8044.",
    "ZIJLSTRA": "ZIJLSTRA E S, KALITSOV A, ZIER T, et al. Squeezed thermal phonons precurse nonthermal melting of silicon as a function of fluence[J]. Physical Review X, 2013, 3(1): 011005. DOI:10.1103/PhysRevX.3.011005.",
    "MEDVEDEV": "MEDVEDEV N, JESCHKE H O, ZIAJA B. Nonthermal phase transitions in semiconductors induced by a femtosecond extreme ultraviolet laser pulse[J]. New Journal of Physics, 2013, 15(1): 015016. DOI:10.1088/1367-2630/15/1/015016.",
    "LIAN": "LIAN C, ZHANG S B, MENG S. Ab initio evidence for nonthermal characteristics in ultrafast laser melting[J]. Physical Review B, 2016, 94(18): 184310. DOI:10.1103/PhysRevB.94.184310.",
    "YANG_SIC": "YANG S, LAN Y, LI G, et al. Study of photoinduced nonthermal melting of 4H-SiC under femtosecond pulse laser irradiation based on time-dependent density functional theory simulations[J]. Journal of Applied Physics, 2024, 136(24): 245701. DOI:10.1063/5.0221305.",
    "ZHANG_NT": "ZHANG Q Q, YUE Y F, ZENG Z L, et al. Internal nonthermal melting of 4H-SiC induced by femtosecond laser pulses[J]. ACS Applied Electronic Materials, 2025, 7(14): 6402-6410. DOI:10.1021/acsaelm.5c00608.",
    "HAN": "HAN C N, HAN L W, DONG S H, et al. Femtosecond laser ablation mechanism of 4H-SiC by two-temperature model, molecular dynamic simulations, and pump-probe experiments[J]. Journal of Applied Physics, 2025, 138(24): 243102. DOI:10.1063/5.0300926.",
    "HUANG": "HUANG Y H, ZHOU Y Q, LI J M, et al. Femtosecond laser surface modification of 4H-SiC improves machinability[J]. Applied Surface Science, 2023, 615: 156436. DOI:10.1016/j.apsusc.2023.156436.",
    "WANG_STEALTH": "WANG L F, ZHANG C, LIU F, et al. Ultrafast pulsed laser stealth dicing of 4H-SiC wafer: structure evolution and defect generation[J]. Journal of Manufacturing Processes, 2022, 81: 562-570. DOI:10.1016/j.jmapro.2022.06.064.",
    "XIE_LAYER": "XIE X Z, LIU T, LV K J, et al. The internal modified layer structure of silicon carbide induced by ultrafast laser and its application in stealth dicing[J]. Precision Engineering, 2024, 88: 895-904. DOI:10.1016/j.precisioneng.2024.05.006.",
    "GENG": "GENG W H, SHAO Q Q, PEI Y, et al. Slicing of 4H-SiC wafers combining ultrafast laser irradiation and bandgap-selective photo-electrochemical exfoliation[J]. Advanced Materials Interfaces, 2023, 10(21): 2300200. DOI:10.1002/admi.202300200.",
    "GAUDIUSO": "GAUDIUSO C, TEREKHIN P N, VOLPE A, et al. Laser ablation of silicon with THz bursts of femtosecond pulses[J]. Scientific Reports, 2021, 11: 13321. DOI:10.1038/s41598-021-92645-7.",
    "YANG_BURST": "YANG H F, FENG Y B, SHEN H. Study on mechanism of biburst mode in femtosecond laser ablation through in-situ monitoring[J]. Optics & Laser Technology, 2024, 175: 110836. DOI:10.1016/j.optlastec.2024.110836.",
    "LI_BURST": "LI G X, ZHU Q J, FAN R G, et al. Synergistic mechanism of thermal accumulation and shielding effects in burst-mode femtosecond laser ablation of SiC[J]. Optics & Laser Technology, 2026, 198: 114917. DOI:10.1016/j.optlastec.2026.114917.",
    "DU": "DU J B, ZHAO S S, LU X Y, et al. Towards finer 4H-SiC slicing: a spatiotemporally tailored combined pulse[J]. Optics Letters, 2025, 50(20): 6305. DOI:10.1364/OL.575499.",
    "XIE_DUAL": "XIE X Z, XIONG H, LV K J, et al. Low-damage precision slicing of SiC by simultaneous dual-beam laser-driven crack expansion of silicon carbide[J]. Optics & Laser Technology, 2025, 192: 113960. DOI:10.1016/j.optlastec.2025.113960.",
    "LIU_HEAT": "LIU X F, HONG M H. Heat-assisted pulsed laser processing induced nano-cracks for low kerf-loss and high-surface quality SiC wafer slicing[J]. Optics & Laser Technology, 2025, 189: 113040. DOI:10.1016/j.optlastec.2025.113040.",
    "QING": "QING Z L, LIU B, LUO Y E, et al. High-quality laser slicing of single-crystal semiconductors guided by energy-dependent phase transition and crack propagation: a 4H-SiC case study[J]. International Journal of Machine Tools and Manufacture, 2026, 215: 104365. DOI:10.1016/j.ijmachtools.2026.104365.",
    "WANG_NC": "WANG A, DAS A, FEDOROV V Y, et al. In-chip critical plasma seeds for laser writing of reconfigurable silicon photonics systems[J]. Nature Communications, 2025, 16: 6733. DOI:10.1038/s41467-025-61983-9.",
    "BUSER": "BUSER M, MENOLD T, MICHALOWSKI A. Closed-loop laser volume ablation with adaptive scan paths[J]. Lasers in Manufacturing and Materials Processing, 2024, 11(3): 649-660. DOI:10.1007/s40516-024-00264-7.",
    "RETHFELD": "RETHFELD B, IVANOV D S, GARCIA M E, et al. Modelling ultrafast laser ablation[J]. Journal of Physics D: Applied Physics, 2017, 50(19): 193001. DOI:10.1088/1361-6463/50/19/193001.",
    "MILO": "MILOSHEVSKY G. Ultrafast laser matter interactions: modeling approaches, challenges, and prospects[J]. Modelling and Simulation in Materials Science and Engineering, 2022, 30(8): 083001. DOI:10.1088/1361-651X/ac8abc.",
    "LIU_MD": "LIU H, XIE W, DING Y, et al. Review of molecular dynamics simulations in laser-based micro/nano-fabrication[J]. Nanoscale, 2024, 16(46): 21189-21215. DOI:10.1039/D4NR03305A.",
    "ZHAO": "ZHAO J G, HAN X, DONG F, et al. Innovative multiscale simulation with experimental validation of ultrafast laser processing in silicon carbide (4H-SiC)[J]. Journal of Manufacturing Processes, 2025, 137: 252-262. DOI:10.1016/j.jmapro.2025.02.002.",
    "ZHENG": "ZHENG R S, WANG M D, LIU Y, et al. Novel coupling model with experimental validation for realistic femtosecond laser processing of 4H-SiC[J]. Optics & Laser Technology, 2026, 204: 116521. DOI:10.1016/j.optlastec.2026.116521.",
    "YUE": "YUE J Y, GAO J L, QIU J Q, et al. Internal modification of 4H-SiC for controlled cleavage induced by ultrafast laser: effects of pulse width, pulse energy, and repetition frequency[J]. Materials Science in Semiconductor Processing, 2026, 214: 110935. DOI:10.1016/j.mssp.2026.110935.",
    "LIU_COLOR": "LIU X H, LUO J X, YE J D, et al. Color centers and crystal structural transformations induced by femtosecond laser writing in 4H-SiC[J]. Journal of Applied Physics, 2025, 137(12): 123101. DOI:10.1063/5.0256732.",
    "SOKO1998": "SOKOLOWSKI-TINTEN K, BIALKOWSKI J, CAVALLERI A, et al. Transient states of matter during short-pulse laser ablation[J]. Physical Review Letters, 1998, 81(2): 224-227. DOI:10.1103/PhysRevLett.81.224.",
    "SOKO2001": "SOKOLOWSKI-TINTEN K, BLOME C, DIETRICH C, et al. Femtosecond X-ray measurement of ultrafast melting and large acoustic transients[J]. Physical Review Letters, 2001, 87(22): 225701. DOI:10.1103/PhysRevLett.87.225701.",
    "WANG_XU": "WANG Y, XU X. Molecular dynamics studies of ultrafast laser-induced nonthermal melting[J]. Applied Physics A, 2013, 110: 617-621. DOI:10.1007/s00339-012-7139-4.",
    "YANG_XU": "YANG C J, WANG Y G, XU X F. Molecular dynamics studies of ultrafast laser-induced phase and structural change in crystalline silicon[J]. International Journal of Heat and Mass Transfer, 2012, 55: 6060-6066. DOI:10.1016/j.ijheatmasstransfer.2012.06.018.",
}

sections = [
    ("3.1 从激光能量投送到材料响应控制", [
        "激光加工之所以适用于精密制造，在于光能可被聚焦、整形并按预定路径投送到材料表面或内部。与刀具接触式去除相比，这种非接触能量输入能够在较小区域内触发材料去除、相变、缺陷生成或局部连接；超快激光又将能量输入压缩到极短时间尺度，使加工过程可以跨越从宏观形貌到微纳结构的多个尺度。对半导体制造而言，真正的难点不只是把光斑做小，而是让局域结构变化与器件功能、后续工艺及异质界面可靠性相容。",
        "常规激光加工可以先用两个相互关联的问题来理解：能量在空间中落在哪里，以及能量随时间如何输入。聚焦位置、光斑形态、波前和扫描路径主要组织空间分布；脉宽、单脉冲能量、重复频率、脉冲间隔和脉冲簇则组织时间结构。二者共同决定初始能量沉积，但材料的吸收、载流子生成、温升与应力响应会继续改变后续光传播和能量耦合，因此，输入参数并不能单独决定最终结构。超短脉冲加工尤其需要同时考虑瞬态电子激发和其后的能量弛豫。[[PHILLIPS,GAMALY,LIN,JIANG]]",
        "本章据此把加工逻辑分成三个层次：光控回答“能量作用在哪里”，热控回答“能量以怎样的时间节奏进入并演化”，冷加工则规定“材料应形成什么目标结构，以及非目标损伤必须被限制到什么范围”。后者不是第三个独立的旋钮，而是由前两类输入共同实现的材料响应目标。这个区分使常规激光加工的基础调控与本文所说的冷加工目标能够衔接，也避免把短脉宽、低温升或小热影响区直接等同于非热晶格重构。",
    ]),
    ("3.2 光控：组织空间能量沉积", [
        "光控的基本任务，是把光场的空间分布转化为符合加工目标的能量沉积分布。传统聚焦系统主要通过数值孔径、焦点位置、光斑尺寸和扫描轨迹调节作用区域；在更复杂的任务中，还可利用衍射光学元件、空间光调制器和波前校正改变光束横向强度、相位、偏振或焦深，使能量从单一高斯焦点扩展为线形、环形、多焦点或其他定制分布。不同的场形对应不同的加工任务：局部高能密度有利于去除或缺陷写入，延展焦深可提高内部加工容差，多焦点或线形焦场则有机会提升加工覆盖率。[[PHILLIPS,LIN,JIANG]]",
        "对透明或半透明材料的内部加工，焦点并非只由入射光学系统决定。材料折射率、界面折射、像差和非线性传播会改变焦区形态；当光强足够高时，多光子吸收、雪崩电离和自由载流子等离子体又会重塑后续脉冲的传播与吸收。因此，光控不应只报告入射光束的设计形状，还要考察目标深度处实际形成的焦场、改性体积与空间误差。硅内部激光写入研究通过预电离脉冲形成等离子体种子，再与写入脉冲同步，改善了高强度红外光在芯片中的局域能量沉积控制，并获得约1 μm量级的各向同性改性；这一案例说明，三维内部能量投送有时需要以材料内的瞬态光学状态为控制对象。该工作展示的是局域改性控制，不应被直接解释为非热晶格重构。[[WANG_NC,JIANG]]",
        "光场控制也存在清晰边界。对于均匀表面、浅层去除和固定几何，稳定聚焦配合扫描路径通常足以定义加工位置，继续增加动态波前自由度未必带来实际收益。相反，当焦点位于厚基片深处、光路跨越不同折射率层，或内部加工结果受自聚焦和等离子体屏蔽影响时，静态焦点设定容易偏离实际沉积位置，需要波前补偿、焦点随动或与脉冲时序共同调整。由此，光控的评价重点不应停留在光学系统输出，而应延伸到材料内的能量沉积位置、尺寸、重复性及由其形成的结构结果。[[WANG_NC,DU]]",
    ]),
    ("3.3 热控：组织时间能量输入", [
        "热控在本章中指对激光能量输入的时间结构及其后续热—力演化进行调节，并非简单地把温度降到最低。单脉冲能量与脉宽影响瞬时激发和能量密度；重复频率、脉冲间隔、脉冲簇结构和扫描重叠决定相邻脉冲是否在材料充分弛豫前再次作用。随着这些时间参数改变，电子激发、电子—晶格能量交换、热扩散、等离子体屏蔽、应力波和裂纹扩展的相对顺序与强弱也会改变。对于超快激光，脉冲虽然极短，吸收的能量仍可能在脉冲结束后继续传递到晶格，并在连续扫描或高重复频率下累积。[[SUNDARAM,RETHFELD,JIANG,SOKO1998,SOKO2001]]",
        "脉冲簇展示了时间调制的双重作用：合适的脉冲间隔可以利用前序脉冲生成的载流子或改性区，提高后续脉冲的耦合；过短间隔也可能增强热积累、等离子体屏蔽或吸收条件变化，使单纯增加脉冲数并不保证加工效率上升。硅中的太赫兹脉冲簇实验显示，脉冲簇总体上可降低材料热负荷，但烧蚀速率通常随簇内脉冲数增加而下降，只有特定参数窗口出现相对更高的去除率。SiC脉冲簇研究进一步把热累积与屏蔽效应作为竞争过程分析；原位监测工作也表明，脉冲时序可以与瞬态烧蚀响应相联系。由此可见，热控是在不同目标之间选择时间窗口，而不是一味增加或减少总能量。[[GAUDIUSO,LI_BURST,YANG_BURST]]",
        "脉宽常被当作加工热影响的简化代理，但它不能独立代表材料经历的温度历程或结构机制。短脉冲能够压缩能量输入，减小脉冲作用期间的热扩散距离；但激发后的载流子弛豫、相变、应力释放和多脉冲累积仍可能形成热影响区、残余应力或亚表面裂纹。因此，同一材料上脉宽变化的效果需要与脉冲能量、重复频率、扫描重叠和焦场分布一起报告。对可控分离而言，受控应力和裂纹还可能是加工机制的一部分，是否属于损伤取决于它们是否沿预定路径发展并满足后续器件要求。[[PHILLIPS,GAMALY,SOKO2001,WANG_STEALTH,YUE]]",
        "在吸收稳定、加工深度浅且目标仅为表面去除的场景中，脉冲宽度或重复频率的单因素优化往往能有效拓宽工艺窗口。若材料内部存在强非线性吸收、表层与内部改性需求不同，或加工质量依赖应力波和裂纹路径，则需要把时间参数与焦场位置、光斑形状及扫描路线配对设计。热控的输出因此不只是峰值功率或平均功率，而是材料在每次脉冲及脉冲序列后所经历的载流子、温度和应力状态。[[JIANG,GAUDIUSO,DU]]",
    ]),
    ("3.4 冷加工：把目标转向非热结构响应", [
        "本文将“冷加工”作为面向非热效应晶格重构的操作性概念：通过光场空间分布与脉冲时间结构的协同设计，在电子激发改变局域键合或晶格稳定性的非平衡阶段，诱导目标区域形成具有预定加工功能的结构变化，并将目标区域之外的熔融与再凝固、热影响、亚表面缺陷及器件功能退化限制在具体任务允许的范围内。这里的“冷”不表示零温升、无热应力或加工过程不存在热效应；它强调目标结构响应具有非平衡、非热驱动特征，同时非目标损伤受到约束。该术语在不同加工文献中的使用并不统一，因此在本文中应始终按上述边界理解。",
        "这一边界建立在半导体超快激发研究所揭示的能量传递顺序之上。高密度光生电子—空穴激发可改变晶格势能面并诱发结构不稳定；时间分辨X射线衍射和飞秒电子衍射在Ge、Si等体系中观察到电子驱动的快速结构变化；后续理论和模拟工作则分析了动态不稳定性、声子软化以及非热熔化的成核过程。此类研究提供了判定非热结构响应的物理依据，但非热熔化本身并不等同于有益的晶格重构：它可能产生无序或非晶区域，最终是否适合加工目标仍需依靠结构、几何和功能证据判断。[[STAMPFLI,SIDERS,ROUSSE,HARB,LIU22,BROWN,ZIJLSTRA,MEDVEDEV,LIAN,SUNDARAM]]",
        "在4H-SiC中，时间依赖密度泛函理论模拟研究了载流子激发后键长、电子态与晶格无序的演化；另有研究报告飞秒激光诱导的内部非热熔化及其改性结构，并通过非平衡双温模型、分子动力学与泵浦—探测实验分析不同能量输入下的热与非热烧蚀。它们把非热结构响应从一般半导体机制推进到具体宽禁带材料，但不同论文所说的“非热熔化”“非热烧蚀”和“冷加工”并非同义词：前两者通常指向特定的相变或材料去除机制，本文的冷加工则还要求该结构响应与目标加工功能相联系，并给出非目标损伤边界。终态TEM、Raman或截面结构能够证明材料发生了变化，却不能单独证明变化发生于热平衡之前；机制判断仍需要时间分辨证据或经实验校核的非平衡模型。[[YANG_SIC,ZHANG_NT,HAN,WANG_STEALTH,XIE_LAYER,GENG]]",
        "因此，冷加工的证据至少应分成三个相互补充的层面。第一，机制层证据说明非平衡载流子或其他非热途径参与了结构演化；第二，材料响应证据说明目标区域确实形成了预定的键合、相态、缺陷或晶格结构；第三，工艺结果证据说明该结构变化实现了改性、去除、分离或功能调控，同时热影响区、裂纹、残余应力及器件性能变化处于可接受范围。只满足其中一个层面时，宜分别称作“短脉冲加工”“低热影响加工”“非热烧蚀”或“激光诱导结构改性”，不宜直接归为本文定义的冷加工。[[HAN,LIU_COLOR,QING]]",
    ]),
    ("3.5 耦合调控：从单因素优化到三要素闭环", [
        "光控与热控并非两个可以先后独立优化的输入。改变焦场会改变局部峰值强度、载流子生成和后续吸收；改变脉冲间隔会改变等离子体与改性区的状态，进而影响下一脉冲传播；材料结构、温度和应力的变化又会反馈到折射、吸收与裂纹扩展。由此形成的因果链可以概括为：光场确定能量的初始空间分布，脉冲时序组织激发和能量传递，材料响应将输入转换为目标结构变化或去除结果，而状态变化继续影响后续能量沉积。异质结构中不同材料的吸收、热传导、热膨胀和力学响应不一致，界面约束会进一步改变这一链条。[[JIANG,GAMALY,DU,LI_BURST]]",
        "单因素调控仍有明确适用范围。若加工对象均匀、目标几何简单、吸收与焦点位置稳定，优先优化焦点、扫描或单一脉冲参数通常更经济，能够避免不必要的系统复杂度。若某一指标受其他变量限制，例如深层焦点因像差偏移、脉冲簇受前序等离子体屏蔽，或者裂纹必须沿设定方向连接，则至少需要空间与时间两类控制共同作用。激光隐切、选择性剥离和SiC切片文献分别显示，内部改性层连续性、后续剥离选择性和裂纹路径会共同决定最终切片结果；单纯追求更高能量密度或更短脉宽并不能替代对结构响应的设计。[[WANG_STEALTH,XIE_LAYER,GENG,HUANG,YUE]]",
        "三要素协同把“控制能量输入”扩展为“控制目标材料状态”。在这一框架中，目标结构响应并非加工结束后才检查的结果，而是设计阶段就应明确的约束：例如需要形成可剥离的改性层、沿预定晶面扩展的裂纹，或能够改变局域光学/电学性质的缺陷区域。闭环可据此组织为目标设定、光场与时序配置、过程观测、状态估计和参数更新。在线信号可以来自加工几何、反射率、等离子体发射、声学响应或表面形貌；但若目标是非热晶格重构，还需要证明这些易测信号与局部晶格状态之间存在稳定映射。现有体积去除闭环和脉冲簇原位监测证明了过程反馈的可行性，却尚未构成对非热晶格状态的直接闭环观测。[[BUSER,YANG_BURST,LIU_COLOR]]",
        "现有代表性研究已显示光场与时间结构联合设计能够改变加工质量，但应按证据层级解读。硅内部写入利用预电离形成等离子体种子并与写入光同步，提高内部能量沉积的空间约束；SiC时空整形组合脉冲将不同焦点与时间延迟配合，用于扩大内部改性区；双光束同步驱动则利用温度场和应力场的相互作用促进裂纹扩展。这些工作分别证明了控制输入耦合的工艺价值，却不都提供非热晶格重构证据；因此，它们适合作为光—时序联合调控实例，而不是完整三要素冷加工已被验证的证明。[[WANG_NC,DU,XIE_DUAL]]",
        "联合调控也会引入新的代价：更多光路、焦点或脉冲参数增加标定维度，波前和时序漂移会放大重复性风险，过度能量耦合可能增加屏蔽、自聚焦、热积累或非目标裂纹。判断协同增益时，应在可比的吸收能量、脉冲数量、加工时间、焦斑尺寸、扫描重叠率和初始温度下，比较单因素、双因素与三因素方案；必要时采用析因设计估计主效应和交互效应，并同时报告加工质量、损伤与产能。若组合方案只是输入了更多能量或延长加工时间，性能提升不能仅凭结果更好就归因于协同。[[PHILLIPS,GAUDIUSO,LI_BURST,XIE_DUAL]]",
    ]),
    ("3.6 多尺度建模：连接载流子激发、结构演化与宏观响应", [
        "多尺度建模的作用不是用单一仿真替代实验，而是把难以直接测量的过程拆成可计算、可校核的问题。光传播、吸收和电离模型可估算焦区中的能量源项与载流子产生；双温模型或扩展的非平衡输运模型用于描述电子系统与晶格之间的能量交换及温度演化；当需要判断载流子如何改变键合和晶格稳定性时，实时含时密度泛函理论等电子结构方法可处理原子尺度的非平衡作用。[[RETHFELD,MILO,JIANG,YANG_SIC]]",
        "分子动力学可在给定初始结构和能量输入后追踪原子运动，用来讨论键断裂、局部熔化、空洞、缺陷、非晶化和裂纹萌生等结果；但模拟可见的时间和空间尺度有限，结论会受势函数、载流子处理方式和边界条件影响。有限元则适合估算更大范围内的温度、应力、变形和界面约束，能够回答改性区周围的热—力影响如何分布，却不能直接证明原子键断裂由非热过程驱动。相关综述和硅材料模拟工作说明，模型尺度决定了可回答的问题，也决定了哪些结论必须由实验补足。[[LIU_MD,YANG_XU,WANG_XU,MEDVEDEV]]",
        "把这些模型连接起来时，参数传递比模型名称的堆叠更重要：光场与吸收模型给出局域能量和载流子条件，非平衡模型将其转化为电子—晶格状态，原子尺度模拟据此分析结构变化，宏观热—力模型再评估温度场、应力场及构件变形。已有4H-SiC研究将双温模型、Fokker–Planck方程、有限元和分子动力学与加工实验比较，报告有限元结果与实验偏差小于29%；另一项研究把载流子相关能量输入与双温、有限差分、有限元模型相连，并用加工形貌验证模型。两者提供了跨尺度建模案例，但其误差和参数窗口受各自材料、工况及验证对象限制，不能外推为通用精度。[[ZHAO,ZHENG,HAN]]",
        "对三要素闭环而言，模型还需回答三个更具体的问题：预测的局域结构状态能否由时间分辨衍射、泵浦—探测、Raman或截面表征验证；观测信号能否在制造时间尺度内估计这一状态；模型是否能够在材料批次、界面和脉冲条件变化时维持有效性。若模型只预测温度或最终形貌，它可以帮助选择工艺窗口，却不足以单独证明非热晶格重构，更不能单独证明反馈控制已经实现。[[SOKO1998,SOKO2001,BROWN,LIU_COLOR,ZHAO]]",
    ]),
    ("3.7 代表性工艺证据：耦合调控如何改变加工结果", [
        "硅内部写入显示了空间控制与材料内瞬态状态联动的价值。传统聚焦飞秒脉冲在半导体内部容易受到非线性传播和焦点失真的限制；预电离脉冲形成高密度载流子种子后，再与写入脉冲配合，可把能量沉积约束到更小区域。该研究报告约1 μm量级的内部改性，并展示可重写光学记忆和渐变折射率功能。这一例子说明，对内部加工而言，光控可能需要主动塑造材料的瞬态吸收条件；它证明的是写入可控性和功能结果，并没有提供本文所要求的冷加工完整机制证据。[[WANG_NC]]",
        "4H-SiC时空整形组合脉冲则更直接展示了空间与时间两类输入的联合设计。研究者通过空间光调制和延迟控制，将皮秒与纳秒脉冲聚焦到不同位置；相较单个皮秒脉冲，内部改性宽度扩大约9倍，并报告切片表面粗糙度93 nm及约440 nm的切片沟槽深度。这里的改进来自焦点位置和脉冲到达时序的共同安排，适合作为“光控—热控”联合调制的加工实例；但其改性和切片指标本身并不能判定目标结构是否由非热晶格重构驱动。[[DU]]",
        "双光束和裂纹控制研究进一步提示，材料响应可以被设计成去除或分离的工具，而非一概被视为损伤。SiC同步双光束切片研究报告，平均横向裂纹长度从既有对照数据的162.66 μm增加至306.65 μm，同时最大剥离应力降至2.738 MPa；这支持光束配置与温度—应力场共同影响裂纹扩展的判断。由于论文所用基准与其他研究条件未必完全匹配，这些数字应作为该研究报告的比较结果，而不宜视为跨平台标准。能量依赖相变和裂纹传播的SiC切片工作也说明，工艺窗口可以通过结构转变与裂纹路径共同组织。[[XIE_DUAL,QING]]",
        "热辅助切片则提供了重要的边界案例。研究将SiC晶圆预热至400 ℃，利用脉冲激光产生并连接纳米裂纹，实现约20 mm × 20 mm晶圆分离，报告表面粗糙度Sa为89.3 nm、切缝损耗212 nm。该结果说明，制造目标有时受益于受控热场和热应力；“冷加工”不能被简化为所有区域温度最低、所有裂纹消失或完全避免热参与。更合适的判断是：是否形成目标分离路径，热影响和裂纹是否局域且可控，以及最终表面和器件性能是否满足要求。[[LIU_HEAT,WANG_STEALTH,YUE]]",
        "这些案例共同表明，联合控制可以在特定材料和加工任务中改善局域改性、切片质量、裂纹扩展或功能写入；它们也显示联合控制的结果依赖光场位置、脉冲时序、初始材料状态和目标结构。现有证据主要覆盖单要素与双要素组合，且评价指标并不统一；要证明完整三要素协同，需要在同一实验设计中同时呈现非热结构响应、目标加工结果、非目标损伤和功能保持。[[HUANG,XIE_LAYER,GENG,LIU_COLOR,DU,XIE_DUAL,QING]]",
    ]),
    ("3.8 评价体系与本章结论", [
        "评价冷加工及其协同控制，不能用单一温度、焦斑尺寸或表面粗糙度替代整体证据。首先应验证目标材料状态，包括改性层深度与连续性、相态、键合或缺陷类型；其次评价几何与分离结果，如三维形貌误差、切缝损耗、裂纹路径和分离强度；再次定量非目标热影响、熔融再凝固、亚表面损伤和残余应力；若加工面向功能器件，还需比较加工前后的电学、光学、介电或量子缺陷表现。最后，产能、良率、重复性和工艺窗口决定工艺是否具有制造意义。各项指标应按材料与任务选取，并报告测量尺度和误差。[[WANG_STEALTH,XIE_LAYER,LIU_COLOR,QING,BUSER]]",
        "从综述组织上，光控与热控给出可调的时空能量输入，冷加工规定目标材料响应及其损伤边界，多尺度建模帮助连接不可见的瞬态机制与可观测加工结果，过程反馈则把这些信息带回参数更新。这个框架可以用来比较单因素、双因素和三因素方案，也能明确哪些机制已经由实验支持，哪些仍停留在模拟推断或跨材料外推。",
        "因此，本章将三要素协同闭环定位为一个有证据边界的分析与设计框架，而不是宣称现有文献已经普遍完成了完整闭环。面向三维异质结构，接下来的关键任务是把目标晶格响应、空间能量沉积、脉冲时序、非目标损伤和器件功能纳入同一套可比较实验与模型验证中，再据此判断何时单一调控足够、何时耦合调控确有必要，以及协同带来的质量收益能否抵消系统复杂度与制造成本。[[JIANG,LIU22,ZHANG_NT,HAN,DU,QING,ZHAO,ZHENG]]",
    ]),
]

control_table = [
    ("控制层次", "要回答的问题", "典型调节量", "主要观察结果"),
    ("光控：空间", "能量作用在哪里、在材料内如何分布", "焦点、波前、光斑/偏振、焦深、扫描路径", "焦场位置与尺寸、改性体积、三维形貌"),
    ("热控：时间/能量", "能量以何种节奏输入并如何累积", "脉宽、单脉冲能量、重频、脉冲间隔/簇、扫描重叠", "载流子与热响应、应力波、屏蔽、加工窗口"),
    ("冷加工：材料响应", "目标区域应形成什么结构，非目标损伤允许到何种程度", "由光场与脉冲协同设定目标，不是独立旋钮", "晶格/相态/缺陷、去除或分离结果、功能保持"),
    ("闭环：过程反馈", "如何判断当前状态并修正下一步输入", "监测信号、状态估计、参数更新", "重复性、良率、过程稳定性"),
]

model_table = [
    ("模型层级", "适合回答的问题", "主要输出", "需要警惕的边界"),
    ("光传播与载流子/能量沉积", "光如何进入材料、何处吸收、如何产生载流子", "空间能量源项、载流子条件", "像差、非线性传播和材料参数会改变实际焦场"),
    ("双温/非平衡输运", "电子与晶格如何交换能量，温度和弛豫如何演化", "时空温度与能量传递", "温度预测本身不能证明非热晶格机制"),
    ("实时电子结构与分子动力学", "载流子如何影响键合、相变、缺陷和裂纹", "局部原子结构及其演化", "势函数、载流子处理和时空尺度限制"),
    ("有限元热—力模型", "改性区如何影响较大范围温度、应力和变形", "温度场、应力场、构件响应", "连续介质模型不直接解析晶格重构"),
]

evidence_table = [
    ("代表工作", "联合调控方式", "报告的工艺结果", "对本章论证的作用与边界"),
    ("硅内部可重构光子写入[[WANG_NC]]", "预电离等离子体种子与写入脉冲同步，并补偿深层焦点的传播影响", "约1 μm量级内部改性，展示可重写光学记忆与渐变折射率", "支持内部能量投送可控性；不等同于非热晶格重构的直接证明"),
    ("4H-SiC时空整形组合脉冲[[DU]]", "皮秒与纳秒脉冲采用不同焦点及延迟", "相较单皮秒脉冲，改性宽度扩大约9倍；报告表面粗糙度93 nm、沟槽深度约440 nm", "支持光场和脉冲时序联合设计；不能只凭形貌判定非热机制"),
    ("SiC同步双光束切片[[XIE_DUAL]]", "双光束空间配置与同步输入共同影响热场、应力场和裂纹扩展", "报告平均横向裂纹长度162.66 μm增至306.65 μm，最大剥离应力为2.738 MPa", "支持受控裂纹可作为分离机制；比较基准与工况需按原文限定"),
    ("SiC热辅助脉冲切片[[LIU_HEAT]]", "晶圆预热后以脉冲激光诱导和连接纳米裂纹", "预热至400 ℃；约20 mm × 20 mm晶圆分离，Sa 89.3 nm，切缝损耗212 nm", "说明有益热应力可参与制造；冷加工不等于所有热效应最低"),
]

citation_map = {}

def cite(text):
    def repl(match):
        keys = [x for x in match.group(1).split(',') if x]
        numbers = []
        for key in keys:
            if key not in refs:
                raise KeyError(f"Unknown reference key: {key}")
            if key not in citation_map:
                citation_map[key] = len(citation_map) + 1
            numbers.append(citation_map[key])
        numbers = sorted(set(numbers))
        runs = []
        i = 0
        while i < len(numbers):
            j = i
            while j + 1 < len(numbers) and numbers[j + 1] == numbers[j] + 1:
                j += 1
            if j - i >= 2:
                runs.append(f"{numbers[i]}-{numbers[j]}")
            else:
                runs.extend(str(x) for x in numbers[i:j + 1])
            i = j + 1
        return "[" + ", ".join(runs) + "]"
    return re.sub(r"\[\[([A-Z0-9_,]+)\]\]", repl, text)

def set_font(run, name="宋体", size=10.5, bold=None, color=None):
    run.font.name = name
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), name)
    run._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if color:
        run.font.color.rgb = RGBColor.from_string(color)

def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)

def cell_margins(cell, top=90, start=100, bottom=90, end=100):
    tc_pr = cell._tc.get_or_add_tcPr()
    mar = tc_pr.first_child_found_in("w:tcMar")
    if mar is None:
        mar = OxmlElement("w:tcMar")
        tc_pr.append(mar)
    for key, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = mar.find(qn("w:" + key))
        if node is None:
            node = OxmlElement("w:" + key)
            mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")

def repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    flag = OxmlElement("w:tblHeader")
    flag.set(qn("w:val"), "true")
    tr_pr.append(flag)

def remove_paragraph_borders(ppr):
    if ppr is None:
        return
    borders = ppr.find(qn("w:pBdr"))
    if borders is not None:
        ppr.remove(borders)

def add_table(doc, caption, rows, widths, font_size=8.8):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(caption)
    set_font(run, "黑体", 10, True, "18324A")
    table = doc.add_table(rows=1, cols=len(widths))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.style = "Table Grid"
    for ri, rowdata in enumerate(rows):
        row = table.rows[0] if ri == 0 else table.add_row()
        for ci, value in enumerate(rowdata):
            cell = row.cells[ci]
            cell.width = Cm(widths[ci])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            cell_margins(cell)
            para = cell.paragraphs[0]
            para.paragraph_format.first_line_indent = Cm(0)
            para.paragraph_format.line_spacing = 1.08
            para.paragraph_format.space_after = Pt(0)
            text = cite(value)
            r = para.add_run(text)
            set_font(r, "宋体", font_size, ri == 0, "FFFFFF" if ri == 0 else "222222")
            if ri == 0:
                shade(cell, "18324A")
            elif ri % 2 == 0:
                shade(cell, "EEF3F6")
        if ri == 0:
            repeat_header(row)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return table

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(2.35), Cm(2.25)
sec.left_margin, sec.right_margin = Cm(2.65), Cm(2.5)
sec.header_distance, sec.footer_distance = Cm(1.05), Cm(1.05)

normal = doc.styles["Normal"]
normal.font.name = "宋体"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
normal.font.size = Pt(10.5)
normal.paragraph_format.line_spacing = 1.42
normal.paragraph_format.space_after = Pt(5)
normal.paragraph_format.first_line_indent = Cm(0.74)
for stylename, size in (("Title", 17), ("Heading 1", 14.5), ("Heading 2", 12)):
    st = doc.styles[stylename]
    if stylename == "Title":
        remove_paragraph_borders(st._element.pPr)
    st.font.name = "黑体"
    st._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string("000000")
    st.paragraph_format.keep_with_next = True
    st.paragraph_format.space_before = Pt(11 if stylename != "Title" else 0)
    st.paragraph_format.space_after = Pt(6)

title = doc.add_paragraph(style="Title")
remove_paragraph_borders(title._p.get_or_add_pPr())
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_after = Pt(13)
set_font(title.add_run("第3章 光控—热控—冷加工：从能量调制到协同闭环"), "黑体", 17, True)

for heading, paragraphs in sections:
    p = doc.add_paragraph(style="Heading 1")
    set_font(p.add_run(heading), "黑体", 14.5, True)
    for index, content in enumerate(paragraphs):
        para = doc.add_paragraph(style="Normal")
        para.paragraph_format.widow_control = True
        para.add_run(cite(content))
        if heading.startswith("3.1") and index == len(paragraphs) - 1:
            add_table(doc, "表3-1  三要素控制逻辑及其可观测结果", control_table, [2.65, 3.45, 5.35, 4.05], 8.8)
        if heading.startswith("3.6") and index == len(paragraphs) - 1:
            add_table(doc, "表3-2  多尺度模型的适用问题与解释边界", model_table, [3.0, 4.45, 3.9, 4.15], 8.5)
        if heading.startswith("3.7") and index == len(paragraphs) - 1:
            add_table(doc, "表3-3  耦合调控的代表性加工证据", evidence_table, [3.0, 4.2, 4.35, 4.2], 8.4)

heading = doc.add_paragraph(style="Heading 1")
set_font(heading.add_run("参考文献"), "黑体", 14.5, True)
for key, number in citation_map.items():
    para = doc.add_paragraph(style="Normal")
    para.paragraph_format.first_line_indent = Cm(-0.75)
    para.paragraph_format.left_indent = Cm(0.75)
    para.paragraph_format.line_spacing = 1.05
    para.paragraph_format.space_after = Pt(3.2)
    para.paragraph_format.widow_control = True
    set_font(para.add_run(f"[{number}] {refs[key]}"), "宋体", 9.1)

header = sec.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
header.paragraph_format.space_after = Pt(0)
set_font(header.add_run("综述第三章  |  光控—热控—冷加工"), "宋体", 8.5, False, "6B7780")
footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
footer.paragraph_format.space_before = Pt(0)
set_font(footer.add_run("— "), "宋体", 9, False, "6B7780")
field = OxmlElement("w:fldSimple")
field.set(qn("w:instr"), "PAGE")
footer._p.append(field)
set_font(footer.add_run(" —"), "宋体", 9, False, "6B7780")

doc.core_properties.title = "第3章 光控—热控—冷加工：从能量调制到协同闭环"
doc.core_properties.subject = "激光加工三要素调控逻辑、非热结构响应及多尺度建模综述"
doc.core_properties.keywords = "光控; 热控; 冷加工; 非热晶格重构; 三维异质集成; 激光制造"
doc.save(OUT)
print(f"saved={OUT}; references={len(citation_map)}")
