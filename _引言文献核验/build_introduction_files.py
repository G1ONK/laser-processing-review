import json, re, html, hashlib
from pathlib import Path
from collections import Counter

ROOT = Path(r'D:\综述-三要素')
AUDIT = ROOT / '_引言文献核验'
META = json.loads((AUDIT / 'bibliographic_metadata.json').read_text(encoding='utf-8'))
VER = json.loads((AUDIT / 'publisher_verification.json').read_text(encoding='utf-8'))
METRICS = json.loads((AUDIT / 'journal_metrics.json').read_text(encoding='utf-8'))
V = {r['id']: r for r in VER}

# IOP uses a different abstract container; recover it from the saved official page.
for id in ['C03', 'C04', 'C05', 'D02', 'D03', 'D04']:
    t = (AUDIT / f'{id}_publisher.txt').read_text(encoding='utf-8')
    a = t.index(' Abstract ') + len(' Abstract ')
    b = t.index(' Export citation and abstract', a)
    ab = t[a:b]
    ab = ab.split(' Highlights ')[0]
    assert len(ab) > 200
    V[id]['abstract'] = ab
    V[id]['abstract_extraction'] = 'Official IOP article page: Abstract section'
(AUDIT / 'publisher_verification.json').write_text(json.dumps(list(V.values()), ensure_ascii=False, indent=2), encoding='utf-8')

