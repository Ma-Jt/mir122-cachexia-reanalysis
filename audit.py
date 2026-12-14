"""Inventory target positions in supplements, XLSX archives, and atlas files."""
import zipfile,glob,re,io,csv,os,sys,pymupdf,json,collections,hashlib
from pathlib import Path
from xml.etree import ElementTree as E
os.chdir(Path(__file__).parent)
out=[]
pat=re.compile(r'(?<![\da-z])(?:mi[Rr][ -]?122(?:[- ]?(?:5p|3p|hg))?|mimat0000(?:421|246)|UGGAGUGUGACAAUGGUGUUUG|TGGAGTGTGACAATGGTGTTTG)(?![a-z0-9])',re.I)
def scan(file,data):
 name=file.lower()
 found=[];note='';text=[]
 if name.endswith('.zip'):
  z=zipfile.ZipFile(io.BytesIO(data))
  for x in z.namelist():
   if not x.startswith('__MACOSX'):scan(file+' / '+x,z.read(x))
  return
 if name.endswith(('.xlsx','.docx')):
  z=zipfile.ZipFile(io.BytesIO(data))
  for n in z.namelist():
   if not re.fullmatch('xl/(sharedStrings|worksheets/sheet[0-9]+).xml|word/document.xml',n):continue
   b=z.read(n)
   if re.search(rb'(?i)mir[- ]?122|mimat0000(421|246)|TGGAGTGTGACAATGGTGTTTG|UGGAGUGUGACAAUGGUGUUUG',b):
    txt=re.sub('<[^<>]+>',' ',b.decode())
    found.extend(pat.findall(txt))
   if 'sheet' in n:note+=n.split('/')[-1].split('.')[0]+' '
 elif name.endswith('.pdf'):
  doc=pymupdf.open(stream=data,filetype='pdf')
  text=[page.get_text() for page in doc];note=f'{len(text)} pages'
 elif name.endswith(('.txt','.tsv','.xls','.csv')):
  text=[data.decode('utf-8',errors='ignore')];note=str(len(text[0].splitlines()))+' lines'
 else:return
 for t in text:found.extend(pat.findall(re.sub('[‐−‑–]','-',t)))
 out.append([file,note,len(found),str(dict(collections.Counter(found))),hashlib.sha256(data).hexdigest()])
for pattern in ('PMC*','RNA*.xlsx','nature.zip','dog.docx','nak.pdf'):
 for f in sorted(Path('sources').glob(pattern)):
  try:scan(f.name,f.read_bytes())
  except Exception as ex:print('FAILED',f,str(ex))
with open('file_audit.tsv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['file','scope','text_hits','tokens','sha256']);w.writerows(out)
for a in out:
 if a[2] or a[0].startswith('RNA'):print(*a[:-1])
print('N scanned',len(out))

