from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.patches import Rectangle,Polygon,PathPatch,Ellipse, FancyBboxPatch
from matplotlib.path import Path as Curve
from matplotlib import font_manager as fm
from PIL import Image
from xml.etree import ElementTree as ET
import re
# Claim and design: three schematic sections connect a local interface to the adjacent functional area.
# No quantitative scale, process parameters or beam directions. Editable type and vector geometry.
o=Path('../../第五章文献与初稿');o.mkdir(exist_ok=True)
stem=o/'图5-1_三类异质器件的局部加工区与邻近功能区'
font='C:/Windows/Fonts/msyh.ttc'
bold='C:/Windows/Fonts/msyhbd.ttc'
fm.fontManager.addfont(font);fm.fontManager.addfont(bold)
rcParams.update({'svg.fonttype':'none','pdf.fonttype':42,'font.family':'Microsoft YaHei','axes.unicode_minus':False,'svg.hashsalt':'5struct','lines.solid_capstyle':'round','lines.solid_joinstyle':'round'})
W=450;H=149
fig=plt.figure(figsize=(W/72,H/72),facecolor='white')
ax=fig.add_axes((0,0,1,1),xlim=(0,W),ylim=(H,0),frameon=False)
ax.set_axis_off()
ink='#18354a';muted='#485f70';edge='#486981';sub='#dbe8f2';sem='#94becf';semi='#b8dce2';pad='#dfb66a';mental='#a5afc0';top='#e5e9f0';gold='#aa700c';al='#c5d0dc';darkteal='#046457';teal='#6db6ac';warm='#c4541c';copper='#d99f79';wr='#a2542e'
lab=[]
def rect(x,y,w,h,fc,ec=edge,lw=.62,z=1,ls='-',id=None):
 p=Rectangle((x,y),w,h,facecolor=fc,edgecolor=ec,linewidth=lw,linestyle=ls,joinstyle='miter',zorder=z);ax.add_patch(p)
 if id:p.set_gid(id)
 return p
def poly(pts,fc,ec,lw=.58,z=2):
 p=Polygon(pts,facecolor=fc,edgecolor=ec,linewidth=lw,zorder=z);ax.add_patch(p);return p
def line(xy,co=edge,lw=.62,ls='-',z=3):
 x,y=zip(*xy);return ax.plot(x,y,color=co,lw=lw,ls=ls,zorder=z)[0]
def text(x,y,t,s=7.6,co=ink,b=False,ha='center',id=None):
 p=ax.text(x,y,t,ha=ha,va='center',color=co,fontsize=s,fontweight='bold' if b else 'normal',fontfamily='Microsoft YaHei',zorder=8)
 if id:p.set_gid(id)
 lab.append(p);return p
def le(xy):
 line(xy,co=warm,lw=.8,z=6)
 x,y=xy[-1];ax.add_patch(Ellipse((x,y),2.3,2.3,edgecolor='none',facecolor=warm,zorder=6))
def box(x,y,w,h,id):return rect(x,y,w,h,'none',warm,1.05,6,(0,(3,1.6)),id)
def stud(x,y):
 rect(x-9,y,18,3,pad,gold,.5)
 rect(x-8.5,y+22,17,3,pad,gold,.5)
 p=PathPatch(Curve([(x-6,y+3),(x-7.5,y+5),(x-10,y+17),(x-7,y+22),(x+7,y+22),(x+10,y+17),(x+7.5,y+5),(x+6,y+3),(x-6,y+3)],[1,4,4,4,2,4,4,4,79]),fc=al,ec=edge,lw=.65)
 ax.add_patch(p)
def bracket(x1,x2,y,col=darkteal):
 line([(x1,y+3),(x1,y),(x2,y),(x2,y+3)],col,.75)
for x in [150,300]:line([(x,4),(x,H-4)],'#cedae0',.6)
# (a) Discrete indium bumps join the two planes.
for j,(ch,name) in enumerate(zip('abc',['红外焦平面','射频收发组件','镀膜光学元件'])):
 x=150*j
 text(x+6,10,ch,10,ink,True,'left',id='panel-'+ch);text(x+75,10,name,8.9,ink,True)
x=0
rect(8,48,134,21,semi,edge,.7,id='detector-layer')
rect(8,94,134,19,sub,edge,.7,id='silicon-readout')
for q in [24,58,92,126]:
 rect(q-12,63,24,6,teal,darkteal,.5)
 stud(q,69)