# Each recommendation is limited to the material, process and evidence actually reported.
# Fields: evidence class, recommendation, boundary.
NOTES = {
'A01': ('材料与集成需求综述', '适合引言开篇说明：异质集成通过组合晶体结构和光电功能不同的材料扩展器件能力，制造对象已从单一衬底转向混合维度界面与复合结构。覆盖从二维材料到三维单晶纳米膜的光子范德华集成，可为“多材料协同”提供综述级依据。', '这里的三维纳米膜/异质架构不等同于任意多层晶圆堆叠；不能据此声称这些结构都需要激光切割。'),
'A02': ('半导体工艺兼容性综述', '从材料合成、器件到单片电路讨论二维材料接入硅工艺线的条件，适合支撑“新材料功能优势必须经过制造兼容性与集成工艺才能转化为器件”的论点。', '重点是二维材料与硅技术，不能代替 SiC、铁电晶体或红外探测器各自的损伤机理证据。'),
'A03': ('三维异质集成直接器件证据', '以传感层和计算层的异质单片三维堆叠、高密度层间互连及低温后道兼容工艺，支撑三维集成对连接密度、层间距离与既有器件热预算的共同要求。', '是集成与器件制造研究，不是激光加工实验；低温工艺结果不能直接等同于激光作用区温度。'),
'A04': ('低热预算制造直接证据', '直接面向 200 mm 硅平台后道集成，展示低热预算 MoS₂ 生长及其对底层 CMOS 的兼容性。是引出“加工不仅要成形，还要保护已形成器件与界面”的强支撑。', '其热预算来自生长工艺；不能把生长温度上限直接移植为局域激光瞬态温度阈值。'),
'A05': ('三维光电集成与规模制造证据', '以三维电子—光子集成解决片间通信的能耗、面积和带宽约束，并讨论与商业晶圆制造的兼容性，适合将“三维”从几何概念落到系统互连与量产需求。', '支持应用牵引和集成密度需求，不证明某一种激光冷加工路线优于其他制造路线。'),
'A06': ('III–V/Si₃N₄ 三维异质集成证据', '展示 III–V 增益材料与超低损耗氮化硅波导经过多步单片/异质工艺实现三维集成，适合说明不同材料功能协同以及低噪声、高稳定器件对制造质量的要求。', '这是光子集成成果；不能作为晶圆切割崩边、热影响区或界面残余应力的定量依据。'),
'A07': ('LiNbO₃ 异质平台与制造重复性证据', '铌酸锂薄膜与氮化硅平台的晶圆级键合，针对非标准加工的重复性问题提供可扩展方案；适合支撑异质材料界面、精确工艺控制和可重复制造的重要性。', '核心路线为键合与光子工艺，未验证“光控—热控—冷加工”三要素协同。'),
'A08': ('LiTaO₃ 可规模制造证据', '把钽酸锂集成光子器件的性能与晶圆尺寸、成本及深紫外制造工艺联系起来，适合补足大纲中 LiTaO₃ 的材料依据，并将引言从实验室器件推进到批量制造。', '不是激光加工论文；它证明的是材料平台和工艺可扩展性需求，而非激光路线的唯一性。'),
'A09': ('晶圆级良率与损耗证据', '以晶圆级统计和光损耗表征说明器件性能必须与全片均匀性、良率和加工长度共同评价，适合引出本文后续统一评价指标及装备重复性。', '对象是 Si₃N₄ 光子线路，不能用其良率和损耗数字替代其他材料的加工指标。'),
'A10': ('单片三维集成与底层保护证据', '利用低温生长将单晶二维半导体垂直集成，并强调保护底层电子元件的工艺限制，适合与 A03/A04 共同支撑“三维叠层使热预算和工艺顺序更受约束”。', '并非激光实现；不能据此认定三维异质集成只能通过激光低损伤制造。'),
'B01': ('III–V/Si 晶圆制造与光源需求证据', '在 300 mm CMOS 中试线上制造 GaAs 激光二极管，直接连接 III–V/Si 材料集成、晶圆制造与光互连/传感需求，适合替代空泛的产业背景论述。', '中试线结果不等同于商业量产普及，也不直接涉及本文拟讨论的激光切割装备。'),
'B02': ('通信与微波光子处理应用证据', '以晶圆级薄膜铌酸锂平台集成高速调制和低损耗功能网络，支撑通信、信号处理与感知对高带宽、低损耗和可扩展制造的联合需求。', '实验包含概念验证应用；不应写成已经部署于特定装备、任务或产线。'),
'B03': ('毫米波雷达与感知应用证据', '以薄膜铌酸锂集成毫米波雷达展示紧凑化、高分辨探测与晶圆平台之间的联系，适合为大纲“探测、感知需求”提供客观的技术例证。', '文中应用展望与实验演示应区分；不能据此证明军事预警系统或航天工程已采用该技术。'),
'B04': ('红外探测与硅集成需求证据', '讨论短波红外探测器在机器视觉、夜间和复杂天气成像中的需求，并展示与 CMOS 单片集成的量子点成像器，适合补足大纲红外材料和系统集成背景。', '是室温短波红外量子点探测体系，不是制冷型 HgCdTe/InSb 焦平面；不用于支撑制冷探测器制造或铟柱互连的具体结论。'),
'B05': ('SiC 光子器件质量需求证据', '展示绝缘体上 4H-SiC 高 Q 微谐振器及非线性光子功能，适合说明 SiC 不仅用于功率电子，其光子器件也要求严格控制制造缺陷与光学损耗。', '不是 SiC 激光切片研究，不能用作崩边率、裂纹深度或激光热影响区的直接证据。'),
'B06': ('InP/LiNbO₃ 晶圆级异质集成证据', '以 InP—LiNbO₃ 晶圆级集成高速探测器和相干接收芯片，直接体现 III–V 与铁电平台功能互补，以及高速光通信对可扩展异质制造的需求。', '接收芯片性能不能直接推出切割或键合应力控制的优劣；其工程成熟度应按论文实际验证范围描述。'),
'B07': ('激光直写与异质器件连接直接证据', '把飞秒激光直写光子线路与硅 SPAD 阵列直接耦合，提供从三维激光加工到探测系统集成的具体桥梁，适合用于引言从应用需求转入激光制造能力。', '验证对象是波导与探测阵列的耦合，不是完整晶圆堆叠加工或量产激光划片。'),
'C01': ('Si 内部激光加工直接机理证据', '指出硅内强红外光的非线性传播导致三维直写可控性不足，并通过预电离等离子体种子与同步写入实现局域改性。适合引出“焦场设计必须考虑载流子响应与实际能量沉积”。', '主要是硅内部功能改性与光子器件；不要把微米改性尺寸改写为裂纹尺寸或切割精度。'),
'C02': ('透明硬脆材料精密切割直接证据', '直接针对传统激光切割中精度与纵向加工尺度的权衡，利用背散射干涉反馈约束横向作用并均匀纵向沉积。是引言“三维精度—深度—材料响应”论证的优先文献。', '主要验证透明固体，包括玻璃及部分功能晶体；不将其结果直接推广至不透明硅、SiC 或全部异质叠层。'),
'C03': ('Si 脉冲串加工与效率直接证据', '在相同总能量条件下比较 BiBurst 与单脉冲硅烧蚀，显示时序组织可以改变材料去除效率。适合支撑“产能提高不能仅依赖加功率，需要同时控制脉冲时序与材料响应”。', '是特定条件下的硅烧蚀结果，不能据此断言所有 burst 工况都无热影响、无裂纹或具有相同增益。'),
'C04': ('GaAs 三维加工与时序控制直接证据', '讨论 GaAs 中非线性和焦前等离子体造成的能量投送困难，通过太赫兹脉冲串调节载流子积累并演示隐形切割。是连接 III–V 材料、空间投送与时间调控的强关联文献。', '其脉冲间隔和载流子机制不能简单等同于所有 MHz/GHz 热积累过程；不同 burst 时间尺度应分开。'),
'C05': ('SiC 亚表面损伤检测直接证据', '提出 SiC 亚表面损伤快速检测方法，并使用 STEM 验证，适合支撑“低损伤必须有亚表面表征，表面形貌合格并不充分”的评价要求。', '不是激光导致亚表面损伤的来源研究；只能用于损伤表征需求和方法，不证明某种激光工艺的损伤层厚度。'),
'C07': ('Si 飞秒作用与热相变直接证据', '在预制硅谐振微结构中利用飞秒脉冲诱导局域相爆炸形成纳米沟槽，模拟显示局域加热。适合纠正“飞秒脉冲天然等于无热”的过度简化，并引出对材料响应的主动管理。', '对象为预制硅微结构及特定中红外激励；不能把相爆炸条件和尺度直接移植到整片晶圆切割。'),
'C08': ('并行光场制造的方法参照', '数字全息实现多焦点并行三维纳米制造，适合说明空间并行化能够改变精度与吞吐量的关系，并为后续光场调控章节提供方法入口。', '是多光子聚合增材制造，不是半导体减材加工；只作空间调控与效率方法参照，篇幅紧时可移至正文。'),
'C09': ('半导体薄膜激光纳米结构直接证据', '在半导体/金属薄膜上利用表面等离激元干涉实现晶圆尺度快速纳米光栅，适合支撑光场耦合、能量利用与大面积制造均匀性之间的联系。', '薄膜表面结构加工与体材料切割差别很大，不用于证明深部切片能力或异质晶圆分离良率。'),
'C10': ('SiC 制造后功能保持证据', '在 SiC 色心和纳米光子波导集成后保持自旋—光学相干性质，适合提出评价制造质量必须包含器件功能保持，而不仅是几何精度。', '采用离子注入与反应离子刻蚀等路线，不能写成激光冷加工保持相干性的实验。'),
'C11': ('异质集成热兼容性直接证据', '针对高温退火妨碍 Si₃N₄ 与电子学、III–V、铌酸锂及玻璃等平台集成的问题，展示免高温退火低损耗工艺。适合支撑不同材料/已有器件对热预算的共同约束。', '这里是薄膜沉积和工艺流程的温度约束，不是激光热影响区尺寸测量。'),
'C12': ('SiC 缺陷写入与原位表征直接证据', '在 4H-SiC 纳米光子腔内用纳秒激光局域写入自旋缺陷并原位监测，显示可用缺陷形成与非晶化损伤之间存在工艺窗口。适合引出“材料响应既可能是功能，也可能是损伤”。', '使用纳秒、带隙以上激励，并非飞秒冷加工；不能把功能缺陷写入作为通用无损加工证明。'),
'D01': ('已有混合激光精密加工综述', '系统评述透明硬材料的等离子体辅助、背面湿法刻蚀及激光—刻蚀等混合路线，并讨论效率、精度和质量，是界定本文与已有混合加工综述差异的必读对照。', '已有工作并非都局限于单一机理/单一工艺。本文贡献应具体落到跨材料比较、评价准则与装备实现，避免宣称首次提出多要素结合。'),
'D02': ('与拟写综述高度重叠的综合综述', '覆盖飞秒相互作用、透明材料微纳制造、高通量、脉冲整形及功能材料异质集成，是核查引言“现有综述缺口”最重要的对照之一。', '其摘要明确包含异质集成和脉冲整形；不能写成现有综述完全未涉及这两方面。引言应说明本文对象、比较方法和装备视角的具体增量。'),
'D03': ('时空整形—材料响应—监测综述', '讨论超快焊接中的瞬态电子激活、能量沉积、等离子体演化、时空整形、异质连接及在线监测，适合检验“耦合视角和监测视角完全缺失”的说法是否成立。', '焊接有意利用局部熔融连接，不能强行归为全程非热冷加工；其存在说明需要区分去除、改性与连接工艺的最优响应。'),
'D04': ('脉冲串效率与工程瓶颈观点文章', '专门讨论 GHz burst 提高飞秒烧蚀效率的潜力、参数复杂性及实用优化难点，适合引出从单参数优化到工艺窗口与装备可控性的转变。', '文章类型是 Perspective；其中对机制和前景的判断不能当作全部材料已验证的定量结论。'),
'D05': ('多光子三维制造方法综述/Primer', '系统讨论三维多光子光刻的原理、材料、曝光策略、吞吐量、重复性和局限，可作为“高分辨三维加工领域已有系统方法总结”的比较对象。', '主体为增材光刻。对于本文的半导体低损伤减材/改性，只能借鉴评价维度与光场策略，不能直接替代工艺证据。'),
'D06': ('光三维打印物理与装备评价综述', '将光学三维打印的挑战归纳为空间分辨率、体素生成速率、材料范围与仪器复杂性，适合为本文精度—效率—材料适用性—装备代价的比较框架提供参照。', '主体是增材制造，与半导体激光切割不同；属于比较性补充文献，不能据其建立减材工艺的热/应力阈值。'),
'D07': ('集成光学材料与功能需求综述', '比较集成非线性和量子光子材料平台、制造方法、波导损耗及器件设计，适合从器件功能角度说明跨材料平台的需求，并与本文制造装备视角形成边界。', '不是三维冷加工综述；不应把器件非线性光学与加工中的强场吸收、等离子体动力学混为同一过程。'),
'D08': ('薄膜铌酸锂电光集成综述', '覆盖通信、计算、传感和量子信息中的薄膜铌酸锂集成电光平台，适合支撑器件与应用背景，也用于说明已有材料平台综述与本文工艺—装备组织方式的不同。', '不能用其替代激光切割及异质界面应力的直接证据；材料平台进展本身并不证明本文框架首创。'),
'D09': ('转印异质集成与界面调控综述', '梳理转印中的界面黏附竞争、外部光/热等刺激及光子集成应用，适合提醒引言：异质制造已有多种可行路线，本文应比较激光辅助路线的适用条件与优势来源。', '主要为转印与集成，不是体内激光加工；不能将外部光热辅助直接等同于本文三要素闭环。'),
}

