from getweb import *
from lxml import html as hx
q={}
for k in 'cry5 fpa16 cry13 cry14'.split():
 h=hx.fromstring(rd('web/'+k+'landing'))
 q[k+'pdf']=h.xpath('//meta[@name="citation_pdf_url"]/@content')[0]
q['weld10pdf']='https://link.springer.com/content/pdf/10.1007/s12598-016-0833-1.pdf'
q['ln0pdf']='https://link.springer.com/content/pdf/10.1557/s43580-026-01739-9.pdf'
q['wg5paper']='https://www.researching.cn/ArticlePdf/m00005/2026/46/1/0122030.pdf'
q['wg5paperb']='https://www.researching.cn/ArticlePdf/m00006/2026/46/1/0122030.pdf'
q['wg5ot']='https://www.opticsjournal.net/Articles/Abstract/gxxb/46/1/0122030.cshtml'
q['wg5opt']='https://www.opticsjournal.net/Articles/GetArticlePDF/OJd2ff33fd0db1267a'
q['w1']='https://arxiv.org/abs/2512.01972'
q['wg1publish']='https://arxiv.org/pdf/2512.01972'
q['ins8site']='https://www.researching.cn/ArticlePdf/m00098/2023/2/3/036002.pdf'
q['wg7pub']='https://link.aps.org/doi/10.1103/PhysRevApplied.22.064079'
get(q,3)

