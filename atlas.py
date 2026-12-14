from fetch import *
import hashlib
def charge(f):
 k=f['key']
 if not re.search('^RNA_(Mouse|Human)_(iWAT|eWAT|raM|taM|gM|qM|hM|dM|sM)',k):return
 data=get(k,f['links']['self'])
 print(k,'MD5 ok:',('md5:'+hashlib.md5(data).hexdigest())==f['checksum'],flush=True)
with cf.ThreadPoolExecutor(3) as t:
 list(t.map(charge,json.loads((out/'ccatlas.json').read_text())['files']))