PRIORITY = {'A01','A03','A04','A06','A07','A08','B01','B03','B04','B06','B07','C01','C02','C03','C04','C05','C07','C11','D01','D02','D03','D04'}
GROUPS = [
('A', '1.1 三维异质集成对制造技术的新要求', '从平面到三维；多材料、多层异质结构；热预算、界面与可制造性。'),
('B', '1.2 应用与制造背景', '以通信、探测、感知和晶圆制造的客观进展支撑需求，不用技术论文代替供应链统计或战略政策依据。'),
('C', '1.3 核心加工挑战', '局域能量沉积、非线性传播、热与材料响应、亚表面损伤，以及精度、效率和功能保持。'),
('D', '1.4 现有综述与本文贡献的边界', '通过真实已有综述界定覆盖范围，再提出可论证的比较框架和装备制造增量。'),
]

records = [r.copy() for r in META['records'] if r['id'] != 'C06']
for r in records:
    r['journal'] = html.unescape(r['journal'])
    if r['id'] == 'D06': r['year'] = 2024
    p = V[r['id']]
    assert p.get('status') == 200 and p.get('publisher_doi', '').lower() == r['doi'].lower(), r['id']
    assert p.get('abstract') and len(p['abstract']) > 200, r['id']
    assert re.sub(r'\s+', '', html.unescape(p['title'])).casefold() == re.sub(r'\s+', '', html.unescape(r['title'])).casefold(), r['id']
    assert r['authors'] and r['year'] >= 2021 and not r['doi'].startswith('10.3390/')
    assert r['id'] in NOTES

