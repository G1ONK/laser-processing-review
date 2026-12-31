# 引言检索词组合：Google Scholar 与 Web of Science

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

## 1.1-1 三维异质集成、垂直互连与热预算

**Google Scholar**：

```text
"monolithic 3D integration" heterogeneous "thermal budget"
"three-dimensional photonic integration" manufacturing interconnect
```

**WoS 高级检索**：

```text
TS=(("three-dimensional integration" OR "3D integration" OR "monolithic 3D" OR "heterogeneous integration") AND (semiconductor* OR photonic* OR silicon) AND (manufactur* OR interconnect* OR "thermal budget" OR "back-end-of-line"))
```

**已知文献入口 / 待补点**：A03、A04、A05、A06、A10。编号对应《引言代表性文献清单_37篇.md》。

## 1.1-2 铌酸锂/钽酸锂与 III–V 等平台异质集成

**Google Scholar**：

```text
"lithium niobate" "silicon nitride" "wafer bonding"
"lithium tantalate" "volume manufacturing"
"InP" "LiNbO3" "wafer-level integration"
```

**WoS 高级检索**：

```text
TS=(("lithium niobate" OR LiNbO3 OR "lithium tantalate" OR LiTaO3 OR "III-V" OR InP OR GaAs) AND ("heterogeneous integration" OR "wafer bonding" OR "wafer-level" OR "volume manufacturing") AND (photonic* OR semiconductor*))
```

**已知文献入口 / 待补点**：A07、A08、B01、B06。编号对应《引言代表性文献清单_37篇.md》。

## 1.1-3 多材料界面与制造兼容性

**Google Scholar**：

```text
"heterogeneous integration" interface "process compatibility"
"photonic" "van der Waals integration" nanomembranes
```

**WoS 高级检索**：

```text
TS=(("heterogeneous integration" OR "hybrid integration" OR "van der Waals integration") AND (interface* OR "lattice mismatch" OR "thermal mismatch" OR "process compatibility") AND (photonic* OR semiconductor*))
```

**已知文献入口 / 待补点**：A01、A02、A07、A10。编号对应《引言代表性文献清单_37篇.md》。

## 1.1-4 晶圆级质量、良率与规模制造

**Google Scholar**：

```text
"wafer-scale" photonics fabrication yield loss
"silicon nitride" "anneal-free" integration
```

**WoS 高级检索**：

```text
TS=(("wafer-scale" OR "wafer-level" OR foundry OR "volume manufacturing") AND (photonic* OR "silicon nitride" OR "lithium tantalate") AND (yield OR uniformity OR reproducibility OR "low loss" OR "thermal budget"))
```

**已知文献入口 / 待补点**：A08、A09、C11。编号对应《引言代表性文献清单_37篇.md》。

## 1.2-1 高带宽通信与片间互连

**Google Scholar**：

```text
"3D photonic integration" "interchip data links"
"coherent receiver" "lithium niobate" integration
"GaAs nano-ridge" "CMOS pilot line"
```

**WoS 高级检索**：

```text
TS=(("optical interconnect*" OR "interchip data link*" OR "coherent receiver*" OR "integrated light source*") AND ("heterogeneous integration" OR "3D integration" OR "silicon photonics" OR "lithium niobate"))
```

**已知文献入口 / 待补点**：A05、A06、B01、B06。编号对应《引言代表性文献清单_37篇.md》。

## 1.2-2 毫米波雷达、通信与感知

**Google Scholar**：

```text
"lithium niobate" "photonic millimetre-wave radar"
"integrated microwave photonics" sensing wafer
```

**WoS 高级检索**：

```text
TS=(("microwave photonic*" OR "millimetre-wave radar" OR "millimeter-wave radar" OR "photonic radar") AND ("lithium niobate" OR "thin-film" OR integrated))
```

**已知文献入口 / 待补点**：B02、B03。编号对应《引言代表性文献清单_37篇.md》。

