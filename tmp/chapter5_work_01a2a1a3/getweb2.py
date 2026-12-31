from getweb import *
from urllib.parse import urljoin
q={'wg10pdf':'https://www.light-am.com/article/pdf/preview/LAM2023090062.pdf','rf8pdf':'https://cjl.lightpublishing.cn/article/pdf/preview/10.37188/CJL.20230318.pdf','rf8alt':'https://cjl.lightpublishing.cn/rc-pub/front/front-article/download/47970058/lowqualitypdf/三维电镀陶瓷基板激光封焊技术.pdf','rf8opt':'https://www.researching.cn/ArticlePdf/m00049/2024/45/3/506.pdf','ln1pdf':'https://link.springer.com/content/pdf/10.1007/s11433-025-2849-6.pdf'}
for k in 'rf13 weld5 wg5'.split():
 d=met(k)
 prefix="m00001" if k!='wg5' else "m00002"
 q[k+'pdf']='https://www.researching.cn/ArticlePdf/'+prefix+'/'+str(d['published']['date-parts'][0][0])+'/'+d['volume']+'/'+d['issue']+'/'+d['page']+'.pdf'
 q[k+'research']='https://www.researching.cn/articles/'+rd('web/'+k+'landing.url').split('/')[-2]
for k in 'fpa2 fpa4 fpa8 select14 tgv3 removal2'.split():q[k+'pdf']=met(k)['link'][0]['URL']
for k in ['fpa9','mic7','fpa10','wg1']:q[k+'pub']='https://ieeexplore.ieee.org/document/'+met(k)['link'][0]['URL'].split('=')[-1]
for k in 'fpa7 fpa15 fpa3'.split():
 q[k+'sd']='https://www.sciencedirect.com/science/article/abs/pii/'+met(k)['link'][0]['URL'].split('PII:')[-1].split('?')[0]
q['fpa15repo']='https://sam.ensam.eu/handle/10985/18176'
get(q,4)

