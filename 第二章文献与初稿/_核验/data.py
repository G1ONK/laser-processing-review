from catalog import *
notes={}
for s in Path('notes.txt').read_text('utf8').splitlines():
 if s.startswith('#'):g=s[1:];continue
 k,*p,n=s.split('|')
 v=lookup(k); c=v['cr']
 src='PDF 第'+p[0]+'页' if p else 'Scopus 摘要' if Path('pub/SC_'+k+'.json').exists() else 'Crossref 摘要' if c.get('abstract') else 'OpenAlex 摘要' if v['ax'].get('abstract_inverted_index') else '题录库摘要' if v['a'] else '出版页摘要' if Path('pub/'+k+'.json').exists() else '?'
 notes[k]=(g,src,n)
if __name__=='__main__':
 print(len(notes),len(set(ids[k] for k in notes)))
 for k,(g,s,n) in notes.items():
  c=lookup(k)['cr']
  print(k,s if s=='?' else '',clean((c.get('title')or['???'])[0])[:54],c.get('page',c.get('article-number','-')),c.get('type','') if c.get('type')!='journal-article' else '')
