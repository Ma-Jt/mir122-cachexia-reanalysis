from pathlib import Path
import json,csv,collections,re,os,hashlib
os.chdir(Path(__file__).parent)
p=Path('sources')
def read(k):return json.loads((p/(k+'.json')).read_text())
def save(name,rows):
 with open(name+'.tsv','w',encoding='utf-8-sig') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  for r in rows:w.writerow([re.sub(r'\s+',' ',str(x)).strip() for x in r])
def nc(keys):
 data={};q=collections.defaultdict(list)
 for k in keys.split():
  ids=read(k+'_ids')
  for i in range(0,len(ids),50):
   dd=read(k+'_'+str(i))
   for uid in dd['uids']:
    assert uid in ids
    data[uid]=dd[uid];q[uid].append(k)
 print(keys,len(data))
 return [(x,','.join(q[uid])) for uid,x in data.items()]
r=[['accession','title','taxon','assay','samples','linked_project','searches','url']]
for x,q in nc('geo geo2 geob geoc gse4 geo5 geoalt gsms gsmx'):
 r.append([x['accession'],x['title'],x['taxon'],x['gdstype'],x['n_samples'],x['bioproject'],q,'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc='+x['accession']])
print(collections.Counter(x[0][:3] for x in r[1:]))
save('GEO_index',r)
other=[['source','accession','title_or_sample','query','n_runs_or_file_or_type']]
for x,q in nc('sra sra2'):
 title=re.search('<Title>(.+?)(?:</Title>|$)',x['expxml'])
 other.append(['SRA',x['uid'],title[1] if title else x['expxml'][:120],q,','.join(re.findall('Run acc="(.+?)"',x['runs']))])
for x,q in nc('project biop2'):other.append(['BioProject',x['project_acc'],x['project_title'],q,x['organism_name']])
for n in sorted(p.glob('ena*.json')):
 d=collections.Counter((x['study_accession'],x['study_title'],x['library_strategy'])for x in read(n.stem))
 for (acc,title,lib),nrun in d.items():other.append(['ENA',acc,title,n.stem,lib+' '+str(nrun)])
for f in ['array','array2','bio','biob']:
 for x in read(f)['hits']:other.append(['ArrayExpress' if 'array' in f else 'BioStudies',x['accession'],x['title'],f,x['files']])
for f in ['dc','more1']:
 for x in read(f)['data']:other.append(['DataCite',x['id'],x['attributes']['titles'][0]['title'],f,''])
save('archive_index',other)
lit={}
def add(title,doi,pmid,src):
 doi=(doi or '').lower().strip().replace('https://doi.org/','')
 norm=re.sub(r'\W+','',title.lower())
 k=doi or 'pmid'+pmid if (doi or pmid) else norm
 if k not in lit:lit[k]=[title,doi,pmid,[]]
 if pmid:lit[k][2]=pmid
 lit[k][3].append(src)
for x,q in nc('pub pub2'):
 add(x['title'],next((v['value'] for v in x['articleids'] if v['idtype']=='doi'),''),x['uid'],q)
for f in ['ep','direct','extra','full1','full2','tema','eu2','eu3']:
 for x in read(f)['resultList']['result']:add(x.get('title',''),x.get('doi'),x.get('pmid',''),'EuropePMC_'+f)
for x in read('openalex'):add(x['title'],x.get('doi'),'','OpenAlex')
for x in read('cross')['message']['items']:add((x.get('title') or [''])[0],x.get('DOI'),'','Crossref')
save('literature_index',[['title','doi','pmid','searches']]+[[a,b,c,','.join(d)]for a,b,c,d in lit.values()])
print('literature index',len(lit))
save('source_checksums',[['source_file','bytes','sha256']]+[[x.name,x.stat().st_size,hashlib.sha256(x.read_bytes()).hexdigest()]for x in sorted(p.iterdir()) if x.is_file()])

