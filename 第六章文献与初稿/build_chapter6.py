from docx import Document
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from docx.shared import Pt
from pathlib import Path
import re

base = Path(r"D:\综述-三要素")
outdir = base / "第六章文献与初稿"
template = base / "第三章_激光加工三要素控制逻辑_扩展重写版.docx"
md_path = outdir / "第六章初稿.md"
out_docx = outdir / "第六章初稿_匹配第三章样式.docx"

text = md_path.read_text(encoding='utf-8')
lines = text.splitlines()

doc = Document(str(template))
# Retain section properties, headers, footers, styles, numbering and theme from the chapter 3 reference.
body = doc._body._element
for child in list(body):
    if child.tag.endswith('sectPr'):
        continue
    body.remove(child)

# Keep the third-chapter visual style while updating the running header for this chapter.
for section in doc.sections:
    for p in section.header.paragraphs:
        if p.text.strip():
            if p.runs:
                p.runs[0].text = '综述第六章  |  面临的挑战与未来展望'
                for run in p.runs[1:]:
                    run.text = ''
            else:
                p.add_run('综述第六章  |  面临的挑战与未来展望')

# Helpers
def add_run_text(p, s, bold=False, size=None):
    r = p.add_run(s)
    r.bold = bold
    if size:
        r.font.size = Pt(size)
    return r

def add_body(s):
    p = doc.add_paragraph(style='Normal')
    p.paragraph_format.widow_control = True
    add_run_text(p, s)
    return p

def add_heading(s, level=1):
    p = doc.add_paragraph(style=f'Heading {level}')
    add_run_text(p, s, bold=True)
    return p

def add_title(s):
    p = doc.add_paragraph(style='Title')
    p.alignment = 1
    p.paragraph_format.space_after = Pt(13)
    r = p.add_run(s)
    r.bold = True
    r.font.size = Pt(17)
    return p

for line in lines:
    line = line.strip()
    if not line:
        continue
    if line.startswith('# '):
        add_title(line[2:].strip())
    elif line.startswith('## '):
        add_heading(line[3:].strip(), 1)
    elif re.match(r'^\[\d+\]', line):
        # The chapter's new reference list is added after the main text.
        add_body(line)
    else:
        add_body(line)

