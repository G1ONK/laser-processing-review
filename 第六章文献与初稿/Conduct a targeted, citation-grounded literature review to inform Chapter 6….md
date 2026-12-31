# Conduct a targeted, citation-grounded literature review to inform Chapter 6…

**Question:** Conduct a targeted, citation-grounded literature review to inform Chapter 6 (Challenges and Future Prospects) of a Chinese review on high-precision 3D ultrafast-laser processing of semiconductors for heterogeneous integration. Identify and organize recent 2021–2026 peer-reviewed research and reviews, retaining earlier foundational papers only where needed. Cover (1) multiscale, multiphysics modeling and experimental validation of laser-material interaction, (2) in-situ/non-destructive metrology and process monitoring, especially OCT, Raman, SHG, acoustic/emission/plasma signals, and whether any work directly observes subsurface or lattice state, (3) scaling, integration, throughput, reliability, yield, and standardization for semiconductor wafers and advanced packaging, including what is actually demonstrated at 300-mm wafer scale versus outlook, (4) AI/ML, physics-informed learning, closed-loop process control, and digital twins for laser manufacturing, separating real deployed/validated systems from proposals, and (5) emerging photonic-integration opportunities such as thin-film lithium niobate, glass interposers/TGV, and 3D waveguides. Find many useful papers, emphasizing new, concrete examples with DOI and publication venue/year. For each, summarize the actual contribution and classify relevance as direct semiconductor wafer laser-processing evidence, transferable metrology/control method, industry/integration context, or conceptual outlook. Note evidence limits. Use publisher/primary metadata where available and provide source URLs.

# Chapter 6 Evidence Map