assert len(records) == 37 and len({r['doi'].lower() for r in records}) == 37
jm = {r['journal']:r for r in METRICS}
assert all(jm[r['journal']].get('jif', 0) > 15 for r in records)
originals = [ROOT/'改版综述大纲.docx', ROOT/'代表性文献清单.md', ROOT/'分章节检索词组合.md']
before = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in originals}

intro = '''# 引言代表性文献清单：37 篇

## 使用范围与筛选口径

- **对应文件**：源文件夹当前的《改版综述大纲.docx》，仅服务第 1 章引言的 1.1—1.4；沿用现有大纲，不改动原文件。
- **核验日期**：2026 年 11 月 23 日。检索时间窗口为 2021—2026 年；本轮入选论文的正式卷期/引用年份为 **2021—2025 年**，符合“近五年左右”。不是截至该日全部文献的系统性穷尽检索。
- **期刊门槛**：Nature 及其相关专业期刊、综述期刊和《Light: Science & Applications》为主；扩展至《International Journal of Extreme Manufacturing》。官网当前展示的期刊影响因子均大于 15，未纳入 MDPI 期刊。影响因子用于期刊筛选，不代表单篇论文质量，也不是论文发表当年的指标。
- **数量结构**：1.1 共 10 篇；1.2 共 7 篇；1.3 共 11 篇；1.4 共 9 篇，合计 **37 篇、37 个独立 DOI**。每篇只在主归属节计数，跨节使用不重复计数。
- **核验深度**：逐篇核对 DOI、作者、标题、期刊和年份，并阅读出版社公开摘要、必要的公开正文相关段落；推荐理由依据这些可见证据。未将“已读摘要”表述为“逐篇精读全文”。Crossref 的在线年份与正式卷期年份不一致时，结合出版社页处理，并在条目中注明。
- **使用建议**：这是支撑引言的候选证据池，包含需求背景、直接加工研究、方法参照及已有综述对照。按最终引言篇幅选用，不建议为了凑数量把所有文献挂在四个长句后。

## 期刊门槛核验

下表是核验日官方页面实际展示的指标。Nature 页面给出指标年为 2025；IJEM 主页展示 25.1，但未在该数值旁标指标年，因此不擅自补年。

| 期刊 | 官网展示 JIF | 指标年份 | 官方来源 |
|---|---:|---|---|
'''
lines = [intro]
for metric in METRICS:
    year = str(metric['metric_year']) if metric.get('metric_year') else '页面未标年'
    lines.append(f"| {metric['journal']} | {metric['jif']:.1f} | {year} | [官网指标页]({metric['url']}) |\n")

lines.append('''
## 引言论点与优先文献对应

“优先”表示与本大纲论证链的关系更直接，不是按影响因子排序。

| 引言落点 | 可支撑的具体论点 | 优先引用 ID | 使用提醒 |
|---|---|---|---|
| 1.1 三维与异质制造 | 多材料/功能组合、层间互连和底层器件保护使制造受到更多约束 | A01、A03、A04、A06、A07、A08 | 区分单片三维、异质键合、材料纳米膜与普通三维形貌 |
| 1.2 通信和晶圆制造 | III–V/Si、InP/LiNbO₃ 与三维光电互连具有明确器件和工艺需求 | B01、B06、A05 | 中试/原型演示不等于已普遍量产 |
| 1.2 探测与感知 | 雷达、红外成像及单光子探测体现特种光电器件需求 | B03、B04、B07 | B04 不能替代制冷型红外焦平面文献 |
| 1.3 三维加工可控性 | 非线性传播、焦前等离子体和纵横尺度权衡限制局域加工 | C01、C02、C04 | 材料、波长、脉冲时序不能跨研究直接套用 |
| 1.3 热与效率 | 超短脉冲仍可能产生热相变；时序组织与热预算需要主动管理 | C03、C07、C11、D04 | 工艺热预算与激光瞬态热影响区是不同量 |
| 1.3 损伤评价 | 除外观，还需亚表面与器件功能证据 | C05、C10、C12 | 受控缺陷形成与不希望的损伤应分开定义 |
| 1.4 已有综述 | 混合工艺、脉冲整形、异质集成与在线监测已有总结 | D01、D02、D03、D04 | 不写“现有研究完全缺少耦合/监测视角” |

## 分类文献清单

条目中的“优先引用”建议先读；“补充/比较”可按引言长度取舍。全部作者按 DOI 题录列出，保留原文英文标题。

''')

type_override = {'C03':'Research Article','C04':'Research Article','C05':'Research Article','D02':'Review','D03':'Review','D04':'Perspective'}
date_notes = {
    'B01':'DOI 字符串含 2024，但出版社在线发表及正式引用年份均为 2025。',
    'B03':'DOI 字符串含 2024，出版社在线发表及正式引用年份均为 2025。',
    'B04':'DOI 字符串含 2023，出版社在线发表及正式引用年份均为 2024。',
    'C10':'2021-11-18 在线发表，正式卷期年份为 2022。',
    'D02':'2024-12-12 在线发表，正式卷期年份为 2025。',
    'D06':'2023-12-12 在线发表，正式卷期为 2024 年 2 月；这里按正式卷期年份列 2024。',
}
n=0
for prefix, heading, purpose in GROUPS:
    subset=[r for r in records if r['id'].startswith(prefix)]
    lines.append(f'### {heading}（{len(subset)} 篇）\n\n{purpose}\n\n')
    for r in subset:
        n+=1
        id=r['id']; p=V[id]; cls,reason,boundary=NOTES[id]
        typ=type_override.get(id,p.get('article_type') or 'Journal Article')
        badge='优先引用' if id in PRIORITY else '补充/比较'
        lines.append(f"#### {n:02d}. [{id}] {html.unescape(r['title'])}\n\n")
        lines.append(f"- **作者**：{'; '.join(r['authors'])}\n")
        lines.append(f"- **年份 / 期刊 / 类型**：{r['year']}；*{r['journal']}*；{typ}\n")
        lines.append(f"- **DOI**：[{r['doi']}](https://doi.org/{r['doi']})\n")
        lines.append(f"- **证据定位**：{cls}；{badge}。\n")
        lines.append(f"- **推荐理由及引言落点**：{reason}\n")
        lines.append(f"- **适用边界**：{boundary}\n")
        if id in date_notes: lines.append(f"- **年份说明**：{date_notes[id]}\n")
        if id=='D07':lines.append('- **版本提醒**：出版社页标注 2024-06-04 的 Author Correction，页面已更新；引用与下载时使用更新版本。\n')
        if id=='D08':lines.append('- **版本提醒**：出版社页标注 2025-07-07 的 Publisher Correction，页面已更新；引用与下载时使用更新版本。\n')
        lines.append(f"- **核验来源**：[出版社页面/摘要]({p['source_url']})；Crossref 精确 DOI 题录。\n\n")

