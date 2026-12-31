from pathlib import Path
import json,urllib.parse as up,urllib.request as ur,time
from lxml import etree as et
pms=sorted({i for f in Path('search').glob('p*.json') for i in json.loads(f.read_bytes())['esearchresult']['idlist']})
data={}
for i in range(0,len(pms),60):
 url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?'+up.urlencode({'db':'pubmed','retmode':'xml','id':','.join(pms[i:i+60]),'tool':'chapterreview'})
 with ur.urlopen(url,timeout=40) as r:b=r.read()
 root=et.fromstring(b)
 for q in root.findall('PubmedArticle'):
  it=lambda pat:' '.join(''.join(a.itertext()) for a in q.xpath(pat))
  d=it('PubmedData/ArticleIdList/ArticleId[@IdType="doi"]')
  if d:data[it('MedlineCitation/PMID')]=dict(doi=d,t=it('.//ArticleTitle'),a=it('.//AbstractText'),j=it('.//Journal/Title'))
 time.sleep(.8)
Path('pm.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
print(len(pms),len(data))
