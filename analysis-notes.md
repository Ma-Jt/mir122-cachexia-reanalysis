# CAC 与成熟 miR-122-5p 跨库核查

2026 年 12 月 13 日。先打开 miR122_CAC_report.html。报告可在本地查看，论文与数据库链接需联网。

## 文件说明

- individuals.tsv 含已发表矩阵的 53 份标本、同一脂肪项目的 5 个追加文库和 34 份跨研究匹配记录。后两类分别以加号和星号标记。不能把全部行当作独立受试者。直接作图请先按 dataset 筛选单一研究。
- results.tsv 是分组统计。血浆采用 RPKM，含零值的矩阵未做 log₂ Welch 检验。exact_rank_P 为保留并列值的双侧精确秩和检验。Fisher 检验只描述检出与否。若所有数值非零，Fisher 列的 1 没有分析意义。
- serum_S2_S3.tsv 包含论文补表的同一靶点、5 个原始对比和行号，无逐例数据。
- GSE210546_pending.tsv 单列已匹配的癌症患者血浆和肌肉样本，49 行是标本数。最后两列有意留空，待确认映射与恶病质分组。不能以 caco 字段代填。
- evidence.tsv 包含 32 条研究、数据集与复核记录。GEO_index.tsv、archive_index.tsv、literature_index.tsv 和 undermind.tsv 为宽检索索引，存在非相关命中。标识符和检索批次可能重叠，不作独立研究数。文献索引优先按 DOI 归并，缺 DOI 时借助 PMID 或标题，临床证据再按研究和数据集人工去重。
- file_audit.tsv 是全文和附件的文本检索命中位置索引，未对图片作自动文字识别。source_checksums.tsv 是完整本地目录的来源清单。压缩包仅含重新生成主要比较所需的矩阵、分组表及血清附件，以及筛查索引和程序。完整候选文件在原工作目录 sources 中。

## 离线复算

在解压目录中，使用 Python 3.11，依赖版本为 numpy 2.2.6、scipy 1.14.1、openpyxl 3.1.5。运行 `python3 analyze.py` 后运行 `python3 report.py`。对 GSE174128 的 5 份追加数据，起点是已保存的序列计数汇总表，不能替代原始 FASTQ 的再处理。所有矩阵分析均不含新生成或插补的患者表达值。

检索代码 search.py、extra.py、extend.py 使用本机已安装的 NCBI Entrez 及 BioStudies 技能，并依赖 requests。查询语句见各脚本。OpenAlex 检索词为 cancer cachexia miRNA profiling skeletal muscle plasma adipose。ENA 的合并减重查询遇到服务器错误，拆为 weight loss、muscle loss、sarcopeni 和 weight stable 各自检索。DataCite 的第二轮扩大到 500 条上限。数据库会更新，重新联网检索的结果可能不同。catalog.py 与 audit.py 属于完整工作目录中的索引工具，后者需要 PyMuPDF。复算分析不需要调用它们。

## 关键矩阵

- [胃癌外泌体](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE221nnn/GSE221666/suppl/GSE221666_Summary_Known_miRNA.txt.gz)
- [腹直肌 RPKM](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE75nnn/GSE75473/suppl/GSE75473_miR_RPKM_normalised_counts_CC.txt.gz)
- [胃癌皮下脂肪 6 人表，本地保存为 gsefat.gz](https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM5287nnn/GSM5287696/suppl/GSM5287696_noncachexia3_miRNA_counts_anno.txt.gz)
- [腹直肌新测序](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE254nnn/GSE254878/suppl/GSE254878_smallRNAs_raw_counts.txt.gz)
- [待补分组的 GSE210546](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE210546)
- [血清 S2A–D 及 S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12651830.1/curroncol-32-00620-s001.zip)