lines.append('''## 对现有引言的证据判断

### 1.1 的证据较充足，但需要把“三维”写具体

A03、A05、A06、A10 分别涉及层间互连、三维光电集成或垂直单片集成；A07、B06 体现材料平台间的异质集成。建议区分“材料器件在三维叠层中的集成”与“加工路径/形貌具有三维自由度”。二者相关，但不能仅凭能加工三维形状就证明已解决三维异质集成。

### 1.2 可用器件与制造事实写实，不宜由器件论文推出宏观战略结论

B01—B07 能支撑通信、感知、红外与单光子探测需求，A05/A08/A09 能支撑制造规模、成本或一致性问题。它们不能独立证明国产替代比例、供应链依赖、某航天任务采用情况或特定产线已经落地。若坚持写这类事实，需另补有日期、统计范围和出处的行业/机构资料，不能借论文期刊声望替代证据。

### 1.3 需要诚实区分直接证据与尚未充分覆盖的挑战

- **本轮较强的直接支撑**：Si/GaAs 内部能量投送及三维写入（C01/C04）、透明硬材料高精度切割（C02）、Si 时序控制和热相变（C03/C07）、SiC 亚表面损伤检测（C05）。
- **仍需后续定向补强**：SiC 激光切片的崩边/裂纹统计，真实多层异质界面的残余应力、分层与疲劳，制冷型红外焦平面材料及铟柱互连的加工损伤。这些细分主题在本轮“近年、JIF >15”范围内没有形成同样充分的直接证据组。
- **不能混用**：C05 是损伤检测而不是激光损伤起源；C08 是聚合物增材方法参照；C10 是非激光工艺下功能保持；C12 是纳秒激光功能缺陷形成。若正式引言保留具体的裂纹/应力因果句，应继续找对应的原始研究，而不是让这些相关但不同对象的论文承担证明责任。

### 1.4 的贡献表述需要收窄

已有文献并非只谈单一要素。D01 已总结多种混合工艺；D02 已包括高通量、脉冲整形及异质集成；D03 已包括时空整形、材料响应和原位监测。因此，不建议写“尚无光场—热场—材料响应耦合视角的综述”或“首次提出三要素协同新范式”。

**更可论证的贡献定位（供改写时使用，并非已经证明的领域空白）**：

> 已有综述分别从混合激光精密加工、飞秒微纳制造及透明材料焊接等角度总结了时空调控和工艺进展。面向半导体与功能晶体的异质集成制造，本文拟以器件对损伤、精度和功能保持的要求为起点，比较不同材料与去除、改性和连接工艺中的能量沉积、热/应力及材料响应，进一步讨论在线监测、统一评价指标与装备实现。其潜在价值在于跨材料和跨工艺的可比较性及制造系统落地，而非将多要素同时出现本身作为首创。

这个定位需要在正文中真正提供跨材料比较表、适用/失效条件、统一指标和装备证据，才能成为高水平综述的实质贡献。

## 核验资料与复用

- 搜索词另见同目录 `引言检索词组合_GoogleScholar_WoS.md`。
- `_引言文献核验/bibliographic_metadata.json`：38 篇初筛候选的完整 DOI 题录；最终清单剔除了 C06（强场等离子体场景与本引言制造对象关联偏弱），保留 37 篇。
- `_引言文献核验/publisher_verification.json`：出版社标题、日期、文章类型与公开摘要；IJEM 摘要已从正式 Abstract 段重新提取。
- `_引言文献核验/journal_metrics.json`：期刊门槛、核验日期与官方来源。
- `_引言文献核验/selected_introduction_records.json`：仅包含本次最终 37 篇及其推荐理由，便于后续插入引文和去重。

本轮未改写综述、未替换原大纲、未修改原有两份全章节 Markdown 文件。正式定稿前仍建议阅读全文、图表及补充信息，逐句核对引用与论断。
''')

main = ROOT/'引言代表性文献清单_37篇.md'
main.write_text(''.join(lines),encoding='utf-8')

