from adapt5 import *
c=get('make_doc.py')
c=c.replace('Ref4_','Ref5_').replace('Section4_', 'Section5_').replace('Refs4','Refs5').replace('Tab4_', 'Tab5_')
c=between(c,'def nobreak','def mark',r'''def nobreak(t):
 t=re.sub(r'(?<=[\d）⁴⁸⁹⁰]) (?=(?:MHz|kHz|Hz|meV|K|nm|mm|μm|cm|m|MPa|Pa|J|N|min|s|dB|pT|nT|ppm|X切)(?:[^A-Za-z]|$))','\u00a0',t)
 t=t.replace(' ± ','\u00a0±\u00a0').replace(' × ','\u00a0×\u00a0').replace('10 000','10\u00a0000')
 return t
def team(r,sz=8.5):
 fnt(r,sz,'黑体','Arial',True,'075242')
 r._r.get_or_add_rPr().append(el('shd',val='clear',fill='D7F2E5'))
 return r
''')
c=c.replace("author='引文核对',initials='核'","author='本组资料' if i[0]=='G' else '引文核对',initials='组' if i[0]=='G' else '核'")
c=c.replace("   r=mark(p.add_run(flag(i)),flags[i]['status']=='待补',8 if istbl else 8.5)","   r=(team(p.add_run(flag(i)),8 if istbl else 8.5) if i[0]=='G' else mark(p.add_run(flag(i)),flags[i]['status']=='待补',8 if istbl else 8.5))")
c=between(c,"   varpat=", "def para():",r'''   bits=re.split(r'([⁻⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉]+)',nobreak(part))
   for j,v in enumerate(bits):
    if not v:continue
    if j%2:
     top=v[0] in '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'
     r=make(v.translate(str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉','−01234567890123456789')))
     if top:r.font.superscript=True
     else:r.font.subscript=True
    else:make(v)
''')
c=c.replace('widths={1:[98,118,86,147.35],2:[83,97,157,112.35],3:[89,92,155,113.35]}[tno]','widths={1:[75,100,143,131.35],2:[86,99,136,128.35]}[tno]')
c=between(c,"   if tno==1 and i>0", " return tb", """   if tno==1 and i>0 and j==2:
    breakat=cells[j].index('<')
    output(p,cells[j][:breakat],'td')
    p.add_run().add_break()
    output(p,cells[j][breakat:],'td')
   else:output(p,cells[j],'th' if i==0 else 'td')
""")
c=c.replace(" mark(h.add_run('待补')"," team(h.add_run('本组 G'),8.5)\n fnt(h.add_run('  工艺与数据    '),8.5,'宋体','Arial',False,'556978')\n mark(h.add_run('待补')")
c=c.replace("  缺直接证据     ","  缺直接证据    ").replace("  有出处，需核实口径","  需核实口径").replace("综述第四章  |  关键技术与装备支撑","综述第五章  |  典型应用与工程验证")
c=between(c,"  if t.startswith(('系列化装备可'", " elif tp=='caption':", """ elif tp=='figure':
  pp=para();pp.alignment=PA.CENTER
  pf=pp.paragraph_format;pf.first_line_indent=Pt(0);pf.keep_with_next=True
  pf.keep_together=True;pf.space_after=Pt(0);pf.space_before=Pt(4);pf.line_spacing=1
  shape=pp.add_run().add_picture(str(figbase.with_suffix('.png')),width=Pt(447.0))
  dp=shape._inline.docPr;dp.set('name','图5-1 三类异质器件剖面');dp.set('descr','三幅剖面分别标出铟柱与探测层的连接界面、盖板与围框的封焊区、镀膜玻璃的分割区及有效通光区域。')
  p=caption(t);pair(p,'Fig5_1',18);p.paragraph_format.space_after=Pt(1.0);p.paragraph_format.space_before=Pt(1)
""")
c=between(c,"props.title=", "props.author=", """props.title='第5章 '+title
props.subject='红外焦平面、射频微系统、特种光传感元件及光子集成制造'
""")
c=c.replace("props.comments='黄色标注需要补充直接证据，蓝色标注需要核对测量条件或适用范围。'", "props.comments='绿色G为本项目组相关的工艺与数据。黄色Q为尚需补充的直接证据，蓝色Q为已有出处但需复核的事项。'")
c=c.replace(" doc.add_paragraph(style=", " doc.add_paragraph(style=")
c=c.replace("def header():", """def header():""")
c=c.replace("  p=heading(t);pair(p,'Section5_'+t[2],int(t[2]))", "  p=heading(t);pair(p,'Section5_'+t[2],int(t[2]))")
c=c.replace(" pf.space_after=Pt(5);pf.space_before=Pt(3.2);pf.keep_together=True"," pf.space_after=Pt(5);pf.space_before=Pt(3.2);pf.keep_together=True")
put('make_doc.py',c)

