# 癌症恶病质与成熟 miR-122-5p · 跨库复核

- 分析助手为 `gpt-6.3-astra`
- 产出主题为恶病质与非恶病质分组的公共队列筛查、表达矩阵、逐样本汇总和复算
- 主要文件为 [miR122_CAC_report.html](miR122_CAC_report.html)

先打开 HTML 报告。复算包内有公共数据矩阵、程序、逐样本表、分组统计和来源索引。

- [完整复算包](CAC_miR122_reanalysis.zip) · [逐样本表](individuals.tsv) · [分组结果](results.tsv) · [证据表](evidence.tsv)
- [血清论文补表摘录](serum_S2_S3.tsv) · [GSE210546 待核分组](GSE210546_pending.tsv) · [原项目说明](analysis-notes.md)

按来源和组别分别使用数据。跨研究样本匹配和重叠队列在原表中有标记。GSE210546 缺少经确认的逐例恶病质分组，原有分组栏留空。

归档时将检索脚本中的本机路径改为用户主目录相对路径。在线检索可用环境变量 `LIFE_SCIENCE_SKILLS` 指向当前安装的技能目录。已保存的矩阵复算只需原说明中的 Python 依赖。
