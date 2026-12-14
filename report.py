from pathlib import Path
from html import escape as h
import csv,math,os
os.chdir(Path(__file__).parent)
def data(name):
 with open(name+'.tsv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter='\t'))
def link(url,label):return f'<a href="{h(url)}" target="_blank" rel="noreferrer">{h(label)} ↗</a>'
def geo(id):return link('https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc='+id,id)
def table(head,rows,klass=''):
 def row(a,t):return '<tr>'+''.join(f'<{t}>{x}</{t}>' for x in a)+'</tr>'
 return f'<div class="scroll"><table class="{klass}"><thead>'+row(head,'th')+'</thead><tbody>'+''.join(row(a,'td') for a in rows)+'</tbody></table></div>'
a=data('individuals');s=data('results');k=data('serum_S2_S3');e=data('evidence')
doc="""<!doctype html><html lang="zh-CN"><meta charset=utf-8><meta name="viewport" content="width=device-width,initial-scale=1">
<title>癌症恶病质与成熟 miR-122-5p｜跨库证据核查</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f5f6f2;color:#193b43;font:16px/1.73 system-ui,'PingFang SC',sans-serif;font-variant-numeric:tabular-nums}main{max-width:1090px;background:white;margin:28px auto;border-top:6px solid #09776d;padding:42px 5% 60px}a{color:#066d70;text-underline-offset:4px}h1,h2,h3,p{margin:0 0 14px}h1{font-size:clamp(27px,4vw,41px);line-height:1.28;letter-spacing:-.025em}h2{margin-top:42px;font-size:23px;border-top:1px solid #adc3c4;padding-top:20px}h3{font-size:18px;margin:24px 0 8px}section{margin-top:10px}b,strong{font-weight:650}small,.small,figcaption{color:#50666d;font-size:14px}.kicker{font-size:13px;color:#08776c;letter-spacing:1.5px;font-weight:bold;margin-bottom:9px}.lead{background:#eaf6f2;padding:16px 20px;border-left:4px solid #08776c}.hot{color:#a74622}.scroll{overflow-x:auto;margin:10px 0 12px}table{width:100%;border-spacing:0;text-align:left;font-size:14px;line-height:1.55;min-width:640px}th{background:#1c454e;color:white;padding:10px 11px;font-weight:500;white-space:nowrap}td{padding:10px 11px;vertical-align:top;border-bottom:1px solid #dde6e4}tbody tr:nth-child(even){background:#f5f8f7}td:first-child{font-weight:610}td a{overflow-wrap:anywhere}table.nums td:not(:first-child){white-space:nowrap}table.screen td:first-child{width:14%}table.screen td:nth-child(2){width:21%}table.screen td:nth-child(3){width:23%}table.screen td:last-child{width:42%}summary{color:#006c67;cursor:pointer;font-weight:600;padding:10px 0}details{border-bottom:1px solid #d6e0df}figure{margin:15px 0 22px}svg{display:block;width:100%;height:auto}svg text{font-family:system-ui,sans-serif}input,select{font:inherit;border:1px solid #aac3bf;border-radius:5px;background:white;padding:8px 12px;color:inherit;max-width:100%}nav,.filters{display:flex;gap:15px;flex-wrap:wrap;align-items:center;margin:15px 0 8px}nav a{font-size:14px}ol,ul{padding-left:22px}li{margin:8px 0}section,details{scroll-margin:15px}code{overflow-wrap:anywhere;font-size:.93em}.top{border-bottom:1px solid #d6e0df}footer{font-size:13px;color:#526873;margin-top:36px} @media(max-width:700px){main{margin:0;padding:23px 16px}body{font-size:15px}figure .scroll svg{min-width:627px}} @media print{main{margin:0;padding:0;max-width:none}body{font-size:11pt;background:white}.filters,nav{display:none}tr,figure{break-inside:avoid}th{background:white;color:inherit;font-weight:bold}td,th{padding:5px}table{font-size:9pt;min-width:0}.scroll{overflow:visible}h2,h3{break-after:avoid}a{text-decoration:none}}
</style><main>
<div class=kicker>研究数据核查　 /　 2026 年 12 月 13 日</div>
<h1>癌症恶病质患者的成熟 miR‑122‑5p 是否升高？</h1>
<p class="lead"><strong>指定标本中，尚未核实 CAC 较 NCAC 显著升高的结果。</strong> 胃癌血浆外泌体的均值较高，组内差异很大。肌肉和皮下脂肪可复算数据的均值方向相反。内脏脂肪的直接测定未报告该靶点显著升高。</p>
<p class="small">仅把两组均患癌或荷瘤、且有恶病质表型依据的比较纳入主结果。下文人数与表达值均以 CAC 在前，NCAC 在后。血清结果单列。</p>
<nav><a href="#plasma">血浆逐例图</a><a href="#mat">矩阵复算</a><a href="#serum">血清补表</a><a href="#screen">候选与排除依据</a><a href="#methods">检索和统计方法</a></nav>
<section id="plasma"><h2>01　胃癌血浆外泌体的 5 份样本</h2>
<p>按作者的 RPKM 计算，均值比为 <strong class="hot">8.03</strong>，中位数比为 2.06。最高的一份样本 A154-03 占 CAC 组表达值之和的 88.2%。下图使用对数刻度，右侧列出原始尺度的值。</p>"""
svg=['<svg role="img" aria-label="胃癌血浆外泌体五个独立样本的 miR-122-5p 表达" viewBox="0 0 880 274">']
def tx(x,y,text,col='#274850',size=15,anchor="start",weight=450):return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{text}</text>'
def pos(v):return round(211+507*math.log(v/4000,75),2)
svg+=['<rect x="0" y="31" width="880" height="110" fill="#fcf5f1"/><rect x="0" y="144" width="880" height="72" fill="#eef7f6"/>',tx(12,20,'组别',size=13),tx(83,20,'样本编号',size=13),tx(212,20,'成熟 miR-122-5p 表达量',size=13),tx(864,20,'RPKM',anchor='end',size=13)]
for v in [5000,10000,20000,50000,100000,200000]:
 x=pos(v);svg+=[f'<path d="M{x} 31 V222" stroke="#cddcda" stroke-dasharray="3 3"/>',tx(x,241,f'{v:,}',anchor='middle',size=13)]
for i,r in enumerate(sorted([r for r in a if r['dataset']=='GSE221666'],key=lambda r:r['group'])):
 y=50+i*37;v=float(r['expression']);color='#b84c25' if r['group']=='CAC' else '#08786f'
 svg+=[tx(12,y+5,r['group'],color,14,weight=680),tx(83,y+5,r['sample_id']),f'<circle cx="{pos(v)}" cy="{y}" r="7" fill="{color}"><title>{r["GSM"]} · {v:,.2f} RPKM</title></circle>',tx(864,y+5,f'{v:,.2f}',color,16,'end',660)]
svg.append(tx(465,267,'RPKM（对数刻度）',anchor='middle',size=13)+'</svg>')
doc+='<figure><div class="scroll">'+''.join(svg)+'</div><figcaption>'+geo("GSE221666")+'　·　'+link("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE221nnn/GSE221666/suppl/GSE221666_Summary_Known_miRNA.txt.gz","作者矩阵")+'　·　'+link('https://ftp.ncbi.nlm.nih.gov/geo/series/GSE221nnn/GSE221666/matrix/GSE221666_series_matrix.txt.gz','样本分组')+'</figcaption></figure>'
doc+="""
<p>5 人只有 10 种分组排列。即便 3 名 CAC 的表达都高于 2 名 NCAC，常规双侧精确秩和检验的最小 P 值仍为 0.20。本次实际 P＝0.40，log₂ 转换后 Welch 双侧 P＝0.329。若仅为观察单点影响而暂去最高值，均值比降至 1.42。正式分析保留 5 人。</p></section>
<section id="mat"><h2>02　从公开表达表复算</h2>
<p class=small>每行在研究内部比较。不同组织、建库方式和归一化分母之间不可直接比较绝对值。精确 P 是未校正的双侧秩和检验结果。</p>"""
labels=['血浆外泌体','腹直肌','腹部皮下脂肪','皮下脂肪 · 追加','腹直肌 · 跨库匹配']
doc+=table(['组织与数据集','人数','均值（CAC / NCAC）','均值比','精确 P'],[[labels[i]+'<br>'+geo(r['dataset'].rstrip('+*')),r['n_CAC']+' / '+r['n_NCAC'],f'{float(r["mean_CAC"]):,.2f} / {float(r["mean_NCAC"]):,.2f} '+r['unit'].split('_')[0],f'{float(r["ratio_means"]):.3f}',f'{float(r["exact_rank_P"]):.4f}']for i,r in enumerate(s)],'nums')
doc+="""<p>前三行来自三个 GEO 系列。第四行与第三行属同一项目，使用不同的定量流程。第五行的临床分组从第二行匹配而来，只作探索。<strong>五行不能算成五个独立队列。</strong></p>"""
notes=['按样本说明将 A154 列名与 GSM 和 condition 逐例匹配，确认标准 22 nt 序列。','按矩阵 Attribute 列。仅 2/22 与 6/20 为非零，检出与否的 Fisher 双侧 P＝0.123。','分母为 hsa- 开头的已知 miRNA 行之和。病例为 III 期，对照为 II 期。','使用此前保存的标准 22 nt 精确计数，分母为匹配人类成熟 miRNA 的 reads。本次核对标签并复算，未重新下载 FASTQ。log₂ Welch P＝0.0164，方向为下降，精确秩和 P＝0.20。','原始文件数字后缀与 GSE75473 样本编号匹配，缺少作者确认的跨库对照表。分母为 type 取值 miRNA 的计数之和。']
for i,r in enumerate(s):
 d=r['dataset']; group=[x for x in a if x['dataset']==d]
 doc+='<details><summary>'+labels[i]+'　'+d.rstrip('+*')+'　·　'+str(len(group))+' 份记录</summary><p class=small>'+notes[i]+'</p>'+table(['GEO 样本','原编号','组别','表达量','原始计数','分母','关联编号'],[[geo(x['GSM']),h(x['sample_id']),x['group'],f'{float(x["expression"]):,.4f}',x['raw_count'] or '—',x['denominator'] or '—',x['related_id'] or '—']for x in group],'nums')+'</details>'
doc+="""<h3>独立检测提供了什么信息？</h3>
<p><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10235869/">Krauss 等的多组织研究</a>直接比较了有无恶病质的消化道癌患者。图 1C 中腹直肌 miR‑122‑5p 较低，未达显著。图 3A 内脏脂肪（23 / 12）以及补图 S1b 皮下脂肪均未报告该靶点显著升高。图 1B 的 P＝0.0396 对应血清 CAC 与无癌对照，图 1D 的 P＝0.0367 来自 ROC 分析。</p>
<p><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC8465700/figure/Fig1/">Sun 等的图 1e</a>另有胃癌皮下脂肪 qPCR 验证。补表 S5 的第一项给出了确切链型和序列。图中 miR‑122‑5p 的柱低于 NCAC 参考值 1，作者未列该项精确 P 值。</p></section>
<section id="serum"><h2>03　血清中的名义阳性来自哪组患者？</h2>
<p><a href="https://www.mdpi.com/1718-7729/32/11/620">Karlsen 等，2025</a>纳入 168 名不可切除的局部晚期或转移性结直肠癌患者。作者用 Fearon 标准分组，以 CRP ≥ 10 mg/L 定义全身炎症。下表均为 <a href="https://pmc-oa-opendata.s3.amazonaws.com/PMC12651830.1/curroncol-32-00620-s001.zip">原补表</a> 中 hsa-miR-122-5p 的模型结果。倍数为 2 的 log₂FC 次方。</p>"""
desc=['全部 CAC / 全部 NCAC','有炎症 CAC / 无炎症 CAC','有炎症 CAC / 有炎症 NCAC','有炎症 CAC / 无炎症 NCAC','有炎症 CAC / 其余所有患者']
ns=['94 / 74','53 / 41','53 / 25','53 / 49','53 / 115']
doc+=table(['表及行号','比较','人数','倍数','原始 P','BH 校正 P'],[[r['table'][6:-5]+' · '+r['row'],desc[i],ns[i],f'{float(r["fold_change"]):.3f}',f'{float(r["P"]):.4f}',f'{float(r["FDR_BH"]):.4f}'] for i,r in enumerate(k)],'nums')
doc+="""<p><strong>S2D 的 1.475 倍为名义升高。</strong> 两组还相差炎症状态，校正后 P＝0.135。若只比较有炎症的两组，S2C 的效应量接近，原始 P＝0.0753。现有证据无法区分炎症和恶病质各自的作用。S3 的对照还包括无炎症的 CAC 患者。以上均为同一血清队列的汇总分析，无逐例标签。</p></section>
<section id="screen"><h2>04　候选研究与排除依据</h2>
<p class=small>下表包含同一研究的不同文件和验证环节。选择类别或检索关键词可查找候选，点击来源可打开原文或数据库。</p>
<div class=filters><select id=kind aria-label="按类别筛选"><option value="">全部类别</option>"""+''.join('<option>'+x+'</option>' for x in dict.fromkeys(x['类别'] for x in e))+"""</select><input type=search id=query placeholder="输入组织、物种、作者或编号" aria-label="查找记录"><small id=total>共 32 条记录</small></div>"""
doc+=table(['类别','来源','材料与分组','证据和限制'],[[h(r['类别']),link(r['链接'],r['来源']),h(r['标本与设计']),h(r['核查结果'])]for r in e],'screen')
doc+="""</section><section id="methods"><h2>05　检索范围、统计方法和证据缺口</h2>
<p>先按表型、标本和建库方式筛查，再在公开文件中查找成熟体。检索词覆盖 cachexia、cachectic、noncachectic、weight stable、weight loss、muscle wasting、C26、LLC、KPC 等，并组合 plasma、exosome、muscle、adipose、small RNA、microRNA 等。另从目标名称、作者、样本记录和引文追踪。</p>
<ul>
<li>按 accession 去重，GEO 宽检索取得 917 条系列、68 条样本记录。另查 290 条 SRA 记录、27 个 BioProject。ENA 主检索涉及 125 个项目的 3,087 个运行记录，包括常规 RNA-seq。以上是含非相关项的检索结果，不代表逐一下载了所有矩阵。</li>
<li>ArrayExpress 两轮检索按登记号合并为 43 条。BioStudies 另有 121 条。DataCite 两轮覆盖 499 个标识符，包含不同版本。另检索了 CNCB GSA-Human、OmicsDI、Zenodo CCAtlas 及中文网页。GEO 镜像、超级系列、子系列、相同样本和随访不单独计为生物学重复。</li>
<li>PubMed 两轮按记录号合并为 154 条，Europe PMC 八轮按来源和记录号合并为 458 条，另用 Crossref、OpenAlex 和 <a href="https://app.undermind.ai/projects/6b7ff3c4-fbe7-4d40-874f-88f7942bf054?path=/Cachexia%20versus%20noncachectic%20cancer%20miRNA%20cohorts">Undermind 的 62 条排序结果</a>追踪论文。文本扫描清单包括 30 份由 PMC 正文导出的文本及其他表格、附件和预印本，共 112 项。扫描不含嵌入图片的自动识别，另查阅了关键原图。</li>
<li>目标为 hsa-miR-122-5p 或其他物种的同源成熟 5p。同步查旧名 miR-122、MIMAT0000421、MIMAT0000246 和标准序列 TGGAGTGTGACAATGGTGTTTG。3p、宿主基因 MIR122HG 和仅覆盖 MIR122 区域的芯片信号不计。未列在差异名单中不等于未表达。</li>
<li>逐例数据采用双侧精确秩和检验，保留零值。用平均秩处理并列，枚举标签置换的秩和分布，取较小单侧尾概率的两倍并限制在 1 以内。均为未作跨队列校正的探索性 P 值。所有数值为正时另算 log₂ Welch 双侧检验。作者发表的血清结果采用 limma-voom，调整年龄和性别，BH 校正阈值为 0.05。</li>
</ul><h3>优先补齐的两份资料</h3>
<ol><li><strong>GSE210546</strong> 的血浆和骨骼肌原始计数中都有 5p。补齐 25 名癌症患者的 P/M 编号与 CAC 标签、各标本有效样本表，即可直接复算。若只提供临床指标，需包含六个月非自愿减重百分比、BMI 及性别和肌量判定依据。</li>
<li><strong>Li 等食管鳞癌血浆队列</strong> 的发现集有 CAC、NCAC 各 4 份。优先索取这 8 份的 5p 原始计数、文库量或归一化表达、组别及批次。验证集只在已有该靶点实测时才可纳入。两项均未联系作者。</li></ol></section>
<footer>本页可离线查看。完整检索式见 search.py、extra.py、extend.py，分组、复算与分母定义见 analyze.py。部分接口或原文不可用时另查公开索引和原始附件。结果不覆盖未公开或受限队列，无法据此排除其他癌种或亚群中的升高。</footer></main>
<script>
const select=document.querySelector('#kind'),q=document.querySelector('#query'),results=[...document.querySelectorAll('.screen tbody tr')];
function filter(){let n=0;for(let r of results){r.hidden=!!((select.value&&r.cells[0].textContent!==select.value)||!r.textContent.toLowerCase().includes(q.value.trim().toLowerCase()));if(!r.hidden)n++}document.querySelector('#total').textContent='显示 '+n+' / '+results.length+' 条记录'}
select.onchange=filter;q.oninput=filter;filter()
</script></html>"""
Path('miR122_CAC_report.html').write_text(doc,encoding='utf8')

