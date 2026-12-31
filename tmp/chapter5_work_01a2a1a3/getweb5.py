from getweb import *
q={'irdef8':'https://link.springer.com/content/pdf/10.1007/s11664-024-11296-2.pdf','filt8':'https://link.springer.com/content/pdf/10.1007/s12567-017-0149-5.pdf','lnroute17':link('lnroute17'),'wide2':link('wide2'),'lnroute8pre':link('lnroute8',2),'irdef19':link('irdef19',1),'spot9':'https://pmc-oa-opendata.s3.amazonaws.com/PMC10775994.1/PMC10775994.1.pdf'}
for k in ['lnroute8','filt7','filt0','wg7','tgv3','fpa4','ins8']:q[k+'pmed']='https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:'+met(k)['DOI']+'&format=json&resultType=core'
get(q,3)

