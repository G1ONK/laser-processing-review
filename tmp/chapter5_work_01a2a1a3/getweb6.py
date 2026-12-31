from getweb import *
q={'opticfab10':'https://www.researching.cn/ArticlePdf/m00001/2024/51/8/0803101.pdf','lifts0':'https://link.springer.com/content/pdf/10.1007/s00339-024-07909-6.pdf','lifts9':'https://link.springer.com/content/pdf/10.1007/s40242-015-4294-0.pdf','fpa7article':'https://www.sciencedirect.com/science/article/pii/S0026271424001562','irdef19orig':'https://www.sciencedirect.com/science/article/pii/S1359645421006704','fpa15orig':'https://www.sciencedirect.com/science/article/pii/S2589152919303072'}
for k in ['irdef19','fpa15']:q[k+'euro']='https://api.openaire.eu/search/publications?doi='+met(k)['DOI']+'&format=json'
get(q,3)

