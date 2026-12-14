from search import *
def samples():
 for k,q in [('gsms','GSM[ETYP] AND (cachexia OR cachectic OR noncachexia OR noncachectic OR noncachect* OR precachex* OR "cancer-associated weight loss" OR "cancer related weight loss" OR "weight stable" OR "weight losing") AND ("non-coding RNA profiling by array"[DataSet Type] OR "non-coding RNA profiling by high throughput sequencing"[DataSet Type] OR microRNA OR miRNA OR "small RNA")'),('gsmx','GSM[ETYP] AND ("weight loss" OR "weight stable" OR sarcopenia OR "body weight loss" OR malnutrition OR "muscle wasting") AND '+tum+' AND '+mir),('geoalt','GSE[ETYP] AND (CAC OR "weight-stable" OR "body weight loss" OR "cancer related weight loss" OR "tumor bearing" OR "tumor-bearing" OR "mice bearing" OR "C-26" OR "colon 26" OR "C-26" OR "LLC-bearing" OR "colon-26" OR "Lewis lung carcinoma" OR "AH-130" OR KPCY OR "muscle wasting" OR sarcopenia) AND (plasma OR muscle OR serum OR blood OR gastrocnemius OR adipose OR "fat tissue" OR microvesicles) AND ("non-coding RNA profiling by array"[DataSet Type] OR "non-coding RNA profiling by high throughput sequencing"[DataSet Type] OR "miRNA" OR microRNA OR "small RNA")')]:
  safely(hits,k,'gds',q)
def more():
 safely(ena,'ena4','(sample_title="*cachex*" OR sample_title="*cachect*" OR study_title="*cachex*" OR study_title="*cachect*") AND (library_strategy="miRNA-Seq" OR library_strategy="ncRNA-Seq")')
 safely(ena,'ena5','(study_title="*weight loss*" OR study_title="*weight stable*" OR study_title="*muscle loss*" OR study_title="*sarcopeni*") AND (library_strategy="miRNA-Seq" OR library_strategy="ncRNA-Seq")')
def eu():
 safely(pmc,'eu2','(BODY:"weight stable" OR BODY:"patients without cachexia" OR BODY:"noncachectic" OR BODY:"noncachexia" OR BODY:"non-cachectic" OR BODY:"without cachexia") AND (TITLE_ABS:miRNA* OR TITLE_ABS:microRNA* OR TITLE_ABS:exosom* OR TITLE_ABS:"extracellular vesicles") NOT PUB_TYPE:"Review"')
 safely(pmc,'eu3','(BODY:"MC38" OR BODY:"non-cachectic" OR BODY:"noncachectic" OR BODY:"C26" OR BODY:"colon-26" OR BODY:"KPC") AND (BODY:"miRNA profiling" OR BODY:"miRNA sequencing" OR BODY:"small RNA sequencing" OR TITLE_ABS:"miR-122") AND (BODY:"cachexia" OR BODY:"muscle wasting" OR BODY:"cachectic")')
with cf.ThreadPoolExecutor(3) as t:
 for fn in (samples,more,eu):t.submit(fn)

