import requests,concurrent.futures as cf,time,re,sys,os,json
from pathlib import Path
from bs4 import BeautifulSoup as bs
import xml.etree.ElementTree as E
out=Path('sources')
def get(k,url):
 p=out/k
 if p.exists():return p.read_bytes()
 for i in range(2):
  try:
   r=requests.get(url,timeout=30)
   r.raise_for_status()
   if b'checking your browser' in r.content[:3000].lower():raise ValueError("browser")
   p.write_bytes(r.content)
   print(k,len(r.content),r.url[:100],flush=True)
   return r.content
  except Exception as ex:
   if i:print('error',k,str(ex)[:120],flush=True)
   time.sleep(.7)
 return b''
def pmc(num):
 acc='PMC'+str(num)
 base='https://pmc-oa-opendata.s3.amazonaws.com/'+acc+'.1/'
 data=get(acc+'.xml','https://www.ebi.ac.uk/europepmc/webservices/rest/'+acc+'/fullTextXML') or get(acc+'.xml',base+acc+'.1.xml')
 if not data:return
 doc=E.fromstring(data)
 (out/(acc+'.txt')).write_text('\n'.join(''.join(t.itertext()) for t in doc.iter() if t.tag in ('p','title','article-title','tr','supplementary-material')))
 sup=sorted(set(x.get('{http://www.w3.org/1999/xlink}href','') for x in doc.iter() if x.tag in ('supplementary-material','media')))
 if sup:print(acc,'SUPP',sup[:30],flush=True)
 for k in sup:
  if re.search(r'\.(pdf|xlsx?|csv|zip|docx|txt|tsv)$',k,re.I) and '/' not in k:get(acc+'_'+k,base+k)
def geo(n):
 acc='GSE'+str(n)
 base='https://ftp.ncbi.nlm.nih.gov/geo/series/'+acc[:-3]+'nnn/'+acc+'/'
 for folder in ['matrix','suppl']:
  files=get(acc+folder+'.html',base+folder+'/').decode()
  print(acc,re.findall(r'href="(GSE[^"]+)"',files)[:10],flush=True)
  for k in re.findall(r'href="(GSE[^"]+)"',files):
   if 'RAW.tar' not in k and n in (75473,221666,174128,254878,210546,120593,165531):get(k,base+folder+'/'+k)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(6) as pool:
  todo=[]
  for n in [13399023,13762101,10235869,13688428,12651830,12500986,12499426,11269291,11322970,7113505,8616427,8465700,8141664,7272700,5476855,10481655,8626920,10235890]:todo.append(pool.submit(pmc,n))
  for n in [221666,75473,174128,254878,210546,120593,165531]:todo.append(pool.submit(geo,n))
  for k,u in [('steel.html','https://doi.org/10.1136/jitc-2026-sitc2026.0040'),('steel.json','https://api.crossref.org/works/10.1136/jitc-2026-sitc2026.0040'),('gsefat.gz','https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM5287nnn/GSM5287696/suppl/GSM5287696_noncachexia3_miRNA_counts_anno.txt.gz'),('nar.html','https://www.medrxiv.org/content/10.1101/2025.09.02.25334959v1.full'),('nak.pdf','https://www.medrxiv.org/content/10.1101/2025.09.02.25334959v1.full.pdf')]:todo.append(pool.submit(get,k,u))
  for f in todo:
   if f.exception():print(f.exception())