SEARCHES = [
('1.1-1','三维异质集成、垂直互连与热预算',
 ['"monolithic 3D integration" heterogeneous "thermal budget"', '"three-dimensional photonic integration" manufacturing interconnect'],
 'TS=(("three-dimensional integration" OR "3D integration" OR "monolithic 3D" OR "heterogeneous integration") AND (semiconductor* OR photonic* OR silicon) AND (manufactur* OR interconnect* OR "thermal budget" OR "back-end-of-line"))',
 'A03、A04、A05、A06、A10'),
('1.1-2','铌酸锂/钽酸锂与 III–V 等平台异质集成',
 ['"lithium niobate" "silicon nitride" "wafer bonding"', '"lithium tantalate" "volume manufacturing"', '"InP" "LiNbO3" "wafer-level integration"'],
 'TS=(("lithium niobate" OR LiNbO3 OR "lithium tantalate" OR LiTaO3 OR "III-V" OR InP OR GaAs) AND ("heterogeneous integration" OR "wafer bonding" OR "wafer-level" OR "volume manufacturing") AND (photonic* OR semiconductor*))',
 'A07、A08、B01、B06'),
('1.1-3','多材料界面与制造兼容性',
 ['"heterogeneous integration" interface "process compatibility"', '"photonic" "van der Waals integration" nanomembranes'],
 'TS=(("heterogeneous integration" OR "hybrid integration" OR "van der Waals integration") AND (interface* OR "lattice mismatch" OR "thermal mismatch" OR "process compatibility") AND (photonic* OR semiconductor*))',
 'A01、A02、A07、A10'),
('1.1-4','晶圆级质量、良率与规模制造',
 ['"wafer-scale" photonics fabrication yield loss', '"silicon nitride" "anneal-free" integration'],
 'TS=(("wafer-scale" OR "wafer-level" OR foundry OR "volume manufacturing") AND (photonic* OR "silicon nitride" OR "lithium tantalate") AND (yield OR uniformity OR reproducibility OR "low loss" OR "thermal budget"))',
 'A08、A09、C11'),
('1.2-1','高带宽通信与片间互连',
 ['"3D photonic integration" "interchip data links"', '"coherent receiver" "lithium niobate" integration', '"GaAs nano-ridge" "CMOS pilot line"'],
 'TS=(("optical interconnect*" OR "interchip data link*" OR "coherent receiver*" OR "integrated light source*") AND ("heterogeneous integration" OR "3D integration" OR "silicon photonics" OR "lithium niobate"))',
 'A05、A06、B01、B06'),
('1.2-2','毫米波雷达、通信与感知',
 ['"lithium niobate" "photonic millimetre-wave radar"', '"integrated microwave photonics" sensing wafer'],
 'TS=(("microwave photonic*" OR "millimetre-wave radar" OR "millimeter-wave radar" OR "photonic radar") AND ("lithium niobate" OR "thin-film" OR integrated))',
 'B02、B03'),
('1.2-3','红外探测与焦平面集成：区分室温和制冷体系',
 ['"infrared photodetector" "monolithic integration" CMOS', '"cooled infrared" "focal plane array" fabrication', '"HgCdTe" "indium bump" hybridization stress'],
 'TS=(("infrared detector*" OR "infrared photodetector*" OR "focal plane array*" OR HgCdTe OR InSb) AND ("heterogeneous integration" OR "monolithic integration" OR hybridization OR "indium bump*" OR manufactur* OR fabrication))',
 'B04 仅覆盖其中的室温量子点短波红外分支；制冷焦平面需继续检索'),
('1.2-4','SiC 光子器件、单光子检测与激光直写系统',
 ['"silicon carbide" microresonator fabrication photonics', '"laser-written" "single-photon avalanche diode"', '"femtosecond laser writing" photonic circuit detector integration'],
 'TS=(("silicon carbide" AND (microresonator* OR "colour cent*" OR "color cent*")) OR (("femtosecond laser writing" OR "laser-written") AND ("single-photon" OR SPAD OR "photonic integrated circuit*")))',
 'B05、B07、C10、C12'),
('1.3-1','硬脆材料崩边、微裂纹与亚表面损伤',
 ['"silicon carbide" "ultrafast laser" dicing damage', '"femtosecond laser" dicing chipping microcracks', '"SiC" "subsurface damage" detection'],
 'TS=(("silicon carbide" OR SiC OR silicon OR "lithium niobate" OR "lithium tantalate" OR glass) AND ("laser dicing" OR "laser slicing" OR "laser cutting" OR "laser machining" OR "subsurface damage") AND (chipping OR crack* OR damage OR roughness))',
 'C02、C05；SiC 激光裂纹/崩边的直接证据仍需补强'),
('1.3-2','异质界面残余应力、分层与可靠性',
 ['"heterogeneous integration" laser "residual stress"', '"laser bonding" glass semiconductor delamination stress', '"lithium niobate" heterogeneous interface thermal stress'],
 'TS=(("heterogeneous interface*" OR "bonded interface*" OR "heterogeneous integration" OR "glass-metal") AND (laser* OR "thermal processing") AND ("residual stress" OR "thermal stress" OR delamination OR fracture OR reliability))',
 'D03 为焊接综述入口；不得将其直接视为全部半导体叠层应力实验'),
('1.3-3','超短脉冲热积累、热影响区与效率',
 ['"femtosecond laser" silicon "heat accumulation" burst', '"GHz bursts" silicon "ablation efficiency"', '"femtosecond" silicon "phase explosion"'],
 'TS=((femtosecond OR picosecond OR ultrafast) AND laser* AND (silicon OR GaAs OR semiconductor*) AND ("heat accumulation" OR "heat affected zone" OR "thermal damage" OR "phase explosion" OR "burst mode" OR BiBurst))',
 'C03、C04、C07、D04'),
('1.3-4','三维聚焦、非线性传播和焦前等离子体',
 ['"silicon" "laser writing" "plasma seeds"', '"GaAs" "burst mode" "laser inscription"', '"super-stealth dicing"'],
 'TS=((silicon OR "gallium arsenide" OR GaAs OR "transparent solid*") AND ("laser writing" OR "laser inscription" OR "stealth dicing") AND ("nonlinear propagation" OR plasma OR "energy deposition" OR precision OR "aspect ratio"))',
 'C01、C02、C04'),
('1.3-5','空间整形、并行化与产能—精度权衡',
 ['"digital holography" "3D nanofabrication"', '"femtosecond laser" "wafer-scale" nanogratings', '"laser processing" "beam shaping" throughput precision'],
 'TS=((laser* OR "two-photon lithography") AND ("digital holography" OR "beam shaping" OR multifoc* OR "parallel processing" OR plasmon*) AND (throughput OR "wafer-scale" OR precision OR uniformity))',
 'C08、C09、D05、D06；筛选时标明增材与减材区别'),
('1.3-6','制造后光电功能保持与缺陷窗口',
 ['"silicon carbide" fabrication "preserved spin-optical coherence"', '"laser writing" "spin defects" "nanophotonic cavities"', '"heterogeneous integration" fabrication damage "optical loss"'],
 'TS=(("silicon carbide" OR semiconductor* OR photonic*) AND (fabrication OR "laser writing" OR nanofabrication) AND ("functional integrity" OR "optical loss" OR coherence OR amorphization OR "defect formation"))',
 'C10、C11、C12'),
('1.4-1','已有激光混合工艺和综合制造综述',
 ['"hybrid laser precision engineering" review', '"femtosecond laser micro/nano processing" "heterogeneous integration"', '"ultrafast laser welding" "temporal" "monitoring" review'],
 'TS=(("hybrid laser" OR "femtosecond laser" OR "ultrafast laser") AND (review OR perspective OR progress OR challenges) AND ("precision engineering" OR "micro/nano processing" OR "heterogeneous integration" OR welding OR monitoring))',
 'D01、D02、D03、D04；用文献类型 Review 再筛，避免只靠标题词'),
('1.4-2','制造装备、在线监测与跨场比较缺口',
 ['"ultrafast laser processing" "in situ monitoring" review', '"laser manufacturing" "thermal stress" "beam shaping" review', '"femtosecond laser" equipment reproducibility throughput review'],
 'TS=(("laser processing" OR "laser manufacturing" OR "laser micromachining") AND (review OR perspective) AND ("in situ monitoring" OR "closed loop" OR "process monitoring" OR equipment OR reproducibility OR multiphysics))',
 'D02、D03 是已知重叠点；新检索需检查是否已有同类跨材料/装备框架'),
('1.4-3','与材料平台、三维光刻和转印综述比较',
 ['"multiphoton 3D lithography" primer', '"physics of 3D printing with light"', '"integrated electro-optics" "thin-film lithium niobate" review', '"transfer printing" "photonic integrated circuits" review'],
 'TS=(("multiphoton 3D lithography" OR "3D printing with light" OR "integrated optical materials" OR "thin-film lithium niobate" OR "transfer printing") AND (review OR primer OR perspective OR challenges))',
 'D05—D09；比较综述覆盖对象，不把这些都归为半导体冷切割综述'),
]

