"""Run python3 analyze.py from this directory. Requires scipy, numpy and openpyxl.
All calculations offline on public tables. The 5 added tissue libraries use an existing count summary."""
from pathlib import Path
from collections import Counter
from math import comb
import csv,gzip,re,io,zipfile
import numpy as np
from scipy import stats
import openpyxl
p=Path(__file__).resolve().parent
s=p/'sources'
target='hsa-miR-122-5p'
def tsv(path,rows):
 with open(p/path,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t')
  w.writeheader();w.writerows(rows)
def load(path):
 with gzip.open(s/path,'rt') as f:
  return list(csv.reader(f,delimiter='\t'))
def meta(series):
 a=load(series+'_series_matrix.txt.gz')
 return [(k[0],k[1:]) for k in a if k and k[0].startswith('!Sample')]
def get(a,tag,field=''):
 return next(r for k,r in a if k=='!Sample_'+tag and r[0].startswith(field))
def exactrank(x,y):
 # Permute the CAC label among individuals, preserving ties (2 * midrank is an integer).
 # Double the smaller one-sided tail. DP aggregates equal rank sums.
 r=np.rint(2*stats.rankdata(np.r_[x,y])).astype(int)
 n=len(x);v=sum(r[:n]); c=[Counter({0:1})]+[Counter() for _ in range(n)]
 for i,w in enumerate(r):
  for h in range(min(i+1,n),0,-1):
   for a,b in c[h-1].items():c[h][a+w]+=b
 assert sum(c[n].values())==comb(len(r),n)
 return min(1.,2*min(sum(b for a,b in c[n].items() if (a-v)*sign<=0) for sign in [-1,1])/comb(len(r),n))
rows=[];summary=[]
def push(dataset,tissue,gsm,sample,grp,expr,unit,reads='',denominator='',origin='GEO',related_id=''):
 assert grp in ['CAC','NCAC']
 rows.append(dict(dataset=dataset,tissue=tissue,GSM=gsm,sample_id=sample,group=grp,miRNA=target,expression=float(expr),unit=unit,raw_count=reads,denominator=denominator,group_source=origin,related_id=related_id))
# Plasma exosomes
a='GSE221666'; m=meta(a); mat=load(a+'_Summary_Known_miRNA.txt.gz')
v,=[r for r in mat if r[0]==target]
assert v[2]=='TGGAGTGTGACAATGGTGTTTG'
for gsm,sample,cond in zip(get(m,'geo_accession'),get(m,'description'),get(m,'characteristics_ch1','condition:')):
 group={'condition: with cachexia':'CAC','condition: without cachexia':'NCAC'}[cond]
 push(a,'plasma exosomes',gsm,sample,group,v[mat[0].index(sample)],'RPKM')
# Rectus muscle: use the 42 rows in the processed data, not the list of 43 sample records.
a='GSE75473';m=meta(a);mat=load(a+'_miR_RPKM_normalised_counts_CC.txt.gz')
ids={re.search(r'\[(\d+)\]',t)[1]:g for t,g in zip(get(m,'title'),get(m,'geo_accession'))}
labels={}
for r in mat[1:]:
 if not r:continue
 group={'Cachectic Cases':'CAC','Non-cachectic controls':'NCAC'}[r[2]]
 push(a,'rectus abdominis',ids[r[0]],r[0],group,r[mat[0].index(target)],'RPKM',origin='matrix Attribute')
 labels[r[0]]=group
assert len(labels)==42
print('GEO titles not found in processed sample table',ids.keys()-labels.keys())
# Subcutaneous adipose tissue, published matrix, CPM among known human miRNA features
a='GSE174128';m=meta(a);mat=load('gsefat.gz')
ids=dict(zip([x.lower() for x in get(m,'title')],get(m,'geo_accession')))
v,=[r for r in mat if r[0]==target]
assert v[7]=='TGGAGTGTGACAATGGTGTTTG'
for j,sample in enumerate(mat[0][1:7],1):
 n=sum(int(r[j]) for r in mat[1:] if r[0].startswith('hsa-'))
 group='NCAC' if sample.startswith('noncachexia') else 'CAC'
 push(a,'subcutaneous adipose',ids[sample],sample,group,int(v[j])*1e6/n,'CPM_known_hsa',int(v[j]),n)
# Added small RNA samples. Retained separately to avoid mixing quantification methods.
with open(s/'GSE174128_added_smallRNA_samples.tsv',encoding='utf-8-sig') as f:
 for r in csv.DictReader(f,delimiter='\t'):
  n=int(r['exact_match_to_any_human_miRBase_mature']);v=int(r['canonical_exact_reads'])
  t=get(m,'title')[get(m,'geo_accession').index(r['GEO_sample'])]
  assert ('noncachexia' in t.lower())==(r['group']=='NCAC')
  push(a+'+','subcutaneous adipose',r['GEO_sample'],t,r['group'],v*1e6/n,'CPM_exact_mature',v,n,'GEO, archived counts',r['SRA_run'])
# Overlap with 2017. Accession suffixes matched exactly. Not an independent clinical cohort.
a='GSE254878';m=meta(a);mat=load(a+'_smallRNAs_raw_counts.txt.gz')
ids=dict(zip([t.split(',')[0] for t in get(m,'title')],get(m,'geo_accession')))
v,=[r for r in mat if r[0]==target]
for j,sample in enumerate(mat[0][2:],2):
 archive=sample.split('.')[-1]
 if archive not in labels:continue
 n=sum(int(r[j]) for r in mat[2:] if r[1]=='miRNA')
 push(a+'*','rectus abdominis',ids.get(mat[1][j],''),mat[1][j],labels[archive],int(v[j])*1e6/n,'CPM_miRNA',int(v[j]),n,'inferred overlap with GSE75473',archive)
assert len(set(r['GSM'] for r in rows))==len(rows)
tsv('individuals.tsv',rows)
for a in dict.fromkeys(r['dataset'] for r in rows):
 group=[r for r in rows if r['dataset']==a]
 x,y=[np.array([r['expression'] for r in group if r['group']==k]) for k in ['CAC','NCAC']]
 welch=stats.ttest_ind(np.log2(x),np.log2(y),equal_var=False).pvalue if min(min(x),min(y))>0 else ''
 fisher=stats.fisher_exact([[sum(x>0),sum(x==0)],[sum(y>0),sum(y==0)]]).pvalue
 summary.append(dict(dataset=a,unit=group[0]['unit'],n_CAC=len(x),n_NCAC=len(y),mean_CAC=x.mean(),mean_NCAC=y.mean(),ratio_means=x.mean()/y.mean(),median_CAC=np.median(x),median_NCAC=np.median(y),positive_CAC=sum(x>0),positive_NCAC=sum(y>0),exact_rank_P=exactrank(x,y),Welch_log2_P=welch,Fisher_detection_P=fisher))
 if a=='GSE221666':
  print('high sample share',max(x)/sum(x),'ratio after omitting maximum (descriptive only)',np.delete(x,np.argmax(x)).mean()/y.mean(),'geometric ratio',2**(np.log2(x).mean()-np.log2(y).mean()))
 print(*summary[-1].values())
tsv('results.tsv',summary)
z=zipfile.ZipFile(next(s.glob('PMC12651830*.zip')))
sr=[]
for name in sorted(n for n in z.namelist() if n.endswith('xlsx')):
 sh=openpyxl.load_workbook(io.BytesIO(z.read(name)),data_only=True).active
 for i,r in enumerate(sh.values,1):
  if r[0]==target:
   sr.append(dict(table=name,row=i,description=sh['A1'].value,miRNA=r[0],log2FC=r[1],fold_change=2**r[1],logCPM=r[2],P=r[3],FDR_BH=r[4]))
assert len(sr)==5
tsv('serum_S2_S3.tsv',sr)
print(*[(r['table'],r['row'],r['fold_change'],r['P'],r['FDR_BH']) for r in sr],sep='\n')

# Public M/P records for cancer patients only. Cachexia status deliberately left unknown.
m=meta('GSE210546')
pending=[]
for key,part in [('P','plasma'),('M','muscle')]:
 mat=load('GSE210546_'+part+'_clean_raw_counts.tsv.gz')
 v,=[r for r in mat if r[0]=='miRNA:'+target]
 for name,gsm,disease,cc in zip(get(m,'title'),get(m,'geo_accession'),get(m,'characteristics_ch1','disease:'),get(m,'characteristics_ch1','caco:')):
  assert (cc=='caco: 0')==(disease=='disease: Control')
  if name.startswith(key) and cc=='caco: 1':
   j=mat[0].index(name)
   pending.append(dict(GSM=gsm,sample_id=name,specimen=part,cancer_type=disease.split(': ')[1],miRNA=target,raw_counts=v[j],CAC_NCAC_unknown='',matched_patient_code=''))
assert [sum(r['specimen']==t for r in pending)for t in ('plasma','muscle')]==[25,24]
tsv('GSE210546_pending.tsv',pending)