text(75,55.8,'探测层')
text(75,103.3,'硅读出电路')
box(45,65,26,13,'local-stress')
text(60,29,'铟柱与探测层界面',7.4,wr)
le([(58,35),(58,40.5),(40.5,40.5),(40.5,71),(45,71)])
text(47,134,'铟柱',7.6)
line([(56,133),(74.8,133),(74.8,84),(66.5,84)],edge,.6)
text(107,134,'像元',7.6,darkteal)
line([(117,133),(109,124),(109,66),(114,66)],darkteal,.6)
# (b) Cover overlap, lead wire and die on the substrate.
x=150
rect(158,94,134,19,sub,edge,.7,id='rf-substrate')
for q in [164,270]:rect(q,60,16,34,copper,wr,.65)
rect(161,49,128,11,al,edge,.75,id='lid')
for q in [172,278]:
 poly([(q-6,49),(q+6,49),(q+5,57),(q+3,64),(q,66),(q-3,64),(q-5,57)],'#eea477',wr,.5)
rect(198,90,54,4,pad,gold,.5)
rect(201,74,48,16,semi,edge,.68,id='rf-die')
rect(186,91,9,3,pad,gold,.52);rect(255,91,10,3,pad,gold,.52)
for xx,dx in [(206,-1),(244,1)]:
 p=PathPatch(Curve([(xx,74),(xx+4*dx,60),(xx+15*dx,66),(xx+16*dx,91)],[1,4,4,4]),fc='none',ec=gold,lw=1.02)
 ax.add_patch(p)
text(225,54.4,'金属盖板',7.3)
text(225,81.7,'功率芯片',7.3)
text(225,103.5,'陶瓷基板')
box(161,45,22,25,'local-seam')
text(190,29,'封焊区',7.5,wr);le([(190,35),(190,39),(172,39),(172,45)])
text(179,134,'围框',7.6);line([(169,132),(160.5,125),(160.5,80),(164,80)])
text(253,134,'引线',7.6)
line([(262,132),(267,124),(267,78),(258,78)])
# (c) A local separation lane lies beyond the active optical aperture.
x=300
for l,w in [(308,84),(401,41)]:
 rect(l,61,w,44,'#e1eff6',edge,.68,id='glass-'+str(l))
 for j in range(4):
  rect(l,49+3*j,w,3,['#96b6c4','#d2e7ec'][j%2],edge,.42)
 for j in range(3):
  rect(l,105+j*3,w,3,['#d2e7ec','#96b6c4'][j%2],edge,.42)
rect(317,49,54,65,'#d7eae3','none',0,1.09)
for j in range(4):rect(317,49+3*j,54,3,['#70b5ad','#bbded5'][j%2],darkteal,.42,1.25)
for j in range(3):rect(317,105+3*j,54,3,['#bbded5','#70b5ad'][j%2],darkteal,.42,1.25)
for xx in [317,371]:line([(xx,47),(xx,116)],darkteal,.65,(0,(2.2,2)))
bracket(317,371,41)
text(344,29,'有效通光区',7.5,darkteal);text(349,81.9,'玻璃基底',7.6)
box(386.5,44,20,75,'local-cut')
text(406,29,'分割区',7.5,wr);le([(406,35),(406,38.5),(396.5,38.5),(396.5,44)])
text(348,134,'多层功能膜',7.6);line([(369,133),(378,133),(378,110)])
text(419.5,134,'切边',7.6);line([(410,133),(403,133),(401,126),(401,113)])
fig.canvas.draw()
for p in lab:
 ll=ax.transData.inverted().transform(p.get_window_extent().get_points())
 assert min(ll[:,0])>0 and max(ll[:,0])<W and max(ll[:,1])<H and min(ll[:,1])>0,(p.get_text(),ll)
for ext in ['svg','png','pdf']:
 fn=stem.with_suffix('.'+ext)
 fig.savefig(fn,dpi=600,facecolor='white',metadata={'Creator':'Chapter 5','Title':'三类异质器件的局部加工区与邻近功能区'})
fig.savefig('figure-preview.png',dpi=215,facecolor='white')
ar=ET.parse(stem.with_suffix('.svg'))
assert len(ar.findall('.//{http://www.w3.org/2000/svg}text'))==len(lab)
print(len(lab),Image.open(stem.with_suffix('.png')).size,stem)