search_intro = '''# 引言检索词组合：Google Scholar 与 Web of Science

**对应大纲**：《改版综述大纲.docx》第 1 章引言 1.1—1.4。**整理日期**：2026-11-23。仅为引言补证据，不调整现有章节。

## 使用方法与过滤条件

1. **时间**：先设 2021—2026，再逐条检查是否已经正式发表/在线发表及日期。最终本轮入选文献为 2021—2025 年。不要根据 DOI 中的年份推断引用年份。
2. **Google Scholar**：逐条复制下文短检索式。引号锁定短语；不要把 WoS 的 `TS=`、`NEAR/3` 或长串期刊布尔式粘贴进去。可用自定义年份和“被引用/相关文章”追溯。
3. **WoS**：下文 `TS=` 可用于 Core Collection 高级检索；TS 搜索标题、摘要、作者关键词及 Keywords Plus。先按主题检索，再按文献类型和期刊细化。各 WoS 子库/订阅界面可能提供不同年份筛选方式，若高级式不接受 `PY=(2021-2026)`，在结果页设置出版年份。
4. **期刊门槛**：JIF >15 必须在期刊官网/JCR 单独核对，不能用 `TS=("impact factor >15")` 过滤。下方给出本轮已核验的期刊集合。期刊门槛是本次选择条件，不应作为论断真实性的替代。
5. **排除 MDPI**：最终按出版商和期刊核查，剔除 MDPI（常见 DOI 前缀为 `10.3390/`）。不能仅用 `NOT TS=(MDPI)`，因为出版商名称通常不在主题字段；期刊正向白名单更可靠。
6. **逐条复核**：文献题目/DOI 对应关系 → 作者/正式引用年份 → 出版社摘要 → 实际材料和工艺 → 能支撑的具体论点。把器件需求论文、直接工艺证据、方法参照、综述分开标记。

## 与当前大纲四个论点的对应

| 小节 | 当前大纲要点 | 检索目的 |
|---|---|---|
| 1.1 | 三维异质集成；Si、SiC、LiNbO₃/LiTaO₃、III–V、红外材料、玻璃；多层异质结构 | 找到真实叠层/异质平台，识别互连、热预算、界面和工艺兼容性要求 |
| 1.2 | 高端器件与关键装备；通信、探测、感知；客观产业背景 | 用器件和制造事实说明需求；宏观供应链/自主可控另查权威统计 |
| 1.3 | 崩边、微裂纹、界面应力、热影响、亚表面损伤、三维精度 | 给每一类挑战找同材料/同工艺的直接研究，避免用相关背景代替因果证据 |
| 1.4 | 已有综述与本文贡献；耦合、装备及产业化视角 | 比较现有综述已覆盖什么，再界定本文能够新增的比较框架和证据 |

'''
sl=[search_intro]
for key,title,gs,wos,refs in SEARCHES:
    sl.append(f'## {key} {title}\n\n**Google Scholar**：\n\n```text\n'+ '\n'.join(gs)+'\n```\n\n')
    sl.append('**WoS 高级检索**：\n\n```text\n'+wos+'\n```\n\n')
    sl.append(f'**已知文献入口 / 待补点**：{refs}。编号对应《引言代表性文献清单_37篇.md》。\n\n')

