from helper import *
from net4 import go as grab
def link(k,n=0):
 a=met(k,'oa')['locations'][n]
 u=a.get('pdf_url') or a['landing_page_url']
 try:return u.encode('latin1').decode('utf8')
 except:return u
def get(items,n=3):
 urls={k:v for k,v in items.items() if not Path('web/'+k).is_file()}
 grab(urls,n)
if __name__=='__main__':
 pdf={k:link(k,i) for k,i in [('rf8',0),('fpa9',1),('fpa15',1),('cry6',0),('weld8',0),('h27',0),('coated2',0),('wg10',1),('wg14',1),('tgv4',1),('wg7pre',1)] if k!='wg7pre'}
 pdf.update({'wg7pre':link('wg7',1),'wg1pre':link('wg1',0),'tgv4xml':'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13088358/fullTextXML','tgv4alt':'https://pmc-oa-opendata.s3.amazonaws.com/PMC13088358.1/PMC13088358.1.pdf','wg7':'https://journals.aps.org/prapplied/pdf/10.1103/PhysRevApplied.22.064079','mic7':'https://iris.uniroma1.it/handle/11573/1190851' if False else 'https://hdl.handle.net/11697/132907','rf11':link('rf11',1)})
 for k in 'rf8 fpa2 fpa4 fpa8 mic7 rf13 weld5 coated2 wg5 ln1 wg10 tgv3 fpa10 fpa16 cry5 cry13 cry14 fpa15 fpa7 select14 removal2'.split():pdf[k+'landing']='https://doi.org/'+met(k)['DOI']
 get(pdf,4)

