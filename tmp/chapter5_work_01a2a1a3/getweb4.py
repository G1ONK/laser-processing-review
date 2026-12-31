from getweb import *
q={'packr7':link('packr7'),'sensor9':link('sensor9'),'lam14':link('lam14'),'ins8':link('ins8'),'lam15':met('lam15')['link'][0]['URL'],'lfpa1':'https://iopscience.iop.org/article/10.1088/1361-6641/aa76a7/pdf'}
for k,pu in [('sensor4','m00001'),('sensor13','m00006')]:
 d=met(k);q[k]='https://www.researching.cn/ArticlePdf/'+pu+'/'+str(2026)+'/'+d['volume']+'/'+d['issue']+'/'+d['page']+'.pdf'
for k in ['lam11','ins9','ins8','sensor10','packr3','fpa2']:
 q[k+'paper']='https://doi.org/'+met(k)['DOI']
for k in ['fpa2','fpa8','select14','removal2','filmcut7','sensor10','ins10','ins9','g18','g20']:
 if k not in ('g18','g20'):d=met(k)
 else:d={'DOI':next(p['doi'] for p in js('../chap45_01a2a1a3/data.json')['papers'] if p['n']==int(k[1:]))}
 q[k+'pmed']='https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:'+d['DOI']+'&format=json&resultType=core'
get(q,3)