Recent 2021–2026 research supports **real progress** in 3D ultrafast-laser semiconductor processing, but the strongest evidence remains concentrated in silicon/SiC interaction physics, lab-scale wafer slicing/dicing, and transferable sensing methods rather than fully industrialized heterogeneous-integration lines. The clearest near-term prospects are better physics-based control of nonlinear propagation, multimodal in-situ monitoring, and selective integration opportunities in silicon photonics, SiC slicing, thin-film lithium niobate, and glass-interposer packaging; the clearest gaps are wafer-scale yield data, standardized reliability protocols, and genuinely deployed closed-loop or digital-twin control in semiconductor production [[1.1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) [[2.1]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[3.1]](https://consensus.app/papers/ye-miao-advances-in-in-situ-monitoring-of-ultrafast-laser/w:64340331-a613-45f3-8cc0-d1446658ef90/) [[4.1]](https://consensus.app/papers/lim-xing-semiconductor-wafer-singulation-technological/w:53b54e09-31f1-433b-a522-5b3f40adf4e4/) [[5.1]](https://consensus.app/papers/sun-zhao-artificial-intelligence-in-laser-processing-a/w:977075fa-ad1f-4db3-99ec-22a4c34b35c8/) [[6.1]](https://consensus.app/papers/gourikutty-yang-throughglassviaenabled-3d-fanout-waferlevel/w:cae66ada-fc58-40ec-abd8-dc79b82dd49d/) [[7.1]](https://consensus.app/papers/hu-zhu-integrated-electrooptics-on-thinfilm-lithium/w:b10b2403-d067-482c-bafe-951bb9092869/).

## 1. Introduction

High-precision 3D ultrafast-laser processing of semiconductors is now defined by a tension between unusual capability and unusually hard physics. Silicon and other narrow-bandgap semiconductors promise buried photonic, electrical, and separation structures, but strong nonlinear propagation, prefocal plasma screening, refractive-index mismatch, and self-limited energy deposition still restrict controllability compared with dielectrics [[1.2]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) [[8.1]](https://consensus.app/papers/sopeña-wang-enhanced-reliability-and-precision-for-internal/w:e1ccf447-056e-46be-8af7-fc2fcc6de34c/) [[9.1]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[10.1]](https://consensus.app/papers/chambonneau-blothe-extreme-optical-nonlinearities-unveiled-by/w:8605fe02-d9f6-4a9a-88bb-b85f159a0105/). Foundational pre-2021 papers remain necessary because they established the first successful bulk-silicon writing routes: extreme-NA solid-immersion focusing in 2017 and nonlinear in-chip laser lithography in 2017 provided the benchmark that later 2021–2026 work tries to simplify, scale, and validate [[11.1]](https://consensus.app/papers/chanal-fedorov-crossing-the-threshold-of-ultrafast-laser-writing/w:bd501d79-eddc-4d7a-8f24-680ce3c7ebaf/) [[11.2]](https://consensus.app/papers/chanal-fedorov-crossing-the-threshold-of-ultrafast-laser-writing/w:bd501d79-eddc-4d7a-8f24-680ce3c7ebaf/) [[12.1]](https://consensus.app/papers/tokel-turnalı-inchip-microstructures-and-photonic-devices/w:07af98fa-8703-4f2c-a923-e29a34ffbdac/) [[12.2]](https://consensus.app/papers/tokel-turnalı-inchip-microstructures-and-photonic-devices/w:07af98fa-8703-4f2c-a923-e29a34ffbdac/).

For Chapter 6, the most defensible synthesis is that five fronts matter most: validated multiscale modeling; in-situ and nondestructive observability; real manufacturing scale-up evidence; AI/ML and control that is actually demonstrated rather than proposed; and emerging heterogeneous photonic platforms that could absorb or benefit from laser processing [[2.2]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[3.2]](https://consensus.app/papers/ye-miao-advances-in-in-situ-monitoring-of-ultrafast-laser/w:64340331-a613-45f3-8cc0-d1446658ef90/) [[4.2]](https://consensus.app/papers/lim-xing-semiconductor-wafer-singulation-technological/w:53b54e09-31f1-433b-a522-5b3f40adf4e4/) [[3.3]](https://consensus.app/papers/ye-miao-advances-in-in-situ-monitoring-of-ultrafast-laser/w:64340331-a613-45f3-8cc0-d1446658ef90/) [[13.1]](https://consensus.app/papers/xin-lu-wavelengthaccurate-and-waferscale-process-for/w:5f2e06b6-7386-4a2e-83a7-59e5794244a2/). Across these fronts, the evidence is strongest for semiconductor interaction physics and process-quality proxies, moderate for advanced packaging context and photonic integration pathways, and weakest for 300-mm ultrafast semiconductor machining, standardized reliability qualification, and live digital twins controlling real semiconductor laser tools [[2.3]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[14.1]](https://consensus.app/papers/wang-kuo-femtosecondlaser-wafer-slicing-of-ntype-4-hsic-in/w:339f7f82-3c78-44f3-85a8-779c11be8c53/) [[6.2]](https://consensus.app/papers/gourikutty-yang-throughglassviaenabled-3d-fanout-waferlevel/w:cae66ada-fc58-40ec-abd8-dc79b82dd49d/) [[15.1]](https://consensus.app/papers/liu-li-deep-neural-operator-enabled-digital-twin-modeling/w:2e7c8130-8e13-481f-bda4-da2050addb22/) [[16.1]](https://consensus.app/papers/hossain-artificial-intelligence-and-physicsinformed/w:8ec7dcb4-8416-481e-9c99-bc1a42921662/).

## 2. Methods

This review synthesizes recent 2021–2026 peer-reviewed papers and reviews retrieved from the Consensus corpus of more than 220 million research papers, spanning Semantic Scholar, PubMed, and additional scholarly sources.

It prioritizes semiconductor-specific studies on silicon, SiC, and GaAs, then adds transferable metrology, control, packaging, and photonic-integration papers only where they address a gap that semiconductor-only evidence does not yet fill.

Papers were grouped into five decision-relevant themes: interaction physics and modeling, metrology and monitoring, scale-up and manufacturing, AI/ML and control, and emerging photonic-integration opportunities.

Earlier papers were retained only when they anchor a 2021–2026 trajectory or define a capability threshold still referenced by newer work.

Searches emphasized recent experiments, validated models, wafer-scale demonstrations, and papers with concrete device, throughput, stress, loss, or reliability metrics.

| Retrieved | Eligible | Included |
|-----------|----------|----------|
| 723.8K | 528 | 100 | 

**Figure 1:** Search funnel for the included literature

The search combined semiconductor-writing, slicing, sensing, packaging, AI-control, lithium-niobate, and glass-interposer queries with citation-network expansion.

## 3. Results

### 3.1 Key Papers

A small set of papers anchors the present literature because they either establish the governing bottleneck or provide the sharpest recent route around it. For bulk silicon, the key anchors are the 2021 review of in-volume silicon writing challenges, the 2024 buried-silicon nanofabrication paper, and the 2025 plasma-seeded silicon writing study; for semiconductor wafer processing, the strongest anchors are the 2022–2026 SiC slicing/dicing and 2025 multiscale SiC modeling papers [[1.1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) [[17.1]](https://consensus.app/papers/sabet-ishraq-laser-nanofabrication-inside-silicon-with-spatial/w:80277643-44ab-46ec-82b9-ba15cbbbf7cb/) [[18.1]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/) [[19.1]](https://consensus.app/papers/wang-zhang-ultrafast-pulsed-laser-stealth-dicing-of-4hsic/w:4d31d3f7-4c6e-4acc-8570-c24e44484228/) [[2.1]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/).

| Paper | Summary |
|---|---|
| [[1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) | Defines bulk-silicon barriers and workaround space [[1.1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) |
| [[17]](https://consensus.app/papers/sabet-ishraq-laser-nanofabrication-inside-silicon-with-spatial/w:80277643-44ab-46ec-82b9-ba15cbbbf7cb/) | Demonstrates buried silicon nanostructures to 100 nm [[17.2]](https://consensus.app/papers/sabet-ishraq-laser-nanofabrication-inside-silicon-with-spatial/w:80277643-44ab-46ec-82b9-ba15cbbbf7cb/) |
| [[2]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) | Validated multiscale 4H-SiC interaction model [[2.4]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) |

**Figure 2:** Foundational recent papers anchoring this review

### 3.2 Key Figures

These figures matter because they show the field’s current ceiling: one maps experimentally validated processability in SiC slicing, one visualizes the threshold physics behind successful single-shot silicon modification, and one shows how buried silicon nanostructures are actually shaped and scaled [[20.1]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/) [[21.1]](https://consensus.app/papers/mareev-pushkin-singleshot-femtosecond-bulk-micromachining-of/w:dc85118a-3661-4473-bd04-81286da72e80/) [[17.2]](https://consensus.app/papers/sabet-ishraq-laser-nanofabrication-inside-silicon-with-spatial/w:80277643-44ab-46ec-82b9-ba15cbbbf7cb/). Together they clarify that future progress depends less on simply raising pulse energy and more on controlled localization, shaped beams, and validated process windows [[9.2]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[22.1]](https://consensus.app/papers/ganguly-sopeña-axiconlensdoublet-focusing-for-the-fabrication-of/w:82376b01-6490-49d9-9931-b0601144019b/) [[18.2]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/).

Processability map for laser slicing with the three theoretical thresholds. The colormap represents the normalized irradiance at the self-focusing depth. Optical microscope images at both low and high magnification show the surface texture of the sliced wafer under the corresponding conditions. Each image corresponds to the labeled notations within the colormap. [[20]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/)

*How to read: The colormap maps slicing conditions in pulse energy and self-focusing depth space. The inset images show the corresponding separated-wafer textures under different conditions.*
**Figure 3:** Processability map for femtosecond SiC wafer slicing

(a) Dependence of deposited energy density (DED) for the different probability of impact ionization α on fluence. Black points indicate the experimental values of DED. The horizontal dashed line marks the DED threshold, which is needed for Si crystal lattice melting and the vertical dashed line marks the fluence threshold, which is needed to achieve the DED threshold value. (b) Free electron density and mean thermal energy during the laser pulse action. The pulse intensity profile is shown as the dashed line. Pulse fluence corresponds to the threshold value of 0.073J/cm2. [[21]](https://consensus.app/papers/mareev-pushkin-singleshot-femtosecond-bulk-micromachining-of/w:dc85118a-3661-4473-bd04-81286da72e80/)

*How to read: Panel a plots deposited energy density against fluence for several model settings. Panel b tracks free-electron density and electron thermal energy during the pulse.*
**Figure 4:** Threshold energy deposition for bulk silicon modification

(a) Cross-sectional IR transmission image of the optical TSV modification fabricated with N = 20,000 pulses, at E = 18.5 µ J and d = 0.6 mm. (b)-(d) Reproducible optical TSV modifications (central part is shown only) characterized at different focusing depths of the imaging system. Inset represents the retrieved phase map, revealing a high positive index change for the laser-modified cylindrical region. (e) Lateral amplitude profile across the three produced structures. [[22]](https://consensus.app/papers/ganguly-sopeña-axiconlensdoublet-focusing-for-the-fabrication-of/w:82376b01-6490-49d9-9931-b0601144019b/)

*How to read: The panels compare cross-sectional and phase images of elongated buried silicon structures written with shaped infrared beams. Read from the cross-sections to the retrieved phase map.*
**Figure 5:** Ultra-high-aspect-ratio buried structures through silicon

### 3.3 Interaction Physics and Validation

Recent semiconductor-specific modeling is becoming genuinely multiscale. For 4H-SiC, a 2025 study coupled TTM, Fokker–Planck, ablation deformation, and MD, reproducing single-pulse ablation with less than 29% deviation from experiment, which is unusually strong validation for this field [[2.4]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[2.3]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[2.5]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/). A 2026 SiC slicing study linked Kerr self-focusing descriptors directly to separation stress and surface texture, giving a processability map rather than only a qualitative mechanism [[20.2]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/) [[20.3]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/) [[20.4]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/).

Silicon results are more mixed. Mid-IR single-shot bulk modification at 4.6 µm was reported with estimated deposited energy density above the fusion threshold and microvoid-like morphology tracked by third-harmonic imaging [[21.1]](https://consensus.app/papers/mareev-pushkin-singleshot-femtosecond-bulk-micromachining-of/w:dc85118a-3661-4473-bd04-81286da72e80/) [[21.2]](https://consensus.app/papers/mareev-pushkin-singleshot-femtosecond-bulk-micromachining-of/w:dc85118a-3661-4473-bd04-81286da72e80/) [[21.3]](https://consensus.app/papers/mareev-pushkin-singleshot-femtosecond-bulk-micromachining-of/w:dc85118a-3661-4473-bd04-81286da72e80/). But a 2026 direct comparison at 1.4 and 4 µm found similar maximum plasma densities around 10^20 cm^-3 and no permanent internal structuring under sub-200-fs excitation, concluding that wavelength scaling alone does not solve the silicon writing problem [[9.3]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[9.4]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[9.2]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/). Newer work therefore shifts toward temporal and plasma-assisted strategies: femtosecond pre-pulse plasma seeding enabled ~1 µm isotropic buried silicon modifications and rewritable photonic functions, while picosecond double pulses and shaped pseudo-Bessel beams improved repeatability, aspect ratio, and index change [[18.3]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/) [[18.1]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/) [[18.4]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/) [[23.1]](https://consensus.app/papers/blothe-joseph-internal-silicon-laser-processing-with-picosecond/w:007be767-a443-4a63-8f06-ce24aaa732d9/) [[24.1]](https://consensus.app/papers/ganguly-sopeña-ultrahighaspectratio-structures-through-silicon/w:193df4fa-08ff-4c0c-ba8f-b7fb367c51ea/) [[24.2]](https://consensus.app/papers/ganguly-sopeña-ultrahighaspectratio-structures-through-silicon/w:193df4fa-08ff-4c0c-ba8f-b7fb367c51ea/).

### 3.4 Metrology, Manufacturing, and Intelligent Control

| Dimension | Direct semiconductor evidence | Transferable method | Industry/integration context | Citations |
|---|---|---|---|---|
| Lattice/stress observables | Raman maps residual stress and disorder in SiC and silicon | Raman is ex-situ or near-line, not live lattice imaging | Useful for qualification | [[14.1]](https://consensus.app/papers/wang-kuo-femtosecondlaser-wafer-slicing-of-ntype-4-hsic-in/w:339f7f82-3c78-44f3-85a8-779c11be8c53/) [[14.2]](https://consensus.app/papers/wang-kuo-femtosecondlaser-wafer-slicing-of-ntype-4-hsic-in/w:339f7f82-3c78-44f3-85a8-779c11be8c53/) [[25.1]](https://consensus.app/papers/blothe-alberucci-transverse-inscription-of-silicon-waveguides-by/w:e432c911-657b-4738-9458-98cba5376536/) [[26.1]](https://consensus.app/papers/wang-yu-curved-waveguides-in-silicon-written-by-a-shaped/w:c9a45225-aa4b-4213-bb87-1d36bfc6b2ee/) |
| Subsurface/plasma observables | Infrared microscopy and luminescence resolve buried microplasmas in silicon | THG and coherent imaging are strong candidates | Mostly lab instrumentation | [[18.5]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/) [[9.5]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[27.1]](https://consensus.app/papers/ganguly-grojo-single‐lens-counter‐focused-ultrashort-laser/w:f10b5aa8-907c-4ae1-83c2-935227d6f808/) [[28.1]](https://consensus.app/papers/yu-liu-realtime-depth-monitoring-of-airfilm-cooling-holes/w:c2547942-02c4-41b9-a382-67cf72e6419a/) |
| Acoustic/optical emissions | AE and OE detect regime changes in fs machining | Good for transferable online monitoring | Not direct lattice state | [[29.1]](https://consensus.app/papers/yildirim-insitu-procesmonitoring-van-femtoseconde/w:f20de109-e8fa-400a-b666-88a8b0e182e3/) [[29.2]](https://consensus.app/papers/yildirim-insitu-procesmonitoring-van-femtoseconde/w:f20de109-e8fa-400a-b666-88a8b0e182e3/) [[30.1]](https://consensus.app/papers/yildirim-nagarajan-development-of-a-multisensor-system-for-insitu/w:378198b9-755e-42c4-a5ba-41e67c03002f/) [[30.2]](https://consensus.app/papers/yildirim-nagarajan-development-of-a-multisensor-system-for-insitu/w:378198b9-755e-42c4-a5ba-41e67c03002f/) |
| Closed-loop control | Real-time fs-LIBS stopped milling at layer transitions in 14±2 ms | Validated on multilayer metals, not semiconductor wafers | Strong proof of architecture | [[31.1]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/) [[31.2]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/) [[31.3]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/) |
| 300-mm reality | 300-mm evidence is in photonic-device integration, not ultrafast wafer machining | — | Full-wafer laser-device fabrication and flip-chip attach exist | [[32.1]](https://consensus.app/papers/koninck-caër-gaas-nanoridge-laser-diodes-fully-fabricated-in-a/w:956b9f32-1c29-40ca-9caf-62cfef24cfcb/) [[32.2]](https://consensus.app/papers/koninck-caër-gaas-nanoridge-laser-diodes-fully-fabricated-in-a/w:956b9f32-1c29-40ca-9caf-62cfef24cfcb/) [[33.1]](https://consensus.app/papers/marinins-hänsch-waferscale-hybrid-integration-of-inp-dfb-lasers-on/w:8af2e3ca-68d3-40e5-868a-5b7fcc05df8e/) [[33.2]](https://consensus.app/papers/marinins-hänsch-waferscale-hybrid-integration-of-inp-dfb-lasers-on/w:8af2e3ca-68d3-40e5-868a-5b7fcc05df8e/) |

Monitoring capability is advancing faster than direct state observability. Semiconductor papers directly observe buried microplasmas with ultrafast infrared microscopy, luminescence microscopy, and THG-based signals, but these methods mainly reconstruct excitation and morphology rather than instantaneous lattice order [[18.6]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/) [[9.5]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[21.4]](https://consensus.app/papers/mareev-pushkin-singleshot-femtosecond-bulk-micromachining-of/w:dc85118a-3661-4473-bd04-81286da72e80/). Raman is the most common semiconductor-relevant structural probe in recent dicing and writing studies, revealing residual stress, amorphous Si/C, and phase-separated damage layers in SiC and modified phases in silicon [[34.1]](https://consensus.app/papers/cai-ding-damage‐free-full‐thickness-dicing-of-ultra‐thin/w:a647efc4-0116-4337-8ca3-faccc56f83d0/) [[14.2]](https://consensus.app/papers/wang-kuo-femtosecondlaser-wafer-slicing-of-ntype-4-hsic-in/w:339f7f82-3c78-44f3-85a8-779c11be8c53/) [[35.1]](https://consensus.app/papers/geng-shao-slicing-of-4h‐sic-wafers-combining-ultrafast-laser/w:e1ec83d4-74da-4caf-9b74-ab42393224dd/) [[26.1]](https://consensus.app/papers/wang-yu-curved-waveguides-in-silicon-written-by-a-shaped/w:c9a45225-aa4b-4213-bb87-1d36bfc6b2ee/).

OCT/coherent imaging evidence is presently mostly transferable rather than semiconductor-specific. Coherent interferometric depth monitoring reached 11.7 µm resolution and compensated plasma-induced optical-thickness errors during femtosecond drilling, showing what an inline stop-on-breakthrough architecture can look like [[28.1]](https://consensus.app/papers/yu-liu-realtime-depth-monitoring-of-airfilm-cooling-holes/w:c2547942-02c4-41b9-a382-67cf72e6419a/) [[28.2]](https://consensus.app/papers/yu-liu-realtime-depth-monitoring-of-airfilm-cooling-holes/w:c2547942-02c4-41b9-a382-67cf72e6419a/) [[28.3]](https://consensus.app/papers/yu-liu-realtime-depth-monitoring-of-airfilm-cooling-holes/w:c2547942-02c4-41b9-a382-67cf72e6419a/). Acoustic and optical-emission multisensor systems also show real utility: AE frequency bands correlated with focal position, speed, and ablation/melting regimes, while FPGA or microcontroller implementations enabled real-time defect flags or stop commands [[29.1]](https://consensus.app/papers/yildirim-insitu-procesmonitoring-van-femtoseconde/w:f20de109-e8fa-400a-b666-88a8b0e182e3/) [[29.3]](https://consensus.app/papers/yildirim-insitu-procesmonitoring-van-femtoseconde/w:f20de109-e8fa-400a-b666-88a8b0e182e3/) [[36.1]](https://consensus.app/papers/žurić-brenner-realtime-defect-detection-through-lateral/w:d1797c1f-aa97-4879-b60e-b634d242e088/) [[31.4]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/).

### Results Timeline

Research since 2021 has moved from threshold physics toward manufacturable control architectures.

- **2017**
  - 2 papers: [[11]](https://consensus.app/papers/chanal-fedorov-crossing-the-threshold-of-ultrafast-laser-writing/w:bd501d79-eddc-4d7a-8f24-680ce3c7ebaf/) [[12]](https://consensus.app/papers/tokel-turnalı-inchip-microstructures-and-photonic-devices/w:07af98fa-8703-4f2c-a923-e29a34ffbdac/)
- **2021**
  - 1 paper: [[1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/)
- **2022**
  - 1 paper: [[19]](https://consensus.app/papers/wang-zhang-ultrafast-pulsed-laser-stealth-dicing-of-4hsic/w:4d31d3f7-4c6e-4acc-8570-c24e44484228/)
- **2024**
  - 2 papers: [[15]](https://consensus.app/papers/liu-li-deep-neural-operator-enabled-digital-twin-modeling/w:2e7c8130-8e13-481f-bda4-da2050addb22/) [[17]](https://consensus.app/papers/sabet-ishraq-laser-nanofabrication-inside-silicon-with-spatial/w:80277643-44ab-46ec-82b9-ba15cbbbf7cb/)
- **2025**
  - 6 papers: [[2]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[4]](https://consensus.app/papers/lim-xing-semiconductor-wafer-singulation-technological/w:53b54e09-31f1-433b-a522-5b3f40adf4e4/) [[7]](https://consensus.app/papers/hu-zhu-integrated-electrooptics-on-thinfilm-lithium/w:b10b2403-d067-482c-bafe-951bb9092869/) [[8]](https://consensus.app/papers/sopeña-wang-enhanced-reliability-and-precision-for-internal/w:e1ccf447-056e-46be-8af7-fc2fcc6de34c/) [[13]](https://consensus.app/papers/xin-lu-wavelengthaccurate-and-waferscale-process-for/w:5f2e06b6-7386-4a2e-83a7-59e5794244a2/) [[18]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/)
- **2026**
  - 8 papers: [[3]](https://consensus.app/papers/ye-miao-advances-in-in-situ-monitoring-of-ultrafast-laser/w:64340331-a613-45f3-8cc0-d1446658ef90/) [[5]](https://consensus.app/papers/sun-zhao-artificial-intelligence-in-laser-processing-a/w:977075fa-ad1f-4db3-99ec-22a4c34b35c8/) [[6]](https://consensus.app/papers/gourikutty-yang-throughglassviaenabled-3d-fanout-waferlevel/w:cae66ada-fc58-40ec-abd8-dc79b82dd49d/) [[9]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[10]](https://consensus.app/papers/chambonneau-blothe-extreme-optical-nonlinearities-unveiled-by/w:8605fe02-d9f6-4a9a-88bb-b85f159a0105/) [[14]](https://consensus.app/papers/wang-kuo-femtosecondlaser-wafer-slicing-of-ntype-4-hsic-in/w:339f7f82-3c78-44f3-85a8-779c11be8c53/) [[16]](https://consensus.app/papers/hossain-artificial-intelligence-and-physicsinformed/w:8ec7dcb4-8416-481e-9c99-bc1a42921662/) [[20]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/)
**Figure 6:** Timeline of this literature; larger markers indicate more citations

The arc is clear: 2021–2022 papers mostly established bottlenecks and first workable semiconductor routes; 2023–2024 emphasized slicing, nanostructuring, and integration platforms; 2025–2026 shifted toward validated multiscale models, plasma-assisted writing, multisensor monitoring, and more explicit discussion of scale-up limits [[1.1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) [[19.1]](https://consensus.app/papers/wang-zhang-ultrafast-pulsed-laser-stealth-dicing-of-4hsic/w:4d31d3f7-4c6e-4acc-8570-c24e44484228/) [[17.2]](https://consensus.app/papers/sabet-ishraq-laser-nanofabrication-inside-silicon-with-spatial/w:80277643-44ab-46ec-82b9-ba15cbbbf7cb/) [[2.1]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[3.4]](https://consensus.app/papers/ye-miao-advances-in-in-situ-monitoring-of-ultrafast-laser/w:64340331-a613-45f3-8cc0-d1446658ef90/).

### Top Contributors

Based on this corpus, the most visible contributors are clustered around silicon in-volume writing and lithium-niobate integrated photonics, ranked by appearance count and citation count within these included papers.

| Type | Name | Papers |
|------|------|--------|
| Author | David Grojo | [[10]](https://consensus.app/papers/chambonneau-blothe-extreme-optical-nonlinearities-unveiled-by/w:8605fe02-d9f6-4a9a-88bb-b85f159a0105/) [[18]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/) [[9]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[24]](https://consensus.app/papers/ganguly-sopeña-ultrahighaspectratio-structures-through-silicon/w:193df4fa-08ff-4c0c-ba8f-b7fb367c51ea/) [[23]](https://consensus.app/papers/blothe-joseph-internal-silicon-laser-processing-with-picosecond/w:007be767-a443-4a63-8f06-ce24aaa732d9/) [[1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) |
| Author | Maxime Chambonneau | [[10]](https://consensus.app/papers/chambonneau-blothe-extreme-optical-nonlinearities-unveiled-by/w:8605fe02-d9f6-4a9a-88bb-b85f159a0105/) [[24]](https://consensus.app/papers/ganguly-sopeña-ultrahighaspectratio-structures-through-silicon/w:193df4fa-08ff-4c0c-ba8f-b7fb367c51ea/) [[23]](https://consensus.app/papers/blothe-joseph-internal-silicon-laser-processing-with-picosecond/w:007be767-a443-4a63-8f06-ce24aaa732d9/) [[1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) [[30]](https://consensus.app/papers/yildirim-nagarajan-development-of-a-multisensor-system-for-insitu/w:378198b9-755e-42c4-a5ba-41e67c03002f/) |
| Author | Ya Cheng | [[37]](https://consensus.app/papers/zhao-lin-lowloss-thinfilm-periodically-poled-lithium/w:bc3f1a3e-8c89-47da-99bd-b099b18a450d/) [[38]](https://consensus.app/papers/chen-liu-ultrahighspeed-highresolution-laser-lithography/w:1d5938b4-4777-44c5-84ff-7ca9e4748cfa/) [[39]](https://consensus.app/papers/huang-chen-progress-on-ultrafast-laser-lithography-of/w:d7ad1d9d-07c5-4cdd-9f02-6fcc50c3f3cc/) [[40]](https://consensus.app/papers/xie-fang-recent-development-in-integrated-lithium-niobate/w:b1d18ab4-499f-43dd-a33f-694dc3b753bb/) |
| Journal | *Nature Communications* | [[10]](https://consensus.app/papers/chambonneau-blothe-extreme-optical-nonlinearities-unveiled-by/w:8605fe02-d9f6-4a9a-88bb-b85f159a0105/) [[18]](https://consensus.app/papers/wang-das-inchip-critical-plasma-seeds-for-laser-writing-of/w:199528b2-9d9c-4797-b6fa-32ade64712cc/) [[41]](https://consensus.app/papers/li-vezzoli-ultrafast-switching-of-optical-properties-in-a/w:44cb6c31-ac08-4122-a3f8-5c337d2fb832/) [[17]](https://consensus.app/papers/sabet-ishraq-laser-nanofabrication-inside-silicon-with-spatial/w:80277643-44ab-46ec-82b9-ba15cbbbf7cb/) |
| Journal | *Laser `&` Photonics Review* | [[3]](https://consensus.app/papers/ye-miao-advances-in-in-situ-monitoring-of-ultrafast-laser/w:64340331-a613-45f3-8cc0-d1446658ef90/) [[25]](https://consensus.app/papers/blothe-alberucci-transverse-inscription-of-silicon-waveguides-by/w:e432c911-657b-4738-9458-98cba5376536/) [[2]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) |
| Journal | *Journal of Manufacturing Processes* | [[19]](https://consensus.app/papers/wang-zhang-ultrafast-pulsed-laser-stealth-dicing-of-4hsic/w:4d31d3f7-4c6e-4acc-8570-c24e44484228/) [[20]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/) [[2]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) |

**Figure 7:** Authors and journals appearing most in the corpus

## 4. Discussion

The best-supported claims in this corpus come from three kinds of evidence: replicated physical bottlenecks in buried-semiconductor writing, quantitatively validated SiC slicing models, and application-level demonstrations with explicit metrics such as stress, roughness, loss, efficiency, or response latency [[25.2]](https://consensus.app/papers/blothe-alberucci-transverse-inscription-of-silicon-waveguides-by/w:e432c911-657b-4738-9458-98cba5376536/) [[2.3]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[34.2]](https://consensus.app/papers/cai-ding-damage‐free-full‐thickness-dicing-of-ultra‐thin/w:a647efc4-0116-4337-8ca3-faccc56f83d0/) [[37.1]](https://consensus.app/papers/zhao-lin-lowloss-thinfilm-periodically-poled-lithium/w:bc3f1a3e-8c89-47da-99bd-b099b18a450d/) [[31.2]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/). Silicon interaction papers now converge that simple femtosecond focusing is usually self-limited, and that progress comes from spatiotemporal shaping, longer pulses, burst modes, or plasma seeding rather than brute-force fluence scaling [[10.2]](https://consensus.app/papers/chambonneau-blothe-extreme-optical-nonlinearities-unveiled-by/w:8605fe02-d9f6-4a9a-88bb-b85f159a0105/) [[9.6]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[42.1]](https://consensus.app/papers/wang-sopeña-burst-mode-enabled-ultrafast-laser-inscription/w:182ec222-89cf-4cc1-bd41-c9df02df49da/) [[23.1]](https://consensus.app/papers/blothe-joseph-internal-silicon-laser-processing-with-picosecond/w:007be767-a443-4a63-8f06-ce24aaa732d9/) [[27.2]](https://consensus.app/papers/ganguly-grojo-single‐lens-counter‐focused-ultrashort-laser/w:f10b5aa8-907c-4ae1-83c2-935227d6f808/).

The weakest part of the evidence base is manufacturing readiness. Recent reviews repeatedly state that much of SiC and semiconductor laser slicing remains lab scale, with major gaps in large-diameter throughput, universal recipes across anisotropy and doping, and real-time adaptive control [[43.1]](https://consensus.app/papers/özel-ince-laser-processing-methods-in-precision-silicon/w:fafec3af-a88c-4e38-b005-aa7ae50fcdaf/) [[43.2]](https://consensus.app/papers/özel-ince-laser-processing-methods-in-precision-silicon/w:fafec3af-a88c-4e38-b005-aa7ae50fcdaf/) [[43.3]](https://consensus.app/papers/özel-ince-laser-processing-methods-in-precision-silicon/w:fafec3af-a88c-4e38-b005-aa7ae50fcdaf/) [[44.1]](https://consensus.app/papers/li-wang-micronanoscale-laser-subsurface-vertical/w:8bc83c06-f87c-4825-8504-8230170c09f3/). This is especially important because 300-mm numbers exist mainly for adjacent integration contexts—GaAs nano-ridge laser fabrication in a CMOS pilot line and 300-mm flip-chip laser bonding—not for ultrafast semiconductor machining itself [[32.1]](https://consensus.app/papers/koninck-caër-gaas-nanoridge-laser-diodes-fully-fabricated-in-a/w:956b9f32-1c29-40ca-9caf-62cfef24cfcb/) [[32.3]](https://consensus.app/papers/koninck-caër-gaas-nanoridge-laser-diodes-fully-fabricated-in-a/w:956b9f32-1c29-40ca-9caf-62cfef24cfcb/) [[33.1]](https://consensus.app/papers/marinins-hänsch-waferscale-hybrid-integration-of-inp-dfb-lasers-on/w:8af2e3ca-68d3-40e5-868a-5b7fcc05df8e/) [[33.2]](https://consensus.app/papers/marinins-hänsch-waferscale-hybrid-integration-of-inp-dfb-lasers-on/w:8af2e3ca-68d3-40e5-868a-5b7fcc05df8e/).

AI/ML evidence also needs careful separation. Predictive simulators and ANN optimizers are now experimentally validated for ablation or groove-quality prediction, including silicon or SiC-relevant cases, but full semiconductor digital twins with online sensing, state assimilation, and autonomous parameter updates remain mostly framework-level or transferable from additive manufacturing [[45.1]](https://consensus.app/papers/tani-kobayashi-ultrafast-laser-ablation-simulator-using-deep/w:1ecd2d59-b553-4848-aea4-9ea35845e19b/) [[45.2]](https://consensus.app/papers/tani-kobayashi-ultrafast-laser-ablation-simulator-using-deep/w:1ecd2d59-b553-4848-aea4-9ea35845e19b/) [[46.1]](https://consensus.app/papers/li-ren-optimization-of-femtosecond-laser-processing/w:70c24472-5ea8-49a0-8b5e-a1be284751a4/) [[15.2]](https://consensus.app/papers/liu-li-deep-neural-operator-enabled-digital-twin-modeling/w:2e7c8130-8e13-481f-bda4-da2050addb22/) [[16.1]](https://consensus.app/papers/hossain-artificial-intelligence-and-physicsinformed/w:8ec7dcb4-8416-481e-9c99-bc1a42921662/). By contrast, closed-loop action is real when the control target is simpler: fs-LIBS stopped multilayer ablation within 14±2 ms, proving that sensor-classifier-actuator loops can already operate at useful timescales [[31.4]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/) [[31.1]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/) [[31.2]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/).

Finally, emerging photonic-integration papers broaden the opportunity space but not equally. Thin-film lithium niobate, lithium tantalate, and photonic wire bonding already show wafer-scale or volume-manufacturable integrated photonics with low loss and high density, so they are strong application pull for ultrafast micro/nanofabrication and laser-enabled mask writing or prototyping [[38.1]](https://consensus.app/papers/chen-liu-ultrahighspeed-highresolution-laser-lithography/w:1d5938b4-4777-44c5-84ff-7ca9e4748cfa/) [[37.1]](https://consensus.app/papers/zhao-lin-lowloss-thinfilm-periodically-poled-lithium/w:bc3f1a3e-8c89-47da-99bd-b099b18a450d/) [[47.1]](https://consensus.app/papers/younesi-käsebier-fabrication-of-lowloss-lithium-niobate-on/w:a3b64d81-880f-4503-befa-f346582c834a/) [[48.1]](https://consensus.app/papers/wang-li-lithium-tantalate-photonic-integrated-circuits-for/w:500a18f5-ee4d-4e28-b779-e6c77a9b8848/) [[49.1]](https://consensus.app/papers/franken-cheng-highpower-and-narrowlinewidth-laser-on-thinfilm/w:359a8f6a-c319-43ca-a692-e22211d0b2ea/). Glass interposers and TGV-based co-packaged optics are also maturing as packaging platforms, but most evidence there concerns electrical-optical package performance rather than ultrafast-laser semiconductor processing itself [[6.3]](https://consensus.app/papers/gourikutty-yang-throughglassviaenabled-3d-fanout-waferlevel/w:cae66ada-fc58-40ec-abd8-dc79b82dd49d/) [[6.2]](https://consensus.app/papers/gourikutty-yang-throughglassviaenabled-3d-fanout-waferlevel/w:cae66ada-fc58-40ec-abd8-dc79b82dd49d/) [[50.1]](https://consensus.app/papers/chen-gao-review-of-glass-substrates-for-copackaged-optics/w:267f365c-9ebc-44d8-919e-e5d409cc18c5/).

| Claim | Evidence Strength | Reasoning | Papers |
|---|---|---|---|
| Buried semiconductor writing is fundamentally limited by nonlinear propagation and plasma effects, requiring shaped or multi-timescale strategies. | Evidence strength: Strong (9/10) | Repeated across reviews, silicon experiments, and counterexamples. | [[1.1]](https://consensus.app/papers/chambonneau-grojo-in‐volume-laser-direct-writing-of/w:9075fcf1-6a16-4576-a57e-0d4ba7e91f53/) [[10.1]](https://consensus.app/papers/chambonneau-blothe-extreme-optical-nonlinearities-unveiled-by/w:8605fe02-d9f6-4a9a-88bb-b85f159a0105/) [[9.2]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[23.2]](https://consensus.app/papers/blothe-joseph-internal-silicon-laser-processing-with-picosecond/w:007be767-a443-4a63-8f06-ce24aaa732d9/) |
| Multiscale modeling for SiC has reached useful experimental validation. | Evidence strength: Strong (8/10) | One strong validated model plus convergent processability studies. | [[2.4]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[2.3]](https://consensus.app/papers/zhao-han-innovative-multiscale-simulation-with-experimental/w:e30f3841-9913-493e-84c3-45c627f62b3d/) [[20.2]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/) |
| In-situ monitoring can infer regime, depth, defects, or layer transition, but rarely the instantaneous lattice state. | Evidence strength: Moderate (7/10) | Multiple sensing modalities work, but direct lattice observability is still scarce. | [[3.2]](https://consensus.app/papers/ye-miao-advances-in-in-situ-monitoring-of-ultrafast-laser/w:64340331-a613-45f3-8cc0-d1446658ef90/) [[29.1]](https://consensus.app/papers/yildirim-insitu-procesmonitoring-van-femtoseconde/w:f20de109-e8fa-400a-b666-88a8b0e182e3/) [[28.2]](https://consensus.app/papers/yu-liu-realtime-depth-monitoring-of-airfilm-cooling-holes/w:c2547942-02c4-41b9-a382-67cf72e6419a/) [[51.1]](https://consensus.app/papers/inoue-tkachenko-interplay-of-thermal-and-nonthermal-effects-in/w:ec92455f-9fd1-461d-8b02-6d4aa81cac9f/) |
| Closed-loop AI control is already demonstrated for some laser micromachining tasks. | Evidence strength: Moderate (6/10) | Real validation exists, but mostly in transferable rather than semiconductor-wafer systems. | [[31.1]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/) [[31.5]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/) [[36.1]](https://consensus.app/papers/žurić-brenner-realtime-defect-detection-through-lateral/w:d1797c1f-aa97-4879-b60e-b634d242e088/) |
| 300-mm ultrafast semiconductor wafer machining with measured wafer-level yield is established. | Evidence strength: Weak (1/10) | Corpus gives 300-mm integration context, not direct ultrafast machining proof. | [[32.1]](https://consensus.app/papers/koninck-caër-gaas-nanoridge-laser-diodes-fully-fabricated-in-a/w:956b9f32-1c29-40ca-9caf-62cfef24cfcb/) [[33.1]](https://consensus.app/papers/marinins-hänsch-waferscale-hybrid-integration-of-inp-dfb-lasers-on/w:8af2e3ca-68d3-40e5-868a-5b7fcc05df8e/) [[4.3]](https://consensus.app/papers/lim-xing-semiconductor-wafer-singulation-technological/w:53b54e09-31f1-433b-a522-5b3f40adf4e4/) |

**Figure 8:** Key claims and supporting evidence in this corpus

## 5. Conclusion

The 2021–2026 literature shows a field moving from proof-of-possibility to proof-of-control, but only in selected subproblems. The best-supported future prospects are not generic “scaling up,” but specific advances in validated multiscale process maps, multimodal observability, and platform-targeted integration opportunities in silicon photonics, SiC wafering, thin-film lithium niobate, and glass-based co-packaged optics [[20.4]](https://consensus.app/papers/kang-lim-selffocusing-control-for-depthprecise-wafer/w:ab831a1a-fd47-4e0d-a003-3bb549a40d4c/) [[3.5]](https://consensus.app/papers/ye-miao-advances-in-in-situ-monitoring-of-ultrafast-laser/w:64340331-a613-45f3-8cc0-d1446658ef90/) [[52.1]](https://consensus.app/papers/churaev-wang-a-heterogeneously-integrated-lithium/w:16827bac-45a4-49db-8703-e37cfcdf0c07/) [[6.4]](https://consensus.app/papers/gourikutty-yang-throughglassviaenabled-3d-fanout-waferlevel/w:cae66ada-fc58-40ec-abd8-dc79b82dd49d/).

### Research Gaps

The coverage landscape is uneven: silicon and SiC interaction physics are dense, but industrial-scale qualification, direct subsurface state sensing, and semiconductor-specific intelligent control are sparse. The matrix below maps where recent work clusters and where evidence remains thin.

| | Validated Models | Subsurface State | Wafer Scale | Closed Loop | Reliability |
|---|---|---|---|---|---|
| Bulk Silicon |  |  |  |  |  |
| SiC Slicing |  |  |  |  |  |
| GaAs Writing |  |  |  |  |  |
| In-Situ Sensing |  |  |  |  |  |
| AI Control |  |  |  |  |  |

The most striking gap is the absence of direct evidence for 300-mm ultrafast semiconductor machining with measured wafer-level yield, even though adjacent 300-mm integration ecosystems are clearly advancing [[32.1]](https://consensus.app/papers/koninck-caër-gaas-nanoridge-laser-diodes-fully-fabricated-in-a/w:956b9f32-1c29-40ca-9caf-62cfef24cfcb/) [[33.2]](https://consensus.app/papers/marinins-hänsch-waferscale-hybrid-integration-of-inp-dfb-lasers-on/w:8af2e3ca-68d3-40e5-868a-5b7fcc05df8e/). A second gap is observability: papers can image buried plasmas, stress, or morphology, but production-compatible direct lattice-state monitoring is still largely limited to facility-grade pump–probe experiments rather than inline tools [[9.5]](https://consensus.app/papers/xie-ganguly-persistence-of-selflimited-conditions-in-bulk/w:52109247-282e-4a8a-ac6b-97b693d1e374/) [[51.1]](https://consensus.app/papers/inoue-tkachenko-interplay-of-thermal-and-nonthermal-effects-in/w:ec92455f-9fd1-461d-8b02-6d4aa81cac9f/) [[53.1]](https://consensus.app/papers/puerto-solis-dynamics-of-phase-transformations-in-si-and-ge/w:4b465172-d3da-4f44-87d2-4a5763c58414/). A third gap is control maturity: semiconductor-relevant ML prediction exists, and transferable closed-loop stops exist, but online digital twins that assimilate semiconductor process data and update recipes on production tools remain largely conceptual [[46.1]](https://consensus.app/papers/li-ren-optimization-of-femtosecond-laser-processing/w:70c24472-5ea8-49a0-8b5e-a1be284751a4/) [[31.1]](https://consensus.app/papers/jaio-ramónconde-mldriven-material-recognition-and-closedloop/w:aadfcffb-7a18-4ae1-9c77-6756a459e9c2/) [[15.3]](https://consensus.app/papers/liu-li-deep-neural-operator-enabled-digital-twin-modeling/w:2e7c8130-8e13-481f-bda4-da2050addb22/).

### Open Research Questions

Three questions dominate the next phase of the field.

| Question | Why |
|---|---|
| **Which inline sensor combination can directly reconstruct buried semiconductor structural state, not only plasma or stress proxies?** | Current sensing is strongest for plasma, depth, and residual stress, but weak for real-time lattice-state observability needed for robust closed-loop control. |
| **What process architecture can translate lab-scale SiC and silicon process windows into high-throughput wafer-scale manufacturing with quantified yield?** | Reviews repeatedly identify scale, anisotropy, throughput, and recipe transfer as the main barriers to industrial adoption. |
| **Can physics-informed digital twins for semiconductor laser processing be validated on real tools with online updates and reliability endpoints?** | Existing twin work is mostly surrogate or framework-level, leaving a major gap between prediction and deployed manufacturing control. |

In short, Chapter 6 should argue that the field’s future depends less on discovering new laser effects than on making buried-state control measurable, scalable, and manufacturable.
 
_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at https://consensus.app. © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._
 
## References
 
`1.` Chambonneau M, Grojo D, Tokel O, Ilday FÖ, Tzortzakis S, Nolte S. In‐Volume Laser Direct Writing of Silicon—Challenges and Opportunities. *Laser & Photonics Review.* 2021;15:2100140. doi:10.1002/lpor.202100140
 
> [1.1] The physical mechanisms inhibiting sufficient energy deposition inside silicon with femtosecond laser pulses are reviewed in this article as well as the strategies established so far for bypassing these limitations. (Abstract)
 
> [1.2] However, challenges remain for devising an equivalent technique in crystalline silicon which is the backbone material of the semiconductor industry. (Abstract)
 
`2.` Zhao J, Han XH, Dong F, Liu S. Innovative multiscale simulation with experimental validation of ultrafast laser processing in silicon carbide (4H-SiC). *Journal of Manufacturing Processes.* 2025;137:252-262. doi:10.1016/j.jmapro.2025.02.002
 
> [2.1] This study explores the femtosecond laser ablation mechanism of silicon carbide(4H-SiC), a material renowned for its exceptional hardness and challenging machinability. (Abstract)
 
> [2.2] Combining multiscale simulation techniques with experimental approaches, the ablation process induced by a single femtosecond laser pulse on 4H-SiC was successfully replicated. (Abstract)
 
> [2.3] The FEM results demonstrated a deviation of <29 % from experimental data. (Abstract)
 
> [2.4] A multi-physics finite element method (FEM) model was developed, integrating the two-temperature model (TTM), the Fokker-Planck equation, and an ablation deformation framework. (Abstract)
 
> [2.5] Simulation results showed strong agreement with experimental observations, validating the models and offering a robust theoretical foundation for semiconductor laser processing. (Abstract)
 
`3.` Ye Z, Miao W, Wang S, et al. Advances in In Situ Monitoring of Ultrafast Laser Subtractive Processing: From Process‐State Sensing to Quality Control. *Laser & Photonics Review.* 2026. doi:10.1002/lpor.71917
 
> [3.1] Ultrafast laser processing can sometimes suffer from quality instability, making reliable in situ process monitoring necessary. (Abstract)
 
> [3.2] Major sensing approaches, including spectroscopic and photodetector‐based monitoring, acoustic sensing, coherent imaging, and ultrafast spatiotemporal imaging, are then evaluated based on their observable quantities, capabilities, and application boundaries. (Abstract)
 
> [3.3] Recent advances in multimodal fusion, intelligent state reconstruction, quality prediction and physics‐informed data‐driven control are further discussed. (Abstract)
 
> [3.4] To address this gap, this Review establishes a framework that explicitly links quality degradation, state sensing, task‐oriented monitoring and quality control in ultrafast laser processing. (Abstract)
 
> [3.5] Future developments will rely on robust sensing, low‐dimensional state representation and real‐time closed‐loop architectures, enabling a transition from empirical parameter optimization towards intelligent and adaptive ultrafast laser manufacturing. (Abstract)
 
`4.` Lim DK, Xing F, Vempaty VRSP, et al. Semiconductor wafer singulation: technological advancements and emerging trends. *Critical reviews in solid state and materials sciences/CRC critical reviews in solid state and materials sciences.* 2025;51:705-745. doi:10.1080/10408436.2025.2578023
 
> [4.1] Abstract Semiconductor wafer dicing technologies have advanced significantly to meet the demands of device miniaturization, multilayer interconnects, and emerging applications in diverse wafer materials, including silicon, III-V semiconductors, and silicon-on-insulator (SOI) structures. (Abstract)
 
> [4.2] The capabilities and limitations of each method are evaluated in terms of defect profiles, throughput, die strength, scribe width, and adaptability to scribe lane complexity. (Abstract)
 
> [4.3] The review also explores the potential of hybrid dicing approaches and emerging solutions like femtosecond laser dicing and atomic layer etching for future wafer singulation, particularly in the context of 3D ICs, photonic integration, and heterogeneous packaging. (Abstract)
 
`5.` Sun C, Zhao JY, Cao KQ, Li RS, Jiang TF, Guo WB. Artificial Intelligence in Laser Processing: A Review of Monitoring, Prediction, and Optimization Approaches. *International Symposium on Computer Technology and Information Science (ISCTIS).* 2026. doi:10.1109/isctis70043.2026.11572564
 
> [5.1] This paper reviews recent AI-driven progress along four themes: the multi-modal sensor environment and the data it produces; deep-learning approaches to in-process defect identification and process-state classification; surrogate-model-based quality estimation coupled with intelligent and inverse parameter selection; and the integration of AI into Digital Twin architectures aimed at closed-loop, self-adjusting manufacturing. (Abstract)
 
`6.` Gourikutty SBN, Yang Z, Wu J, et al. Through-glass-via-enabled 3D fan-out wafer-level packaging for high-bandwidth co-packaged optical engines. *Advanced Photonics Nexus.* 2026;5:1-8. doi:10.1117/1.apn.5.3.036020
 
> [6.1] Fan-out wafer-level packaging (FOWLP) provides a scalable and cost-effective pathway for heterogeneous electronic–photonic integration in co-packaged optical systems. (Abstract)
 
> [6.2] Wafer-level electrical continuity, optical uniformity, thermo-mechanical behavior, and thermal cycling reliability are systematically evaluated, confirming robust manufacturability and reliability. (Abstract)
 
> [6.3] Comprehensive electromagnetic simulations and experimental measurements demonstrate that prefabricated TGVs offer superior high-frequency performance, combining low insertion loss, fine pitch, and high bandwidth density enabled by the ultra-low dielectric loss of glass substrates. (Abstract)
 
> [6.4] Together, these studies establish prefabricated TGV-enabled 3D FOWLP as a scalable and design-ready integration platform for next-generation high-bandwidth co-packaged optical systems. (Abstract)
 
`7.` Hu Y, Zhu D, Lu S, et al. Integrated electro-optics on thin-film lithium niobate. *Nature Reviews Physics.* 2025;7:237-254. doi:10.1038/s42254-025-00825-5
 
> [7.1] We discuss the accomplishments and prospects of integrated electro-optics enabled by the thin-film lithium niobate platform. (Abstract)
 
`8.` Sopeña P, Wang A, Ganguly N, Mouskeftaras A, Grojo D. Enhanced reliability and precision for internal laser processing of semiconductors using temporal domain strategies. *Nanoscale and Quantum Materials: From Synthesis and Laser Processing to Applications.* 2025;13352:17-17. doi:10.1117/12.3049658
 
> [8.1] Nonetheless, when translating these demonstrations from dielectrics to semiconductors (i.e. silicon Si or gallium arsenide GaAs), femtosecond pulses and conventional focusing configurations do not permit material modifications [3]. (Body)
 
`9.` Xie Q, Ganguly N, Sopeña P, Grojo D. Persistence of self-limited conditions in bulk silicon induced by mid-infrared femtosecond laser pulses. *Applied Physics Letters.* 2026;128:221105. doi:10.1063/5.0334492
 
> [9.1] However, the nonlinearities required for bulk-energy deposition also induce severe beam distortions, causing processing difficulties in the short-wave infrared domain. (Body)
 
> [9.2] In conclusion, our findings suggest that effective 3D structuring solutions applicable to Si will not emerge from wavelength scaling alone. (Body)
 
> [9.3] Under identical tight-focusing conditions, both wavelengths generate well-defined plasmas with similar maximum densities at  10²⁰ cm⁻³. (Body)
 
> [9.4] Despite these differences, it is worth noting that both wavelengths yield similar maximum free-carrier densities (~2.3 ± 0.2 × 10 20 cm⁻³), and no permanent modification is observed once the exciting beam is stopped. (Body)
 
> [9.5] PLEASE CITE THIS ARTICLE AS DOI: 10.1063/5.0334492 CC-BY used to quantify the characteristics of the generated microplasmas inside Si under identical probing conditions. (Body)
 
> [9.6] However, these studies consistently conclude that confined bulk modification in Si generally requires irradiation components extending in the picosecond timescale [14,15, 8]. (Body)
 
`10.` Chambonneau M, Blothe M, Fedorov VY, De Kernier ILC, Tzortzakis S, Nolte S. Extreme optical nonlinearities unveiled by ultrafast laser filamentation in semiconductors. *Nature Communications.* 2026;17:1701-1701. doi:10.1038/s41467-026-69530-w
 
> [10.1] Here, we demonstrate that filamentation universally dictates ultrashort laser pulse propagation in various semiconductors. (Abstract)
 
> [10.2] Ironically, as exemplified for Si, nonlinearities act as an efficient immune system that self-protects the material from internal permanent modifications. (Abstract)
 
`11.` Chanal M, Fedorov VY, Chambonneau M, Clady RGCR, Tzortzakis S, Grojo D. Crossing the threshold of ultrafast laser writing in bulk silicon. *Nature Communications.* 2017;8:773-773. doi:10.1038/s41467-017-00907-8
 
> [11.1] Here, we establish that it is because focusing with a maximum numerical aperture of about 1.5 with conventional schemes does not allow overcoming strong nonlinear and plasma effects in the pre-focal region. (Body)
 
> [11.2] By creating the conditions for an interaction with an extreme numerical aperture near 3 in a perfect spherical sample, repeatable femtosecond optical breakdown and controllable refractive index modifications are achieved inside silicon. (Abstract)
 
`12.` Tokel O, Turnalı A, Makey G, et al. In-chip microstructures and photonic devices fabricated by nonlinear laser lithography deep inside silicon. *Nature Photonics.* 2017;11:639-645. doi:10.1038/s41566-017-0004-4
 
> [12.1] Here, we demonstrate laser-based fabrication of complex 3D structures deep inside silicon using 1 µm-sized dots and rod-like structures of adjustable length as basic building blocks. (Abstract)
 
> [12.2] We exemplify a plethora of subsurface, i.e., "in-chip" microstructures for microfluidic cooling of chips, vias, MEMS, photovoltaic applications and photonic devices that match or surpass the corresponding state-of-the-art device performances. (Abstract)
 
`13.` Xin CJ, Lu S, Yang J, et al. Wavelength-accurate and wafer-scale process for nonlinear frequency mixers in thin-film lithium niobate. *Communications Physics.* 2025;8:136. doi:10.1038/s42005-025-02068-3
 
> [13.1] Recent advancements in thin-film lithium niobate (TFLN) photonics have led to a new generation of high-performance electro-optic devices, including modulators, frequency combs, and microwave-to-optical transducers. (Abstract)
 
`14.` Wang YC, Kuo JF, Chen Y, Cheng C. Femtosecond-laser wafer slicing of n-type 4 H-SiC in double-pulse MHz burst mode. *Applied Physics A.* 2026;132:93. doi:10.1007/s00339-025-09284-2
 
> [14.1] Raman measurements reveal a characteristic tension–compression residual-stress distribution, with tensile stress above and predominantly compressive stress below the lateral cracks; for example, at N = 2, the stresses are + 77.5 MPa (tension) and − 51.7 MPa (compression) at y = ± 4 μm. (Abstract)
 
> [14.2] Comparative Raman analysis of the two sliced surfaces further shows that laser-induced amorphous Si/C and lattice disorder accumulate mainly above the crack plane, leading to an asymmetry between the upper and lower halves of the specimen. (Abstract)
 
`15.` Liu N, Li X, Rajanna MR, et al. Deep neural operator enabled digital twin modeling for additive manufacturing. *Advances in Computational Science and Engineering.* 2024;2:174-201. doi:10.3934/acse.2024010
 
> [15.1] A digital twin (DT), with the components of a physics-based model, a data-driven model, and a machine learning (ML) enabled efficient surrogate, behaves as a virtual twin of the real-world physical process. (Abstract)
 
> [15.2] In this paper, we present a deep neural operator enabled computational framework of the DT for closed-loop feedback control of the L-PBF process. (Abstract)
 
> [15.3] In terms of Laser Powder Bed Fusion (L-PBF) based additive manufacturing (AM), a DT can predict the current and future states of the melt pool and the resulting defects corresponding to the input laser parameters, evolve itself by assimilating in-situ sensor data, and optimize the laser parameters to mitigate defect formation. (Abstract)
 
`16.` Hossain MM. Artificial Intelligence and Physics-Informed Machine Learning in Advanced Additive Manufacturing and Industrial Systems. *Pacific Journal of Advanced Engineering Innovations.* 2026;3:97-106. doi:10.70818/pjaei.v03i01.0275
 
> [16.1] AI using digital twins provides an extension of these capabilities that include real-time anomaly detection, adaptive parameter control, post-process quality assessment, predictive maintenance, and lifecycle optimization. (Abstract)
 
`17.` Sabet RA, Ishraq A, Saltık A, Bütün M, Tokel O. Laser nanofabrication inside silicon with spatial beam modulation and anisotropic seeding. *Nature Communications.* 2024;15:5786-5786. doi:10.1038/s41467-024-49303-z
 
> [17.1] Here, we overcome these challenges by exploiting spatially-modulated laser beams and anisotropic feedback from preformed subsurface structures, to establish controlled nanofabrication capability inside silicon. (Abstract)
 
> [17.2] We demonstrate buried nanostructures of feature sizes down to 100 ± 20 nm, with subwavelength and multi-dimensional control; thereby improving the state-of-the-art by an order-of-magnitude. (Abstract)
 
`18.` Wang A, Das A, Fedorov VY, Sopeña P, Tzortzakis S, Grojo D. In-chip critical plasma seeds for laser writing of reconfigurable silicon photonics systems. *Nature Communications.* 2025;16:6733-6733. doi:10.1038/s41467-025-61983-9
 
> [18.1] We show how critical density conditions can be used for extremely confined energy deposition with a synchronized writing irradiation and create ~ 1-µm-sized isotropic modifications inside silicon. (Abstract)
 
> [18.2] By creating an appropriate plasma seed, a remarkable finding of this work is that the resolution of the same writing pulse can be drastically improved. (Body)
 
> [18.3] To achieve highly localized and reliable processing, we create plasma seeds with tightly focused pre-ionizing femtosecond pulses. (Abstract)
 
> [18.4] Drastic improvement is also found on the material change controllability leading to unique demonstrations including rewritable optical memories (>100 writing/erasure cycles) and graded-index functionalities. (Abstract)
 
> [18.5] a Comparisons between ultrafast infrared microscopy images of produced microplasmas (grey background), and calculated distributions across the focus for the laser fluence (cyan background),the plasma density (blue background), and energy absorption (black background). (Body)
 
> [18.6] Fig. 3 Simulation and experimental evidences of the driving role of critical plasma fronts produced by femtosecond pre-pulses. (Body)
 
`19.` Wang L, Zhang C, Liu F, Zheng H, Cheng GJ. Ultrafast pulsed laser stealth dicing of 4H-SiC wafer: Structure evolution and defect generation. *Journal of Manufacturing Processes.* 2022;81:562-570. doi:10.1016/j.jmapro.2022.06.064
 
> [19.1] The structural evolution and defect formation mechanisms during stealth dicing of 4H-SiC with femtosecond and picosecond lasers were investigated. (Abstract)
 
`20.` Kang DH, Lim J, Rahman M, et al. Self-focusing control for depth-precise wafer slicing of 4H-SiC in femtosecond laser processing. *Journal of Manufacturing Processes.* 2026;177:47-67. doi:10.1016/j.jmapro.2026.09.054
 
> [20.1] Based on this relationship, we define a processability map in the pulse energy with self-focusing depth space over a normalized irradiance background. (Abstract)
 
> [20.2] Here, we systematically investigate Kerr-induced self-focusing using a femtosecond laser in 4H-SiC slicing by combining experiments, a semi-empirical analytical model, and numerical ray optics simulations. (Abstract)
 
> [20.3] We demonstrate that the interplay between pulse energy and processing depth governs the self-focusing behavior, which directly correlates with post-separation surface texture parameters and separation stress, thereby linking nonlinear beam propagation to slicing quality. (Abstract)
 
> [20.4] Within physically defined thresholds, the processability map directly connects laser parameters to separation stress and surface texture metrics, providing practical guidance for depth control beyond trial-and-error. (Abstract)
 
`21.` Mareev EI, Pushkin AV, Migal EA, Lvov KV, Stremoukhov SY, Potemkin FV. Single-shot femtosecond bulk micromachining of silicon with mid-IR tightly focused beams. *Scientific Reports.* 2022;12:7517-7517. doi:10.1038/s41598-022-11501-4
 
> [21.1] We estimated the deposited energy density as 6 kJ cm−3 inside silicon under tight focusing of mid‑IR femtosecond laser radiation, which exceeds the threshold value determined by the specific heat of fusion (~ 4 kJ cm−3). (Body)
 
> [21.2] Using third‑harmonic and near ‑IR microscopy, and molecular dynamics, we demonstrated that there is a low‑density region in the center of a micromodification, surrounded by a “ring” with higher density, that could be an evidence of its micro‑void structure. (Body)
 
> [21.3] The formation of created micromodification could be controlled in situ using third‑harmonic generation microscopy. (Body)
 
> [21.4] Thus, the creation of micromodification will lead to the appearance of the third harmonic signal, which serves as an indicator of successful bulk micromachining (see Fig. 2b). (Body)
 
`22.` Ganguly N, Sopeña P, Grojo D. Axicon-lens-doublet focusing for the fabrication of ultra-high-aspect-ratio structures through silicon with infrared ultrafast lasers. *Lasers and Photonics for Advanced Manufacturing.* 2024;13005:46-46. doi:10.1117/12.3017566
 
> [22.1] Although direct microexplosion and drilling remain inaccessible, our work evidences a novel self-induced percussion writing modality leading to the formation of uniform and reproducible elongated modifications with aspect ratios as high as ∼700, obtained without any relative motion of the beam focus. (Abstract)
 
`23.` Blothe M, Joseph J, Chambonneau M, Nolte S. Internal silicon laser processing with picosecond double pulses. *Optics Letters.* 2025;50:6650-6653. doi:10.1364/ol.575250
 
> [23.1] To overcome these limitations, we employ single-digit picosecond double pulses with picosecond pulse-to-pulse delays, enabling repeatable in-volume modifications. (Abstract)
 
> [23.2] Nonlinear propagation effects present major challenges for inscription inside silicon using ultrashort laser pulses. (Abstract)
 
`24.` Ganguly N, Sopeña P, Grojo D. Ultra-high-aspect-ratio structures through silicon using infrared laser pulses focused with axicon-lens doublets. *Light: Advanced Manufacturing.* 2024;5:1-1. doi:10.37188/lam.2024.022
 
> [24.1] Nonetheless, this work evidences higher energy densities than those previously achieved in semiconductors and a novel percussion writing modality to create structures in silicon with aspect ratios exceeding ~700 without any motion of the beam. (Abstract)
 
> [24.2] The permanent silicon modifications obtained by percussion writing are light-guiding structures according to a measured positive refractive index change exceeding 10 −2 . (Abstract)
 
`25.` Blothe M, Alberucci A, Alasgarzade N, Chambonneau M, Nolte S. Transverse Inscription of Silicon Waveguides by Picosecond Laser Pulses. *Laser & Photonics Review.* 2024;18:2400535. doi:10.1002/lpor.202400535
 
> [25.1] Pulses of 43 ps duration at 1.55 wavelength are used to transversely inscribe periodic structures with a pulse‐to‐pulse pitch of ≈2 . (Abstract)
 
> [25.2] [ 12,13] The combination of Kerr effect, multiphoton ionization, and plasma defocusing leads to filamentation and with this to intensity clamping, limiting the amount of deposited energy in the volume to levels below the modification threshold. (Body)
 
`26.` Wang X, Yu X, Berg MJ, et al. Curved waveguides in silicon written by a shaped laser beam. *Optics Express.* 2021;29:14201-14201. doi:10.1364/oe.419074
 
> [26.1] Raman spectroscopy measurements suggest the formation of inhomogeneous amorphous and polycrystalline phases in the laser-modified region. (Abstract)
 
`27.` Ganguly N, Grojo D, Sopeña P. Single‐Lens Counter‐Focused Ultrashort Laser Pulses for Enhanced Microplasma Formation Inside Silicon. *Laser & Photonics Review.* 2026. doi:10.1002/lpor.72115
 
> [27.1] We report on the achievement of near‐critical plasma densities reaching up to , a value inaccessible by conventional focusing. (Abstract)
 
> [27.2] The polarization‐dependent diffraction efficiency inherent to liquid‐crystal spatial light modulators (SLM) is exploited to create coaxial double‐focus laser beams. (Abstract)
 
`28.` Yu Y, Liu R, Xiao C, Xu P. Real-Time Depth Monitoring of Air-Film Cooling Holes in Turbine Blades via Coherent Imaging During Femtosecond Laser Machining. *Photonics.* 2025;12:668. doi:10.3390/photonics12070668
 
> [28.1] To tackle this issue, a spectrum-domain coherent imaging technique has been developed. (Abstract)
 
> [28.2] The system achieves a depth resolution of 11.7 μm through Fourier transform analysis of dynamic interference patterns. (Abstract)
 
> [28.3] Plasma generation during laser processing is investigated, with plasma density measurements providing optical thickness data for real-time compensation of depth measurement deviations. (Abstract)
 
`29.` Yildirim K. In-situ procesmonitoring van femtoseconde lasermicrobewerking. *Lirias.* 2026.
 
> [29.1] The results demonstrated strong correlations between AE signal characteristics and key laser parameters, such as pulse energy, scanning speed, and focal position. (Abstract)
 
> [29.2] The results highlighted the potential of OE-based monitoring for in situ process control and quality assurance. (Abstract)
 
> [29.3] ML-based feature importance analysis identified critical frequency bands (350, 469, 547, and 664 kHz) for detecting process instabilities and material removal regimes, including ablation and melting. (Abstract)
 
`30.` Yildirim K, Nagarajan B, Tjahjowidodo T, Castagne S. Development of a multi-sensor system for in-situ process monitoring of femtosecond laser micromachining. *The International Journal of Advanced Manufacturing Technology.* 2024;135:799-813. doi:10.1007/s00170-024-14580-x
 
> [30.1] This paper describes the development of a multi-sensor system for monitoring FLµM using a structure-borne acoustic emission (AE) sensor together with an off-axis optical emission (OE) sensor. (Abstract)
 
> [30.2] The results highlight a significant correlation between the monitoring signals, process parameters, and the machined groove morphology. (Abstract)
 
`31.` Jaio AL, Ramón-Conde Í, Beldarrain O, Mandayo GG, Olaizola SM, Rodríguez A. ML-driven material recognition and closed-loop control in femtosecond laser micromachining via LIBS. *Journal of Physics: Photonics.* 2026;8:035012-035012. doi:10.1088/2515-7647/ae8492
 
> [31.1] This closed-loop LIBS-assisted approach achieved reliable layer discrimination and process stoppage within 14 ± 2 ms, limiting substrate damage without compromising process efficiency. (Body)
 
> [31.2] 3.3.Systemlatencyandclosed-loopresponse As shown in figure 12, the system exhibits a mean total response time of 14.15 ± 1.87 ms across 20 inde- pendent runs. (Body)
 
> [31.3] Direct morphological and chem- ical validation (SEM/EDAX) confirmed that this sub-pass response accurately halts the ablation mid- trajectory precisely at the target interface. (Body)
 
> [31.4] Upon detecting a layer transition, the system commu- nicates directly with the laser controller, issuing an immediate stop command. (Body)
 
> [31.5] The system achieved a stable latency of (14 ± 2) ms, which, while precluding pulse-to-pulse control at 200 kHz, is significantly faster than the ∼76 ms duration of a single scanning pass. (Body)
 
`32.` De Koninck Y, Caër C, Yudistira D, et al. GaAs nano-ridge laser diodes fully fabricated in a 300-mm CMOS pilot line. *Nature.* 2025;637:63-69. doi:10.1038/s41586-024-08364-2
 
> [32.1] In this paper, we exploit the III-V nano-ridge engineering concept to demonstrate, to the best of our knowledge, the first full wafer-scale growth and fabrication of electrically pumped GaAsbased lasers on standard 300 mm (001) Si wafers, entirely in a CMOS pilot manufacturing line. (Body)
 
> [32.2] Wafer-scale laser characterisation was carried out using a 300-mm semi-automated wafer probe station outfitted with a temperature controller and a MMF to collect the laser emission, enabling the measurement of thousands of devices on a single wafer at high throughput. (Body)
 
> [32.3] Using on-wafer GaAs nano-ridge p-i-n monitor photodetectors for wafer-scale measurements, more than 300 nano-ridge devices were found to lase around 1020 nm wavelength in continuous-wave operation at room temperature, with threshold currents as low as 5 mA, slope efficiencies as high as 0.5 W/A, and up to 1.75 mW total emitted optical power. (Body)
 
`33.` Marinins A, Hänsch S, Şar H, et al. Wafer-Scale Hybrid Integration of InP DFB Lasers on Si Photonics by Flip-Chip Bonding with sub-300nm Alignment Precision. *IEEE Journal of Selected Topics in Quantum Electronics.* 2022;29:1-11. doi:10.1109/jstqe.2022.3223641
 
> [33.1] InP DFB lasers are flip-chip bonded to 300 mm Si photonic wafers using a pick-and-place tool with an advanced vision system, realizing high-precision and high-throughput passive assembly. (Abstract)
 
> [33.2] By careful co-design of the InP-Si Photonics electrical, optical and mechanical interface, as well as dedicated alignment fiducials, sub-300 nm post-bonding alignment precision is realized in a 25 s cycle time. (Abstract)
 
`34.` Cai S, Ding Y, Ding M, et al. Damage‐Free Full‐Thickness Dicing of Ultra‐Thin GaAs Wafers Using a Femtosecond Laser with Low Residual Stress. *Advanced Science.* 2025;13:e15347-e15347. doi:10.1002/advs.202515347
 
> [34.1] The residual stress in the laser-processed regions was analyzed via Raman spectroscopy using a 532 nm laser. (Methods)
 
> [34.2] An average sidewall roughness (Sa) of 1.205 µm is achieved when cutting a 112 µm-thick GaAs wafer. (Abstract)
 
`35.` Geng W, Shao Q, Pei YL, et al. Slicing of 4H‐SiC Wafers Combining Ultrafast Laser Irradiation and Bandgap‐Selective Photo‐Electrochemical Exfoliation. *Advanced Materials Interfaces.* 2023;10:2300200. doi:10.1002/admi.202300200
 
> [35.1] By combining light‐absorption measurements, micro‐Raman, and micro‐photoluminescence characterizations, it is found that the damage layer formed inside 4H‐SiC after femtosecond‐laser irradiation consists of amorphous silicon and amorphous carbon. (Abstract)
 
`36.` Žurić M, Brenner A. Real-time defect detection through lateral monitoring of secondary process emissions during ultrashort pulse laser microstructuring. *Optical Engineering.* 2022;61:1-16. doi:10.1117/1.oe.61.9.094101
 
> [36.1] Furthermore, the possibility of online process control was demonstrated by transferring the analysis algorithms to a field programmable gate array (FPGA) and implementing a real-time defect detection and feedback to the user. (Abstract)
 
`37.` Zhao G, Lin J, Gao R, et al. Low-loss thin-film periodically poled lithium niobate waveguides fabricated by femtosecond laser photolithography. *Optics Letters.* 2025;50:4310-4313. doi:10.1364/ol.565825
 
> [37.1] The propagation loss reaches 0.11 dB/cm, representing a two-fold improvement in PPLNOI waveguides [25]. (Body)
 
`38.` Chen J, Liu Z, Song L, Sun C, Wang G, Cheng Y. Ultra-high-speed high-resolution laser lithography for lithium niobate integrated photonics. *Frontiers in Ultrafast Optics: Biomedical, Scientific, and Industrial Applications XXIII.* 2023;12411:19-19. doi:10.1117/12.2657586
 
> [38.1] Aiming at high-throughput manufacturing of the PIC devices and systems, we have developed an ultra-high-speed high-resolution laser lithography fabrication system employing a high-repetition-rate femtosecond laser and a high-speed polygon laser scanner, by which a lithography fabrication efficiency of 4.8 cm2/h has been achieved at a spatial resolution of 200 nm. (Abstract)
 
`39.` Huang J, Chen J, Liu Z, et al. Progress on ultrafast laser lithography of large-scale lithium niobate integrated photonics. *Chinese Science Bulletin (Chinese Version).* 2023. doi:10.1360/tb-2023-0860
 
`40.` Xie Z, Fang B, Lin J, et al. Recent development in integrated Lithium niobate photonics. *Advances in Physics: X.* 2024;9:2322739. doi:10.1080/23746149.2024.2322739
 
`41.` Li Y, Vezzoli S, Klee T, et al. Ultrafast switching of optical properties in a doped semiconductor by intense femtosecond laser pulses. *Light: Science & Applications.* 2026;15:336. doi:10.1038/s41377-026-02346-x
 
`42.` Wang A, Sopeña P, Grojo D. Burst mode enabled ultrafast laser inscription inside gallium arsenide. *International Journal of Extreme Manufacturing.* 2022;4:045001-045001. doi:10.1088/2631-7990/ac8fc3
 
> [42.1] However, we show that the difficulty can be circumvented by burst-mode irradiation. (Abstract)
 
`43.` Özel T, Ince FD. Laser Processing Methods in Precision Silicon Carbide Wafer Exfoliation: A Review. *Journal of Manufacturing and Materials Processing.* 2025;10:2. doi:10.3390/jmmp10010002
 
> [43.1] The review reveals that much of the cutting-edge research is conducted at the lab scale. (Body)
 
> [43.2] There is a gap in studies that rigorously address the challenges of scaling these technologies for high-volume, large-diameter (e.g., 200 mm) SiC wafer production while maintaining cost-effectiveness and throughput. (Body)
 
> [43.3] Given the anisotropic properties and defect sensitivity of SiC, tailoring laser-material interaction models to different polytypes and doping levels through advanced simulations and experimental validation will be essential to enable the development of optimized and scalable exfoliation techniques. (Body)
 
`44.` Li H, Wang H, Li Y, et al. Micro-nanoscale laser subsurface vertical modification of 4H-SiC semiconductor materials: mechanisms, processes, and challenges. *Discover Nano.* 2025;20:116-116. doi:10.1186/s11671-025-04309-4
 
> [44.1] Additionally, addressing issues such as uneven light absorption caused by crystal growth defects that affect slicing quality, future efforts should focus on developing intelligent optimization systems based on online detection technology to achieve real-time and precise control of the laser modification process. (Body)
 
`45.` Tani S, Kobayashi Y. Ultrafast laser ablation simulator using deep neural networks. *Scientific Reports.* 2022;12:5837-5837. doi:10.1038/s41598-022-09870-x
 
> [45.1] Here we show that an ultrafast laser ablation simulator can be realized using deep neural networks. (Abstract)
 
> [45.2] The simulator successfully predicted their depth profiles after irradiation by a number of pulses, even though the neural networks were trained using single-shot datasets. (Abstract)
 
`46.` Li C, Ren W, Wang J. Optimization of femtosecond laser processing parameters of SiC using ANN-NSGA-II. *Modelling and Simulation in Materials Science and Engineering.* 2024;32:055014-055014. doi:10.1088/1361-651x/ad48a0
 
> [46.1] Other experiments verify the accuracy of the model, and the average error in the model’s predictions is around 5%. (Abstract)
 
`47.` Younesi M, Käsebier T, Elmanov I, et al. Fabrication of low-loss lithium niobate on insulator waveguides on the wafer scale [Invited]. *Optical Materials Express.* 2025;15:299. doi:10.1364/ome.540146
 
> [47.1] We report on the wafer scale fabrication of single-mode low-loss lithium niobate on insulator waveguides utilizing a chemically amplified resist and an optimized dry etching method. (Abstract)
 
`48.` Wang C, Li Z, Riemensberger J, et al. Lithium tantalate photonic integrated circuits for volume manufacturing. *Nature.* 2024;629:784-790. doi:10.1038/s41586-024-07369-1
 
> [48.1] We show that LiTaO3 can be etched to create low-loss (5.6 dB m-1) PICs using a deep ultraviolet (DUV) stepper-based manufacturing process7. (Abstract)
 
`49.` Franken CAA, Cheng R, Powell KB, et al. High-power and narrow-linewidth laser on thin-film lithium niobate enabled by photonic wire bonding. *APL Photonics.* 2025;10:026107. doi:10.1063/5.0231827
 
> [49.1] This work verifies photonic wire bonding as a viable integration solution for high performance on-chip lasers, opening the path to system level upscaling and Watt-level output powers. (Abstract)
 
`50.` Chen X, Gao B, Sheng Z, Wu X, Xue H, Xue H. Review of glass substrates for co-packaged optics: fabrication and performance of integrated electro-optical structures. *Advanced Photonics Nexus.* 2026;5:1-22. doi:10.1117/1.apn.5.3.034003
 
> [50.1] TGV+RDL structures achieve bandwidths up to 110 GHz, with RDL line densities exceeding 500 lines/mm at 2 μm line/space. (Abstract)
 
`51.` Inoue I, Tkachenko V, Kubota Y, et al. Interplay of thermal and nonthermal effects in x-ray-induced ultrafast melting. *Physical review. B./Physical review. B.* 2024;110:L100102. doi:10.1103/physrevb.110.l100102
 
> [51.1] X-ray laser-induced structural changes in silicon undergoing femtosecond melting have been investigated by using an x-ray pump-x-ray probe technique. (Abstract)
 
`52.` Churaev M, Wang RN, Riedhauser A, et al. A heterogeneously integrated lithium niobate-on-silicon nitride photonic platform. *Nature Communications.* 2023;14:3499-3499. doi:10.1038/s41467-023-39047-7
 
> [52.1] Using this approach we demonstrate several key applications, thus providing a scalable, foundry-ready solution to complex LiNbO3 integrated photonic circuits. (Abstract)
 
`53.` Puerto D, Solis J, Siegel J. Dynamics of phase transformations in Si and Ge upon strong excitation with UV femtosecond laser pulses. *Applied Surface Science.* 2024;666:160372-160372. doi:10.1016/j.apsusc.2024.160372
 
> [53.1] To this end, we have employed fs-resolved optical microscopy with a probe wavelength of 800 nm to study the reflectivity evolution of the irradiated surface over a temporal window ranging from 100 fs up to 20 ns. (Abstract)