## 1.2-3 红外探测与焦平面集成：区分室温和制冷体系

**Google Scholar**：

```text
"infrared photodetector" "monolithic integration" CMOS
"cooled infrared" "focal plane array" fabrication
"HgCdTe" "indium bump" hybridization stress
```

**WoS 高级检索**：

```text
TS=(("infrared detector*" OR "infrared photodetector*" OR "focal plane array*" OR HgCdTe OR InSb) AND ("heterogeneous integration" OR "monolithic integration" OR hybridization OR "indium bump*" OR manufactur* OR fabrication))
```

**已知文献入口 / 待补点**：B04 仅覆盖其中的室温量子点短波红外分支；制冷焦平面需继续检索。编号对应《引言代表性文献清单_37篇.md》。

## 1.2-4 SiC 光子器件、单光子检测与激光直写系统

**Google Scholar**：

```text
"silicon carbide" microresonator fabrication photonics
"laser-written" "single-photon avalanche diode"
"femtosecond laser writing" photonic circuit detector integration
```

**WoS 高级检索**：

```text
TS=(("silicon carbide" AND (microresonator* OR "colour cent*" OR "color cent*")) OR (("femtosecond laser writing" OR "laser-written") AND ("single-photon" OR SPAD OR "photonic integrated circuit*")))
```

**已知文献入口 / 待补点**：B05、B07、C10、C12。编号对应《引言代表性文献清单_37篇.md》。

## 1.3-1 硬脆材料崩边、微裂纹与亚表面损伤

**Google Scholar**：

```text
"silicon carbide" "ultrafast laser" dicing damage
"femtosecond laser" dicing chipping microcracks
"SiC" "subsurface damage" detection
```

**WoS 高级检索**：

```text
TS=(("silicon carbide" OR SiC OR silicon OR "lithium niobate" OR "lithium tantalate" OR glass) AND ("laser dicing" OR "laser slicing" OR "laser cutting" OR "laser machining" OR "subsurface damage") AND (chipping OR crack* OR damage OR roughness))
```

**已知文献入口 / 待补点**：C02、C05；SiC 激光裂纹/崩边的直接证据仍需补强。编号对应《引言代表性文献清单_37篇.md》。

## 1.3-2 异质界面残余应力、分层与可靠性

**Google Scholar**：

```text
"heterogeneous integration" laser "residual stress"
"laser bonding" glass semiconductor delamination stress
"lithium niobate" heterogeneous interface thermal stress
```

**WoS 高级检索**：

```text
TS=(("heterogeneous interface*" OR "bonded interface*" OR "heterogeneous integration" OR "glass-metal") AND (laser* OR "thermal processing") AND ("residual stress" OR "thermal stress" OR delamination OR fracture OR reliability))
```

**已知文献入口 / 待补点**：D03 为焊接综述入口；不得将其直接视为全部半导体叠层应力实验。编号对应《引言代表性文献清单_37篇.md》。

## 1.3-3 超短脉冲热积累、热影响区与效率

**Google Scholar**：

```text
"femtosecond laser" silicon "heat accumulation" burst
"GHz bursts" silicon "ablation efficiency"
"femtosecond" silicon "phase explosion"
```

**WoS 高级检索**：

```text
TS=((femtosecond OR picosecond OR ultrafast) AND laser* AND (silicon OR GaAs OR semiconductor*) AND ("heat accumulation" OR "heat affected zone" OR "thermal damage" OR "phase explosion" OR "burst mode" OR BiBurst))
```

**已知文献入口 / 待补点**：C03、C04、C07、D04。编号对应《引言代表性文献清单_37篇.md》。

## 1.3-4 三维聚焦、非线性传播和焦前等离子体

**Google Scholar**：

```text
"silicon" "laser writing" "plasma seeds"
"GaAs" "burst mode" "laser inscription"
"super-stealth dicing"
```

**WoS 高级检索**：

