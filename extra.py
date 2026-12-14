from search import *
from fetch import get as dl,pmc as article
def s2():
 for name,db,q in [
  ('geob','gds','GSE[ETYP] AND (cachexi* OR cachect* OR "weight losing" OR "weight-losing" OR "muscle loss" OR "loss of body weight" OR "cancer wasting" OR "wasting syndrome" OR "muscle atrophy" OR "muscle depletion" OR "weight stable" OR "weight-stable") AND ("non-coding RNA profiling by high throughput sequencing"[DataSet Type] OR "non-coding RNA profiling by array"[DataSet Type] OR '+mir+')'),
  ('geoc','gds','GSE[ETYP] AND (("fat loss" OR "body composition" OR "loss of weight" OR "pancreatic adenocarcinoma" OR "pancreatic cancer" OR "gastric cancer" OR "esophageal cancer" OR "colorectal cancer" OR "gastrointestinal cancer" OR "Lewis lung" OR "Walker 256" OR "colon-26" OR "MC38" OR "CT26") AND (plasma OR skeletal OR adipose OR gastrocnemius OR quadriceps OR soleus OR rectus OR "weight loss") AND '+mir+')'),
  ('biop2','bioproject','(cachex* OR cachect* OR "weight loss" OR "muscle wasting") AND (miRNA OR miRNAs OR microRNA OR microRNAs OR miRNome OR "small RNA" OR exosome) AND '+tum),
  ('gse4','gds','GSE[ETYP] AND ("miR-122" OR "miR-122-5p" OR "miR122") AND (muscle OR plasma OR adipose OR exosome OR extracellular)'),
  ('geo5','gds','GSE[ETYP] AND (Narasimhan A[Author] OR Molfino A[Author] OR Kulyte A[Author] OR "miR-378" OR "miR-432-5p" OR "miR-211-5p" OR "miR-410-3p") AND (muscle OR adipose OR cancer OR plasma)'),
  ('pub2','pubmed','(("miR-122"[tiab] OR "miR-122-5p"[tiab] OR "microRNA-122"[tiab]) AND (cachex*[tiab] OR cachect*[tiab] OR "weight loss"[tiab] OR "muscle wasting"[tiab] OR "muscle atrophy"[tiab] OR "skeletal muscle"[tiab]))'),
  ('sra2','sra','(cachexia OR cachectic OR noncachexia OR noncachectic OR "cancer-associated weight loss") AND (miRNA-Seq[Strategy] OR ncRNA-Seq[Strategy])')]:
  safely(hits,name,db,q)
def urls():
 for k,u in [('steelOA.json','https://api.openalex.org/works/https://doi.org/10.1136/jitc-2026-sitc2026.0040'),('steelBMJ.html','https://jitc.bmj.com/content/14/Suppl_2/A45'),('steelSITC.json','https://api.openalex.org/works/W7225147505'),('suppNar.html','https://www.medrxiv.org/content/10.1101/2025.09.02.25334959v1.supplementary-material'),('nat.html','https://www.nature.com/articles/s41586-025-09502-0'),('ngdc.html','https://ngdc.cncb.ac.cn/gsa-human/browse/HRA003574'),('pubmed.json','https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1002/jcsm.13343%20OR%20DOI:10.1016/j.jbc.2025.111052%20OR%20DOI:10.1038/s41586-025-09502-0&format=json')]:
  dl(k,u)
def p2():
 for n,q in [('full1','(BODY:"cachectic" OR BODY:"cachexia" OR BODY:"noncachectic") AND (BODY:"miRNA sequencing" OR BODY:"miRNA profiling" OR BODY:"microRNA profiling" OR BODY:"small RNA sequencing" OR BODY:"miRNA array") AND (BODY:"plasma" OR BODY:"muscle" OR BODY:"adipose") NOT PUB_TYPE:"Review"'),('full2','(BODY:"miR-122" OR BODY:"miR-122-5p") AND (BODY:"weight loss" OR BODY:"wasting" OR BODY:"cachexia") AND (TITLE_ABS:cancer OR TITLE_ABS:tumor OR TITLE_ABS:tumour OR TITLE_ABS:carcinoma) NOT PUB_TYPE:"Review"'),('tema','(TITLE_ABS:adipose OR TITLE_ABS:muscle OR TITLE_ABS:plasma) AND (TITLE_ABS:miRNA* OR TITLE_ABS:microRNA*) AND (AUTH:"Tambaro" OR AUTH:"Iresjo" OR AUTH:"Kulyte" OR AUTH:"Narasimhan" OR AUTH:"Molfino" OR AUTH:"Steel HC")')]:safely(pmc,n,q)
with cf.ThreadPoolExecutor(6) as pool:
 for f in [s2,urls,p2]:pool.submit(f)
 pool.submit(safely,bio,'biob','("cachectic" OR "cancer cachexia" OR "cancer-associated cachexia") AND ("miRNA" OR "microRNA" OR "small RNA" OR "plasma")','')
 pool.submit(safely,dc,'dc2','titles.title:(cachexia OR cachectic) AND (plasma OR muscle OR adipose OR exosomes OR microRNAs)')
 pool.submit(safely,ena,'ena3','(study_title="*cachex*" OR study_title="*cachect*") AND (library_strategy="RNA-Seq" OR library_strategy="miRNA-Seq" OR library_strategy="ncRNA-Seq")')