# Add an appendix-like reference section using the verified new records.
add_heading('本章新增参考文献', 1)
refs = [
'[83] 车林林, 陈秋, 李碧雪, 等. 12 inch碳化硅晶体激光切片技术研究（特邀）[J]. 中国激光, 2025, 52(18): 1803033. DOI:10.3788/CJL250962.',
'[84] Cheng Q, Liu F, Liu B, et al. Pump–probe study of the spatiotemporally coupled electron-lattice interaction in 4H-SiC during picosecond laser processing[J]. Optics & Laser Technology, 2026, 204: 116256. DOI:10.1016/j.optlastec.2026.116256.',
'[85] Ye Z, Miao W, Wang S, et al. Advances in In Situ Monitoring of Ultrafast Laser Subtractive Processing: From Process-State Sensing to Quality Control[J]. Laser & Photonics Reviews, 2026. DOI:10.1002/lpor.71917.',
'[86] Huang J, Luo G, Zhang S, et al. Unmasking 3D nanostructures in heterogeneously integrated devices using ultrafast optoacoustic volumetric imaging[J]. Optics & Laser Technology, 2026, 203: 115716. DOI:10.1016/j.optlastec.2026.115716.',
'[87] Bae J, Hyun M, Hong J, et al. Single-shot reflectometric monitoring of silicon melting in nanosecond laser annealing[J]. Optics & Laser Technology, 2026, 204: 116845. DOI:10.1016/j.optlastec.2026.116845.',
'[88] Chen H, Lee S, Kang M, et al. Comprehensive Structural and Interfacial Characterization of Laser-Sliced SiC Wafers[J]. Materials, 2025, 18(24): 5615. DOI:10.3390/ma18245615.',
'[89] Holder D, Buser M, Weber R, et al. Micron-precision depth control in automated volumetric laser ablation with ultrashort laser pulses[J]. Scientific Reports, 2026, 16: 37998. DOI:10.1038/s41598-026-79064-2.',
'[90] Larrañaga-Jaio A, Ramon-Conde I, Beldarrain O, et al. ML-driven material recognition and closed-loop control in femtosecond laser micromachining via LIBS[J]. Journal of Physics: Photonics, 2026, 8(3): 035012. DOI:10.1088/2515-7647/ae8492.',
'[91] Mosser L, Geiskopf F, Barbé L, et al. Monitoring of ultrashort pulse laser surface texturing using spectroscopy and deep learning model[J]. Journal of Manufacturing Processes, 2026, 174: 735-749. DOI:10.1016/j.jmapro.2026.07.013.',
'[92] Jwad T, Gaddam A, Penchev P, et al. In-line spectroscopic scatterometry-based monitoring with data-driven analysis for high-quality laser surface texturing[J]. Journal of Materials Processing Technology, 2026, 350: 119261. DOI:10.1016/j.jmatprotec.2026.119261.',
'[93] Cai S, Ding Y, Ding M, et al. Damage-Free Full-Thickness Dicing of Ultra-Thin GaAs Wafers Using a Femtosecond Laser with Low Residual Stress[J]. Advanced Science, 2026, 13(7): e15347. DOI:10.1002/advs.202515347.',
'[94] Fan Z, Zhang P, Hu B. Laser-Assisted Wafering of 4H-SiC: From Subsurface Modification and Crack Coalescence to Controlled Separation[J]. Materials, 2026, 19(21): 4688. DOI:10.3390/ma19214688.',
'[95] Gourikutty SBN, Yang Z, Wu J, et al. Through-glass-via-enabled 3D fan-out wafer-level packaging for high-bandwidth co-packaged optical engines[J]. Advanced Photonics Nexus, 2026, 5(3): 036020. DOI:10.1117/1.apn.5.3.036020.',
'[96] Xin C J, Lu S, Yang J, et al. Wavelength-accurate and wafer-scale process for nonlinear frequency mixers in thin-film lithium niobate[J]. Communications Physics, 2025, 8: 136. DOI:10.1038/s42005-025-02068-3.',
'[97] Zhao G, Lin J, Gao R, et al. Low-loss thin-film periodically poled lithium niobate waveguides fabricated by femtosecond laser photolithography[J]. Optics Letters, 2025, 50: 4310-4313. DOI:10.1364/OL.565825.',
'[98] Song H, Li C Q, Nie Y L, et al. Scalable 3D hybrid integrated photonic computing chiplets[J]. Nature Communications, 2026. DOI:10.1038/s41467-026-79044-0.',
'[99] Wang A, Huang Y, Zhao Y, et al. 336 Gbps silicon photodetector with a low-loss fan-out wafer-level heterogeneous redistribution layer[J]. Advanced Photonics Nexus, 2026, 5(3): 036017. DOI:10.1117/1.apn.5.3.036017.',
'[100] Liu N, Li X, Rajanna M R, et al. Deep neural operator enabled digital twin modeling for additive manufacturing[J]. Advances in Computational Science and Engineering, 2024, 2(3): 174-201. DOI:10.3934/acse.2024010.',
'[101] Zheng R, Wang M, Liu Y, et al. Novel coupling model with experimental validation for realistic femtosecond laser processing of 4H-SiC[J]. Optics & Laser Technology, 2026, 204: 116521. DOI:10.1016/j.optlastec.2026.116521.',
'[102] Chohan J S, Hussein A H, Patel D S, et al. High-Efficiency Laser-Assisted Manufacturing of Silicon Carbide Wafers and Components: A Critical Review[J]. Engineering Reports, 2026, 8(11). DOI:10.1002/eng2.71134.',
'[103] Guo A, Chen J, Jia W, et al. Femtosecond laser surface modification of silicon carbide: A review of interaction mechanisms, structural regulation, and functional applications[J]. Surfaces and Interfaces, 2026, 99: 110778. DOI:10.1016/j.surfin.2026.110778.',
'[104] Sun C, Zhao JY, Cao KQ, et al. Artificial Intelligence in Laser Processing: A Review of Monitoring, Prediction, and Optimization Approaches[C]. International Symposium on Computer Technology and Information Science (ISCTIS), 2026. DOI:10.1109/ISCTIS70043.2026.11572564.',
'[105] Xie Q, Ganguly N, Sopeña P, et al. Persistence of self-limited conditions in bulk silicon induced by mid-infrared femtosecond laser pulses[J]. Applied Physics Letters, 2026, 128: 221105. DOI:10.1063/5.0334492.',
'[106] Chambonneau M, Blothe M, Fedorov VY, et al. Extreme optical nonlinearities unveiled by ultrafast laser filamentation in semiconductors[J]. Nature Communications, 2026, 17: 1701. DOI:10.1038/s41467-026-69530-w.',
'[107] Wang A, Das A, Fedorov VY, et al. In-chip critical plasma seeds for laser writing of reconfigurable silicon photonics systems[J]. Nature Communications, 2025, 16: 6733. DOI:10.1038/s41467-025-61983-9.',
'[108] Sabet RA, Ishraq A, Saltık A, et al. Laser nanofabrication inside silicon with spatial beam modulation and anisotropic seeding[J]. Nature Communications, 2024, 15: 5786. DOI:10.1038/s41467-024-49303-z.',
'[109] Wang L F, Zhang C, Liu F, et al. Ultrafast pulsed laser stealth dicing of 4H-SiC wafer: structure evolution and defect generation[J]. Journal of Manufacturing Processes, 2022, 81: 562-570. DOI:10.1016/j.jmapro.2022.06.064.'
]
for ref in refs:
    p = add_body(ref)
    for run in p.runs:
        run.font.size = Pt(10.5)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_together = True

# Keep headings with the next paragraph in the rendered output.
for p in doc.paragraphs:
    if p.style.name.startswith('Heading'):
        p.paragraph_format.keep_with_next = True

# Core properties
props = doc.core_properties
props.title = '第6章 面临的挑战与未来展望'
props.subject = '半导体异质集成高精度三维激光冷加工综述'
props.author = '工作稿'
doc.save(str(out_docx))
print(out_docx)