sl.append('''## 可附加的期刊和年份过滤器

下面是本轮官网指标超过 15 的期刊集合，并非所有符合 JIF 门槛的期刊。这里保留精准期刊名，避免把 Nature 系列低于门槛的其他期刊自动纳入。

把任一主题式外加括号，再连接以下片段；也可以在 WoS 结果页用 Publication Titles 和年份过滤：

```text
AND PY=(2021-2026)
AND SO=("Nature" OR "Nature Materials" OR "Nature Photonics" OR "Nature Nanotechnology" OR "Nature Electronics" OR "Nature Communications" OR "Light-Science & Applications" OR "Light: Science & Applications" OR "Nature Reviews Materials" OR "Nature Reviews Physics" OR "Nature Reviews Methods Primers" OR "International Journal of Extreme Manufacturing")
```

WoS 不同记录可能以不同标点显示 Light 的来源刊名，因此给出两种写法；也可在结果页选择实际显示的刊名。高相关文献若落在白名单外，先核查该刊官网/JCR 的当年指标和出版商，再决定是否加入；不要为扩大数量而降低主题相关性。

### 示例：硅/GaAs 的激光三维写入

```text
TS=((silicon OR "gallium arsenide" OR GaAs) AND ("laser writing" OR "laser inscription") AND (plasma OR "burst mode" OR "energy deposition"))
AND PY=(2021-2026)
AND SO=("Nature Communications" OR "Nature Photonics" OR "Light-Science & Applications" OR "Light: Science & Applications" OR "International Journal of Extreme Manufacturing")
```

### 只找综述时

对 1.4 的主题式，优先在结果页选择 **Review**。若希望同时保留 Perspective/Primer，应保留相关结果并查看出版社文章类型；WoS 的类型标记并不总与出版社的栏目名称完全一致。

## 不宜直接作为英文检索式的中文概念

- **冷加工**：不要只搜 `"cold processing"`。应拆为 `ultrafast/femtosecond/picosecond laser processing`、`low-damage`、`heat-affected zone`、`heat accumulation`、`thermal budget`。低损伤不等于零热效应。
- **三维异质**：同时考虑 `monolithic 3D integration`、`heterogeneous integration`、`vertical integration`、`wafer bonding`、`interconnect`；另用 `3D laser writing` 查加工自由度。两个“三维”需分开检索再建立联系。
- **光控**：对应 `beam shaping`、`wavefront shaping`、`digital holography`、`Bessel beam`、`multifocus`、`aberration correction`。
- **热控**：对应 `pulse shaping`、`burst mode`、`pulse train`、`heat accumulation`、`carrier dynamics`、`thermal stress`。载流子调控与宏观热调控相关，但时间尺度和机制不能直接合并。
- **物质响应**：对应 `phase transition`、`amorphization`、`defect formation`、`plasma dynamics`、`residual stress`、`fracture`；按去除、改性或焊接分别选择。
- **自主可控/产业化**：论文检索优先使用 `manufacturability`、`foundry compatibility`、`wafer-scale`、`yield`、`reliability`、`equipment`。国产比例或供应链依赖不能从这些技术关键词间接推出，需要独立的行业统计来源。

## 补检优先顺序

1. SiC 激光切片的崩边/微裂纹与亚表面损伤：优先找原始实验、截面表征和机械强度，不只找表面照片。
2. 真实多层异质界面的热应力、分层与可靠性：限定材料组合、层厚与工艺，避免泛化。
3. 制冷型红外焦平面/铟柱互连加工：单独检索，不把短波红外量子点 CMOS 成像直接替代为制冷 FPA。
4. 已有综述重叠检查：先读 D01—D04 的目录、比较表和展望，再确认本文的装备/评价框架增量是否成立。

在 JIF >15 的约束下若某细分主题仍缺直接证据，应把该处标为待补，不用高分但偏题的文献填充。是否进一步放宽该小主题的期刊门槛，需由作者另作取舍，本次未自动放宽。
''')
search = ROOT/'引言检索词组合_GoogleScholar_WoS.md'
search.write_text(''.join(sl),encoding='utf-8')

final=[]
for r in records:
    x=r.copy();id=r['id'];x.update(evidence_class=NOTES[id][0],recommendation_zh=NOTES[id][1],boundary_zh=NOTES[id][2],priority=id in PRIORITY,publisher_url=V[id]['source_url'],publisher_online_date=V[id].get('online_date'),article_type=type_override.get(id,V[id].get('article_type')),jif=jm[r['journal']]['jif'],jif_metric_year=jm[r['journal']].get('metric_year'))
    final.append(x)
(AUDIT/'selected_introduction_records.json').write_text(json.dumps({'checked':'2026-11-23','count':len(final),'records':final},ensure_ascii=False,indent=2),encoding='utf-8')
after={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in originals}
assert before==after
report={'count':len(records),'unique_doi':len({r['doi'] for r in records}),'by_section':dict(Counter(r['id'][0] for r in records)),'by_year':dict(Counter(r['year'] for r in records)),'nature_portfolio_or_lsa':sum(r['doi'].startswith('10.1038/') for r in records),'ijem':sum(r['doi'].startswith('10.1088/') for r in records),'all_publishers_checked':True,'all_abstracts_checked':True,'all_jif_above_15':True,'original_file_hashes_unchanged':before,'outputs':[str(main),str(search)]}
(AUDIT/'final_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
