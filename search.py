from pathlib import Path
import subprocess,json,sys,os,time,concurrent.futures as cf,requests,traceback
root=Path(os.environ.get("LIFE_SCIENCE_SKILLS", Path.home()/".codex/plugins/cache/openai-curated-remote/life-science-research/1.0.3/skills"))
out=Path('sources')
def call(name,script,opt):
 p=out/(name+'.json')
 if p.exists() and p.stat().st_size>5:return json.load(p.open())
 for _ in range(3):
  r=subprocess.run([sys.executable,str(root/script)],input=json.dumps(dict(opt,max_items=1000,max_depth=15,timeout_sec=65)),text=True,capture_output=True)
  d=json.loads(r.stdout)
  if d.get('ok'):
   j=d.get('summary',d.get('records'))
   if j is not None:
    p.write_text(json.dumps(j,ensure_ascii=False))
    return j
  print(name,str(d)[:280],flush=True)
  time.sleep(1.7)
 raise ValueError(name)
def e(name,endpoint,**params):return call(name,'ncbi-entrez-skill/scripts/ncbi_entrez.py',dict(endpoint=endpoint,record_path='result' if endpoint=='esummary' else None,params=dict(params,retmode='json')))
def hits(name,db,q,limit=600):
 s=e(name+'_ids','esearch',db=db,term=q,retmax=limit)
 ids=s;print(name,len(ids),flush=True)
 if name=='geo3' or not ids: return
 for i in range(0,len(ids),50):
  time.sleep(.45)
  e(name+'_'+str(i),'esummary',db=db,id=','.join(ids[i:i+50]))
def bio(name,q,collection='ArrayExpress/'):
 j=call(name,'biostudies-arrayexpress-skill/scripts/rest_request.py',dict(base_url='https://www.ebi.ac.uk/biostudies/api/v1',path=collection+'search',params={'query':q,'page':1,'pageSize':100}))
 print(name,j.get('totalHits'),len(j.get('hits',[])),flush=True)
def get(name,url,params):
 p=out/(name+'.json')
 if not p.exists():
  resp=requests.get(url,params=params,timeout=60)
  resp.raise_for_status()
  j=resp.json();p.write_text(json.dumps(j,ensure_ascii=False))
 j=json.load(p.open())
 print(name,(j.get('hitCount',j.get('meta',{}).get('total')) if isinstance(j,dict) else len(j)),flush=True)
def ena(name,q):get(name,'https://www.ebi.ac.uk/ena/portal/api/search',dict(result='read_run',query=q,fields='study_accession,secondary_study_accession,study_title,sample_title,library_strategy,library_selection,library_name,run_accession,scientific_name',format='json',limit=15000))
def pmc(name,q):get(name,'https://www.ebi.ac.uk/europepmc/webservices/rest/search',dict(query=q,pageSize=500,format='json'))
def dc(name,q):get(name,'https://api.datacite.org/dois',{'query':q,'page[size]':100})
def cross(name,q):get(name,'https://api.crossref.org/works',{'query.bibliographic':q,'rows':100,'select':'DOI,title,issued'})
phen='(cachexia OR cachectic OR noncachectic OR noncachexia OR cachexigenic OR precachexia OR cachexigenic OR cachectogenic OR noncachexigenic OR "cancer-associated weight loss" OR "muscle wasting" OR "adipose wasting")'
tum='(cancer OR neoplasm OR tumor OR tumour OR carcinoma OR sarcoma OR leukemia OR lymphoma OR melanoma OR C26 OR LLC OR KPC OR PDAC OR colon26 OR adenocarcinoma)'
mir='(miRNA OR microRNA OR miRNAs OR microRNAs OR "small RNA" OR "small non-coding RNA" OR "miRNA-Seq" OR "non-coding RNA profiling" OR "noncoding RNA" OR nanostring OR "miR-122")'
def safely(f,*a):
 try:f(*a)
 except Exception as ex:print('ERROR',a[0],str(ex)[:250],flush=True)
def ncbi():
 for name,db,q in [('geo','gds','GSE[ETYP] AND '+phen),('geo2','gds','GSE[ETYP] AND '+tum+' AND '+ mir+' AND ("weight loss" OR sarcopenia OR "low muscle" OR "skeletal muscle" OR "adipose tissue" OR "weight stable" OR malnutrition OR C26 OR KPC)'),('sra','sra',phen+' AND (miRNA-Seq[Strategy] OR '+mir+')'),('pub','pubmed','(cachexi*[tiab] OR cachect*[tiab] OR "cancer wasting"[tiab] OR "muscle wasting"[tiab] OR "weight-losing"[tiab]) AND (miRNA*[tiab] OR microRNA*[tiab] OR miR-*[tiab] OR "small RNA"[tiab]) AND '+tum+' NOT review[pt]'),('project','bioproject',phen+' AND '+mir),('geo3','gds','GSM[ETYP] AND (cachectic OR noncachectic OR cachexia OR noncachexia OR precachexia) AND (miRNA OR microRNA OR "small RNA")')]:safely(hits,name,db,q)
def ebis():
 for t in [('array','cachexia'),('array2','cachectic'),('bio','cachexia AND (miRNA OR microRNA)','')]:safely(bio,*t)
def runs():
 for t in [('ena','(study_title="*cachex*" OR study_title="*cachect*" OR study_title="*muscle wasting*") AND (library_strategy="miRNA-Seq" OR library_strategy="ncRNA-Seq" OR library_strategy="OTHER")'),('ena2','(sample_title="*cachex*" OR sample_title="*cachect*") AND library_strategy="miRNA-Seq"')]:safely(ena,*t)
def pubs():
 for t in [('ep','(TITLE_ABS:cachexia OR TITLE_ABS:cachectic) AND (TITLE_ABS:miRNA* OR TITLE_ABS:microRNA* OR TITLE_ABS:"small RNA") NOT PUB_TYPE:"Review"'),('direct','(BODY:"miR-122" OR BODY:"miR-122-5p") AND (BODY:"non-cachectic" OR BODY:"cachectic patients" OR BODY:"cancer cachexia")'),('extra','(TITLE_ABS:"weight loss" OR TITLE_ABS:"weight stable" OR TITLE_ABS:sarcopenia) AND (TITLE_ABS:cancer OR TITLE_ABS:carcinoma) AND (TITLE_ABS:miRNA* OR TITLE_ABS:microRNA*) NOT PUB_TYPE:"Review"')]:safely(pmc,*t)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(6) as pool:
  for f in [ncbi,ebis,runs,pubs]:pool.submit(f)
  pool.submit(safely,dc,'dc','(cachexia OR cachectic) AND (miRNA OR microRNA OR miRNAs OR "small RNA")')
  pool.submit(safely,cross,'cross','cancer cachexia plasma miRNA muscle microRNA profiling cachectic')

