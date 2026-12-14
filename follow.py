from fetch import *
import concurrent.futures as cf
with cf.ThreadPoolExecutor(6) as t:
 fs=[t.submit(pmc,n) for n in [10751434,12969430,12923045,13513458,13760841]]
 fs += [t.submit(get,k,u) for k,u in [('nature.zip','https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-025-09502-0/MediaObjects/41586_2025_9502_MOESM1_ESM.zip'),('dog.docx','https://pmc-oa-opendata.s3.amazonaws.com/PMC13399023.2/MOL2-20-3038-s001.docx'),('more1.json','https://api.datacite.org/dois?query=titles.title%3A%28cachexia%20OR%20cachectic%29%20AND%20%28plasma%20OR%20muscle%20OR%20adipose%20OR%20exosomes%20OR%20microRNAs%29&page%5Bsize%5D=500&fields%5Bdois%5D=titles,doi,url'),('MD1.json','https://data.mendeley.com/public-api/datasets/stsd9gdrzm/versions/3'),('ccatlas.json','https://zenodo.org/api/records/17646835'),('atlas.json','https://zenodo.org/api/records/25107133'),('gsa2.html','https://ngdc.cncb.ac.cn/gsa-human/browse/HRA003574'),('gse130563.gz','https://ftp.ncbi.nlm.nih.gov/geo/series/GSE130nnn/GSE130563/matrix/GSE130563_series_matrix.txt.gz'),('Kulyte.html','https://journals.physiology.org/doi/full/10.1152/ajpendo.00249.2013'),('kit.xml','https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10481655/fullTextXML')]]
 for f in fs:
  if f.exception(): print(f.exception())