```text
TS=((silicon OR "gallium arsenide" OR GaAs OR "transparent solid*") AND ("laser writing" OR "laser inscription" OR "stealth dicing") AND ("nonlinear propagation" OR plasma OR "energy deposition" OR precision OR "aspect ratio"))
```

**已知文献入口 / 待补点**：C01、C02、C04。编号对应《引言代表性文献清单_37篇.md》。

## 1.3-5 空间整形、并行化与产能—精度权衡

**Google Scholar**：

```text
"digital holography" "3D nanofabrication"
"femtosecond laser" "wafer-scale" nanogratings
"laser processing" "beam shaping" throughput precision
```

**WoS 高级检索**：

```text
TS=((laser* OR "two-photon lithography") AND ("digital holography" OR "beam shaping" OR multifoc* OR "parallel processing" OR plasmon*) AND (throughput OR "wafer-scale" OR precision OR uniformity))
```

**已知文献入口 / 待补点**：C08、C09、D05、D06；筛选时标明增材与减材区别。编号对应《引言代表性文献清单_37篇.md》。

## 1.3-6 制造后光电功能保持与缺陷窗口

**Google Scholar**：

```text
"silicon carbide" fabrication "preserved spin-optical coherence"
"laser writing" "spin defects" "nanophotonic cavities"
"heterogeneous integration" fabrication damage "optical loss"
```

**WoS 高级检索**：

```text
TS=(("silicon carbide" OR semiconductor* OR photonic*) AND (fabrication OR "laser writing" OR nanofabrication) AND ("functional integrity" OR "optical loss" OR coherence OR amorphization OR "defect formation"))
```

**已知文献入口 / 待补点**：C10、C11、C12。编号对应《引言代表性文献清单_37篇.md》。

## 1.4-1 已有激光混合工艺和综合制造综述

**Google Scholar**：

```text
"hybrid laser precision engineering" review
"femtosecond laser micro/nano processing" "heterogeneous integration"
"ultrafast laser welding" "temporal" "monitoring" review
```

**WoS 高级检索**：

```text
TS=(("hybrid laser" OR "femtosecond laser" OR "ultrafast laser") AND (review OR perspective OR progress OR challenges) AND ("precision engineering" OR "micro/nano processing" OR "heterogeneous integration" OR welding OR monitoring))
```

**已知文献入口 / 待补点**：D01、D02、D03、D04；用文献类型 Review 再筛，避免只靠标题词。编号对应《引言代表性文献清单_37篇.md》。

## 1.4-2 制造装备、在线监测与跨场比较缺口

**Google Scholar**：

```text
"ultrafast laser processing" "in situ monitoring" review
"laser manufacturing" "thermal stress" "beam shaping" review
"femtosecond laser" equipment reproducibility throughput review
```

**WoS 高级检索**：

```text
TS=(("laser processing" OR "laser manufacturing" OR "laser micromachining") AND (review OR perspective) AND ("in situ monitoring" OR "closed loop" OR "process monitoring" OR equipment OR reproducibility OR multiphysics))
```

**已知文献入口 / 待补点**：D02、D03 是已知重叠点；新检索需检查是否已有同类跨材料/装备框架。编号对应《引言代表性文献清单_37篇.md》。

## 1.4-3 与材料平台、三维光刻和转印综述比较

**Google Scholar**：

```text
"multiphoton 3D lithography" primer
"physics of 3D printing with light"
"integrated electro-optics" "thin-film lithium niobate" review
"transfer printing" "photonic integrated circuits" review
```

**WoS 高级检索**：

```text
TS=(("multiphoton 3D lithography" OR "3D printing with light" OR "integrated optical materials" OR "thin-film lithium niobate" OR "transfer printing") AND (review OR primer OR perspective OR challenges))
```

**已知文献入口 / 待补点**：D05—D09；比较综述覆盖对象，不把这些都归为半导体冷切割综述。编号对应《引言代表性文献清单_37篇.md》。

## 可附加的期刊和年份过滤器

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
