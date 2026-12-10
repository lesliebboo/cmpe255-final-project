# 三门课教学计划（理解优先版）

> 编制日期：2026-10-27。依据：`~/workspace/course-materials/` 下 CMPE-256（34 文件）与 CMPE-272（34 文件）的实际精读结果，以及 CMPE-255 的 Canvas Modules 标题清单（见第 4 节，**暂定**）。
> 教学语言：中文为主，关键术语保留英文（讲课时中英对照）。
> 提交状态说明：本计划所列作业截止日期均为课程材料或作业要求中出现的日期；**所有作业的提交状态均为 UNKNOWN（未知），本计划不作任何“已交/未交”断言**。

---

## 1. 这份计划怎么教（How this plan teaches）

### 1.1 五条教学规矩

1. **理解优先（Understanding-first）**：每个概念先讲“它是什么、为什么需要它、一个具体例子”，再讲定义和公式，最后才做题。绝不先甩公式或先做题再补概念。
2. **全覆盖，但分深浅（Cover everything, mark depth）**：材料里的每一个点都会讲到，不跳过；但每个主题都标明深度：
   - **精讲**：完整讲解 + 例子 + 常见坑 + 一道自检题（答对才往下走）。适用于基础概念、易混点、作业与考试直接用到的内容。
   - **略讲**：概念 + 一个例子，不钻、不练。适用于厂商产品细节、历史沿革、参考性附录、工具走查。
3. **先演示再组装（Demonstrate before assign）**：任何组合题所用的每一个单件，必须先单独演示过。没单独教过的拼装，绝不直接布置。例如：先单独讲 support、confidence、lift 各自的算例，再讲 Apriori；先单独讲队列 vs 主题、at-least-once、幂等键，再讲 saga；先单独讲 chunk、embedding、向量检索，再讲完整 RAG。
4. **坑提前讲透（Pitfalls up front）**：每个新概念讲完，立刻主动讲清常见误解和易错点，不等学生自己踩坑才解释。
5. **错题先搞懂再往下（Master before moving on）**：一道题错了，先把对应的知识点彻底掰开讲清，再进入下一题或下一课，不赶进度。

### 1.2 每主题的固定结构

每个主题按以下结构讲：主题名 → 一两句大白话解释 → 要点 → 深度标记（精讲/略讲）及标记理由 → 来源文件 → 前置知识（学它之前必须会什么）→ 后续依赖（它会被后面的哪个主题用到）。

### 1.3 深度标记总览

- CMPE-256：共 33 个主题，其中精讲 29 个（含 4 个部分精讲：架构、提示工程、LLMOps、MCP 安全中各有一部分略讲）、略讲 4 个；另有 5 个路线图话题无文件（见 2.10 节）。
- CMPE-272：共 64 个主题，其中精讲 50 个（含部分精讲）、略讲 14 个；另有 Lecture-09 缺失 1 个主题、Lecture-11～14 四周未发布（见 3.11 节）。
- CMPE-255：共 8 个暂定主题，全部标为**暂定**，待文件核实后重标深度。

---

## 2. CMPE-256 路线图（Recommender Systems / Data Mining，教师 Vuppalapati）

按课程 Session 顺序排列。教材背景：Han & Kamber《Data Mining》、Ullman & Rajaraman《Mining of Massive Datasets》、Bing Liu《Web Data Mining》。

### 2.1 Session 1：导论与方法论总纲

**主题 2-1：课程全景与数据挖掘四任务**
- 大白话：数据挖掘就是从数据里找规律；四类任务是分类（预测类别）、聚类（自动分群）、关联（谁和谁常一起出现）、异常检测（找不正常）。
- 要点：Big Data 四 V（Volume、Velocity、Variety、Veracity）；结构化 / 半结构化 / 非结构化数据；ML 三类（Supervised、Unsupervised、Reinforcement）；Eager vs Lazy learning；Directed vs Undirected 挖掘；描述性 vs 预测性任务；Web Mining 三类（content、structure、usage）。
- 深度：**精讲**。理由：全课的词汇表和地图，后面每一课都引用这些词。
- 来源：`CMPE-256/Session1/CMPE256_Recommender Systems_Session_1_20260820.pdf`
- 前置：无。后依赖：全部后续主题。

**主题 2-2：KDD 九步与 CRISP-DM 六阶段**
- 大白话：KDD 和 CRISP-DM 都是“做数据挖掘项目的标准流程”，区别在于 KDD 偏学术九步、CRISP-DM 偏工业六阶段且可迭代。
- 要点：KDD 九步（理解领域 → 建目标集 → 清洗预处理 → 约简投影 → 选任务 → 选算法 → 挖掘 → 解释 → 巩固）；CRISP-DM 六阶段（Business Understanding、Data Understanding、Data Preparation、Modeling、Evaluation、Deployment，外圈可循环 + 模型性能监控）。
- 深度：**精讲**。理由：方法论底座；同时是 CMPE-255 crisp-dm 作业（11-03 截止）的直接依据，可跨课迁移。
- 来源：同上。
- 前置：主题 2-1。后依赖：主题 2-22（Apriori 实战）、Hackathon 两题、CMPE-255 crisp-dm。

**主题 2-3：工具与平台举例（WEKA、SPSS Modeler、IBM Netezza、HP HAVEn）**
- 大白话：知道业界 historically 用什么工具做挖掘即可，不用学会操作。
- 要点：各工具对应的分类 / 聚类 / 回归 / 关联算法举例；NOAA 潮汐数据集示例页。
- 深度：**略讲**。理由：背景性知识，不直接用于作业与考试。
- 来源：同上。
- 前置：主题 2-1。后依赖：无。

### 2.2 Session 2：内容推荐（Content-Based Recommendation）

**主题 2-4：效用矩阵（Utility Matrix）与长尾（Long Tail）**
- 大白话：效用矩阵就是“用户 × 物品”的评分表，绝大多数格子是空的——空不等于不喜欢；长尾就是网店能卖冷门货，所以必须给每人个性化推荐。
- 要点：稀疏矩阵；预测空格 vs 只找每行最高分；Netflix 百万美元奖（比自家算法好 10%）；电商 / 电影 / 新闻推荐场景。
- 深度：**精讲**。理由：推荐系统的起点概念；“空格 ≠ 不喜欢”是第一个大坑。
- 来源：`CMPE-256/Session2/CMPE256_RecommenderSystems_Session_RecommendationSystems_20260827.pdf`
- 前置：主题 2-1。后依赖：主题 2-5、2-8、Hackathon 题二。

**主题 2-5：物品画像（Item Profile）与文档特征发现**
- 大白话：给每个物品贴一串特征标签（电影：演员、导演、年份、类型）；文档没有现成标签时，就用它里面的词来刻画。
- 要点：电影物品画像示例；图书推荐课堂作业；去停用词 → 取 TF-IDF 最高的 n 个词作特征；文档相似度用 Jaccard distance 或 cosine distance。
- 深度：**精讲**。理由：内容推荐的核心操作；直接对应 Session 3 白板练习（物品画像打分表）。
- 来源：同上；另见 `Session3/CMPE256_InClass_DataScience_Research.pdf`（白板照片，仅部分可辨，见第 6 节）。
- 前置：主题 2-4。后依赖：主题 2-7、2-8、Session 5 代码。

**主题 2-6：NLP 预处理流水线**
- 大白话：把原始文本洗成机器能算的词：分句分词 → 小写 → 去标点 → 只留字母 → 去停用词 → 词干化 / 词形还原。
- 要点：NLTK 流水线（sent_tokenize / word_tokenize、Porter Stemmer、lemmatization 如 running / ran → run）；词性标注（Penn Treebank 词性表）；实体抽取；spaCy 演示；Bag of Words；Text-to-Sequence（含 `<START>`、`<UNK>`、`<PAD>`）。
- 深度：**精讲**。理由：TF-IDF 和信息检索的前置工序；词干化 vs 词形还原是易混点。
- 来源：同上。
- 前置：主题 2-5。后依赖：主题 2-7、2-15、2-16。

**主题 2-7：向量空间模型（Vector Space Model）与 TF-IDF**
- 大白话：把文档和查询都变成“词的权重向量”，词越罕见权重越高；TF 是词在本文档里多常见，IDF 是词在全库里多罕见，两者相乘就是 TF-IDF。
- 要点：TF 取值（0/1、词频、相对词频、SMART 归一化）；IDF 降权常见词；TF-IDF = TF × IDF；课堂算例（6 篇文档 × 7 个词的词频矩阵，算 (d₁, t₃) 与 (d₆, t₇)）；VSM 课堂作业（婚纱 / 玫瑰 / 钻戒四文档）。
- 深度：**精讲**。理由：全课最核心的公式之一；检索、推荐、RAG 三处都要用。
- 来源：同上。
- 前置：主题 2-5、2-6。后依赖：主题 2-8、2-16、2-17、2-20。

**主题 2-8：余弦相似度（Cosine Similarity）与 Jaccard 距离**
- 大白话：余弦相似度只看两个向量的夹角方向，不看长度——“sky”出现 200 次和 50 次的文档，方向仍接近。
- 要点：cos(x, y) = (x·y) / (||x||·||y||)，取值 1 / 0 / -1 的含义；数值特征缩放因子 α 会改变相似度判断（α=1 时 0.816、α=2 时 0.940、α=1/2 时 0.619）；用户相似度算例（注意：讲义前后两处结论不一致，Sriya & John 相似 vs Sriya & Shruti 相似——以表格原始评分为准自行验算，见第 6 节）；把空格当 0 算余弦是可疑做法。
- 深度：**精讲**。理由：核心公式 + 两个现成大坑（α 缩放、空格当 0），必须提前讲透。
- 来源：同上。
- 前置：主题 2-7。后依赖：主题 2-16、2-20、2-21。

**主题 2-9：分类器式推荐（以决策树为例）**
- 大白话：给每个用户单独训一个分类器，预测他会喜欢哪些物品。
- 要点：内节点是物品特征上的谓词，叶节点是 likes / doesn't like；Amazon 相关专利附录（US 8266003、US 8510307、US 8489603、US 8838618）。
- 深度：**略讲**。理由：概念性介绍，专利附录为背景；不作为后续主线。
- 来源：同上。
- 前置：主题 2-5。后依赖：无。

### 2.3 Session 3：聚类（Clustering）

**主题 2-10：距离度量（Distance Metrics）**
- 大白话：聚类先要定义“多近算一类”；最常用欧氏距离（直线距离）和曼哈顿距离（街区距离）。
- 要点：Euclidean、Manhattan / City block、Minkowski、Sup、Point symmetry、Cosine；数据矩阵（n × p）vs 相异矩阵（n × n）；标准化；二元变量处理。
- 深度：**精讲**。理由：聚类、推荐、检索共用的基础；距离选错则簇全错。
- 来源：`CMPE-256/Session3/CMPE256_DataMining_Session_3_Clustering_20260903.pdf`
- 前置：主题 2-1。后依赖：主题 2-11、2-12、2-13。

**主题 2-11：层次聚类（Hierarchical Clustering）与树状图**
- 大白话：从每个点自成一簇开始，不断把最近的两簇合并，合并过程画成一棵树（dendrogram），想切几簇就横切一刀。
- 要点：Agglomerative（自底向上）vs Divisive（自顶向下）；Single / Average / Complete Linkage；簇的 Radius 与 Diameter；何时停止合并；sklearn AgglomerativeClustering；颜色与美国城市分步演示。
- 深度：**精讲**。理由：聚类两大流派之一；linkage 选错会得出完全不同的树。
- 来源：同上。
- 前置：主题 2-10。后依赖：主题 2-13。

**主题 2-12：k-means 及其变体与局限**
- 大白话：先定 k 个中心点，把每个点分给最近的中心，再重算中心，循环到稳定；但它只擅长“圆滚滚”的簇。
- 要点：算法步骤分步示例；Mini-batch k-means（大数据加速）；Kernelized k-means（先映射高维再聚）；局限：线性簇边界、倾向超球形簇、大数据量慢；Color Compression（1600 万色 → 16 色）；Azure ML K-Means 实验（含 PCA 预处理）；消费者分群与 Car Dealers 课堂题。
- 深度：**精讲**。理由：最常用的聚类算法；局限性是理解题和应用题的高频考点。
- 来源：同上。
- 前置：主题 2-10。后依赖：主题 2-13。

**主题 2-13：聚类验证（Cluster Validation）与算法对照**
- 大白话：没有标签时怎么判断聚得好不好？看簇内够不够紧（Cohesion）、簇间够不够分（Separation）。
- 要点：Internal Measures（Cohesion / Separation）；相关性验证；Similarity Matrix 验证；sklearn 算法对照表（K-Means、DBSCAN 等参数与适用规模）；距离–算法配对表。
- 深度：**略讲**。理由：概念 + 一个例子即可；注意：DBSCAN、BIRCH、CURE、OPTICS、谱聚类、GMM 在本讲义中只有对照表提及，**没有专讲**，不要误以为学过。
- 来源：同上。
- 前置：主题 2-11、2-12。后依赖：Hackathon 评估思路。

### 2.4 Session 4：信息检索（Information Retrieval）

**主题 2-14：IR 系统架构与网络爬取**
- 大白话：搜索引擎分五步：预处理文档 → 建索引 → 搜索 → 排序 → 展示；爬虫负责先把网抓回来。
- 要点：Text Operations → Indexing → Searching → Ranking → UI；Query Operations（同义词扩展、relevance feedback）；Depth First vs Breadth First 爬取；已抓页面更新；SEO 与预定义元数据。
- 深度：**精讲**（架构部分）；爬取策略细节略讲。理由：架构是理解搜索引擎的骨架。
- 来源：`CMPE-256/Session4/CMPE256_LargeScaleAnalytics_Session_InformationRetrieval_20260910.pdf`
- 前置：主题 2-6。后依赖：主题 2-15、2-16。

**主题 2-15：Google 早期架构与倒排索引（Inverted Index）**
- 大白话：倒排索引就是“词 → 含这个词的文档清单”，查词不用全文扫；Google 早期架构就是爬虫、仓库、索引器、链接分析四段流水线。
- 要点：URLserver → storeserver（repository、docID）→ indexer（hits、barrels、forward index）→ anchors file → URLresolver → links 数据库 → PageRank（本讲义只说明由 links 数据库算出，**未展开 PageRank 公式与迭代**）；文档预处理全链（过滤 → 分词 → 归一 → Porter Stemmer 约 7 页 → 去停用词 → 多词短语 → 建倒排索引）；Common Crawl。
- 深度：**精讲**。理由：倒排索引是检索的基石；PageRank 在此只作概念了解，不展开公式。
- 来源：同上。
- 前置：主题 2-6、2-14。后依赖：主题 2-16、2-17。

**主题 2-16：布尔模型 vs 向量空间模型与余弦算例**
- 大白话：布尔模型只认“有 / 没有”，不认词频，效果差；向量模型给词加权再按相似度排序，效果好。
- 要点：Boolean Model（0/1 权重，缺点：不考虑词频与邻近度）；VSM（Salton 1989）；TF Scheme vs TF-IDF Scheme；余弦算例（D1、D2、Q 三向量，CosSim(D1,Q)=0.81、CosSim(D2,Q)=0.13，余弦下 D1 约为 D2 的 6 倍好）；查询类型（Keyword、Boolean、Phrase、Proximity、Full document、Natural language）。
- 深度：**精讲**。理由：检索模型的核心对比 + 可手算的算例，适合自检。
- 来源：同上。
- 前置：主题 2-7、2-8、2-15。后依赖：主题 2-17、2-20。

### 2.5 Session 5：Azure OpenAI、RAG、LLMOps 与余弦代码

**主题 2-17：RAG 流程（chunk → embedding → 向量检索 → Passage QnA）**
- 大白话：RAG 就是“先查资料，再带着资料问模型”，避免模型凭空编造；流程是切块 → 转向量 → 找最像的几块 → 拼进提示词 → 生成答案。
- 要点：Enterprise document search 与 Passage QnA PoC（NLP 研究论文 PDF）；Azure-Samples/azure-search-openai-demo；Document Clustering 与 Cluster Theme Generation；零样本租赁处理（custom NER，无标注、无微调）；Azure Cache for Redis 存向量。
- 深度：**精讲**。理由：Hackathon 题一的直接模板；chunk 大小与 top n 选择是实操关键。
- 来源：`CMPE-256/Session5/AzureOpenAIService_DataScience_Technical_20240408_v7.pdf`
- 前置：主题 2-7、2-8、2-16。后依赖：主题 2-21、2-27、Hackathon 题一。

**主题 2-18：Embeddings 与语义空间**
- 大白话：embedding 就是把一段文字变成一串数字（向量），意思越近的文字向量越近；这样“意思相近”就能用距离算出来。
- 要点：语义空间（semantic space）；Embedding models；Similarity Search with embeddings；temperature 参数对输出风格的影响。
- 深度：**精讲**。理由：RAG 与软余弦相似度的共同基础。
- 来源：同上。
- 前置：主题 2-8。后依赖：主题 2-17、2-20。

**主题 2-19：提示工程（Prompt Engineering）与微调（Fine-Tuning）**
- 大白话：提示工程是“把问题问清楚”的技术；微调是“拿自己的数据再训一轮模型”，贵但效果上限高。
- 要点：Prompt vs Completion；Prompt Engineering Guide（指令清晰、拆子任务、结构化指令、先解释再回答）；Prompt Chaining / Chunking；Few-Shot Reasoning；Chain-of-Thought；Selection-inference prompting；Token 概念（1 token ≈ 4 英文字符 ≈ 0.75 词，GPT-3 家族 Ada / Babbage / Curie / Davinci 与 token 上限）；微调适用情形（prompt 不够、内容超长、缓解幻觉）、数据格式与超参数、微调 vs few-shot 对照；基础模型发展线（BERT 340M → GPT-3 175B → Megatron-Turing 530B）；Self-attention 与词向量聚拢。
- 深度：**精讲**（提示工程与 token 部分）；微调机制细节略讲。理由：提示工程是 Agent 与 RAG 的日常工具；微调原理了解即可。
- 来源：`CMPE-256/Session5/AzureOpenAIService_Overall_Technical_20240918_v7.pdf`（2024 年 9 月版）与 `Session6/AzureOpenAIService_Overall_Technical_20240314_v7.pptx`（2024 年 3 月 GPT-3 时代版，两版对照阅读，见第 6 节）。
- 前置：主题 2-17。后依赖：主题 2-21、2-27。

**主题 2-20：余弦相似度代码五脚本（动手）**
- 大白话：把前面学的余弦相似度真正跑起来，从最简的 spaCy 两句话，到文档矩阵，再到考虑词义的软余弦。
- 要点：`D_cosineSimilarity.py`（spaCy 两句短语 doc.similarity）；`D_cosineSimilaritywithDocs.py`（3 篇 Trump 文档 + CountVectorizer + 3×3 相似度矩阵）；`D_cosineSimilaritywithDocs - Copy.py`（4 句玩具文档 TF-IDF，**注意：文件名带 Copy 但内容与上一个文件不同**，是简化版）；`D_cosineSimilaritywithDocsClass.py`（同批玩具文档，取前 2 篇作查询向量）；`D_cosineSimilaritywithDocsFoodItems.py`（gensim 软余弦，FastText 词向量，词与词相似度也计入）。
- 常见坑（讲代码前先讲透）：① `D_cosineSimilaritywithDocs.py` 中 `CountVectorizer(stop_words='english')` 紧接着被无参版本覆盖，**实际不去停用词**；② `D_cosineSimilaritywithDocsFoodItems.py` 末尾定义的是 `create_soft_cossim_matrix`，调用的却是未定义的 `soft_cosine_similarity_matrix`，**按原文运行会报 NameError**。
- 深度：**精讲**。理由：从概念到可运行代码的关键一跃；两个 bug 本身就是极好的教学点。
- 来源：`CMPE-256/Session5/InClassDemoCode/` 下 5 个 .py 文件。
- 前置：主题 2-7、2-8、2-18。后依赖：主题 2-21、Hackathon 题一。

**主题 2-21：LLMOps（Prompt Flow、评估、部署、监控、负责任 AI）**
- 大白话：LLMOps 就是“把 LLM 应用像正规软件一样做上线、评估、监控和迭代”，而不是只在 Playground 里玩一次。
- 要点：LLM Lifecycle（Ideating / Exploring → Building / Augmenting → Operationalizing）；成熟度模型；Prompt Flow（低代码 / 代码 / CLI / SDK / CI/CD 集成）；评估指标（Groundedness 有据可依、Relevance、Coherence、Fluency、Similarity）；多变体实验与 Evaluation Flows；部署到 managed online endpoint；监控（Safety and quality、Operational metrics、Costs）；负责任 AI（Hallucination、Jailbreaks、prompt injection）；团队协作（RBAC、Cost Management、CI/CD）。
- 深度：**精讲**（RAG、评估指标、监控概念）；Azure 产品操作细节略讲。理由：Hackathon 部署要求（validation、monitoring、retraining）的方法论来源。
- 来源：`CMPE-256/Session5/SJSU Workshop - LLMOps on Azure - Full.pdf`
- 前置：主题 2-17、2-19。后依赖：主题 2-25、Hackathon 两题。

### 2.6 Session 6：关联规则挖掘（ARM）

**主题 2-22：Support / Confidence / Lift**
- 大白话：Support 是“这个组合多常见”，Confidence 是“买了 A 的人有多大比例也买 B”，Lift 是“比随机共现强多少倍”。
- 要点：Support(A) = 含 A 的交易数 / 总交易数；Confidence(A→B) = Support(A∪B) / Support(A)；Lift(A→B) = Confidence(A→B) / Support(B)；Lift = 1 独立、>1 正相关、<1 负相关；算例（Burger→Ketchup：confidence 33.3%、lift 3.33；Milk & Diapers → Beer：support 40%、confidence 67%）；规则有效需同时满足 minsup 与 minconf。
- 深度：**精讲**。理由：三个公式是 ARM 的全部地基，必须各自先算例过关。
- 来源：`CMPE-256/Session6/CMPE256_DataMining_Session8_ARM_20261001.pdf`
- 前置：主题 2-1。后依赖：主题 2-23、2-24、Hackathon 题二。

**主题 2-23：Apriori 原理与频繁项集生成**
- 大白话：Apriori 原理是“频繁项集的子集一定频繁”——反过来，不频繁的项集，它的超集一定也不频繁，直接剪掉，省掉指数级搜索。
- 要点：k 项集候选数 M = 2^k – 1；Candidate Generate（Join 连接 + Prune 剪枝再复核）；超市交易 T1–T7 分步示例；规则生成步骤；仅列名未展开的算法（Predictive Apriori、Tertius、CLOSET、MAFIA、ECLAT、CHARM）。
- 深度：**精讲**。理由：ARM 的核心算法；剪枝思想是理解重点。
- 来源：同上。
- 前置：主题 2-22。后依赖：主题 2-24、Hackathon 题二。

**主题 2-24：apyori 实战（store_data.csv）**
- 大白话：用现成库对 7501 笔商店交易跑一遍关联规则，看真实输出长什么样。
- 要点：`cmpe297_arm.py`（apyori，min_support=0.009、min_confidence=0.2、min_lift=3、min_length=2）；讲义版参数不同（min_support=0.002），注意区分；数据形态（每行一笔交易、最多 20 列商品、无表头）；WEKA / mlxtend / Azure AI Gallery 对照。
- 常见坑（先讲透）：records 生成时对每格做 `str(...)`，空单元格会变成字符串 `'nan'` 并作为一个“商品”参与挖掘；文件头注释日期为 2019 年，是旧课（CMPE 297）沿用代码。
- 深度：**精讲**。理由：从理论到真实数据的动手环节；'nan' 陷阱是数据清洗意识的绝佳例子。
- 来源：`CMPE-256/Session6/InClassCodeDemos/cmpe297_arm.py`、`store_data.csv`。
- 前置：主题 2-22、2-23。后依赖：Hackathon 题二。

### 2.7 Session 8：Agent（Foundry 与三个笔记本）

**主题 2-25：Agent 基础（threads、tool calling、ReAct、memory）**
- 大白话：Agent 就是“能感知、规划、调工具、有记忆、能行动”的程序；thread（会话线程）是它的记忆核心。
- 要点：Before vs After AI Agents；Agent 能力谱系；Agentic patterns（planning、tool calling、memory）；“Only make a mistake once”（有记忆则错误只犯一次）；构建三分法（SaaS Copilot Studio / PaaS Foundry / IaaS 自建）；企业就绪（Managed orchestration、Network isolation、Managed threads、OBO-auth、Observability、Guardrails）；设计模式（RAG Agent、Code Generation Agent、Multi-Agent System、Multi-Domain Agents System）。
- 深度：**精讲**。理由：Hackathon 题一的架构词汇表。
- 来源：`CMPE-256/Session8/Azure AI Agents - Debugged - L300.pdf`
- 前置：主题 2-17、2-19、2-21。后依赖：主题 2-26、2-27、2-28、2-29、Hackathon 题一。

**主题 2-26：Foundry 平台（Prompt Agent vs Hosted Agent、部署与运营）**
- 大白话：Prompt Agent 是“只配行为、不自带运行时”，Hosted Agent 是“自带代码、平台帮你跑”；不确定时先从 Prompt Agent 开始。
- 要点：Agent 演进谱系（Simple prompt agent → Multi-agent system → Long-running agent harness）；Control plane / Project data plane 与权限边界错误；Knowledge grounding（Foundry IQ、1400+ 预建连接与 MCP 工具）；MCP 与 A2A；Memory（Built-in memory、Memory Store、Scope、一条记忆的生命周期）；Voice agents；Routines vs Workflows；分发（五种分发面、一键发布到 M365 Copilot 与 Teams）；可观测性四阶段（OBSERVE → EVALUATE → OPTIMIZE → MONITOR）；Identity 与治理（Entra Agent ID、Agent 365）。
- 深度：**略讲**（平台操作与产品细节）；其中“Prompt vs Hosted 选择指南”与“可观测性四阶段”两个概念精讲。理由：厂商平台细节会过期，概念可迁移。
- 来源：`CMPE-256/Session8/Foundry Agent Service L300 Pitch Deck.pdf`
- 前置：主题 2-25。后依赖：主题 2-30、Hackathon 题一。

**主题 2-27：LangGraph Agentic RAG 笔记本（动手）**
- 大白话：用图结构搭一个“会自己决定要不要查资料、查到的资料行不行、不行就换个问法再查”的 Agent。
- 要点：LangGraph StateGraph + MessagesState；节点（generate_query_or_respond、Grade documents、Rewrite the question、Generate an answer）；条件边（conditional edge）按 tool call 分流；ToolNode；InMemoryVectorStore + OpenAIEmbeddings；RecursiveCharacterTextSplitter；知识源为 Lilian Weng 博客；Mermaid 图可视化；LangSmith trace。
- 深度：**精讲**。理由：Hackathon RAG Agent 的可直接改写模板（把博客换成 Cisco / Agilent / SEC / Food Security 数据源即可）。
- 来源：`CMPE-256/Session8/InClassDemoFiles/LangGraph_LangChain_agents.ipynb`
- 前置：主题 2-17、2-19、2-25。后依赖：Hackathon 题一。

**主题 2-28：Supervisor 多智能体笔记本（动手）**
- 大白话：一个主管 Agent 协调多个专业子 Agent——主管只做路由决策，不碰底层 API；子 Agent 被包装成工具。
- 要点：Calendar agent 与 Email agent 两个子 Agent（演示用 stub，非真实 API）；工具描述（description）写得清晰是路由准确的关键；主管只收子 Agent 最终答复；Human-in-the-loop（HumanInTheLoopMiddleware + InMemorySaver，中断事件逐条批复）；ToolRuntime 传额外上下文。
- 深度：**精讲**。理由：与 Hackathon 的 Manager Agent + 四个领域 Agent 一一对应，是最直接的架构参照。
- 来源：`CMPE-256/Session8/InClassDemoFiles/PersonalAgent.ipynb`
- 前置：主题 2-25。后依赖：Hackathon 题一。

**主题 2-29：Handoff / 状态机笔记本（动手）**
- 大白话：Agent 随任务阶段切换行为——客服例子里，走到哪一步就用哪一步的 prompt 和工具，像状态机一样流转。
- 要点：State machine pattern；Handoff orchestration pattern；AgentState 扩展与 SupportStep；STEP_CONFIG（每步含 prompt、tools、required_state）；@tool + ToolRuntime + Command 更新状态；@wrap_model_call 的 apply_step_config；thread_id 对话测试。
- 深度：**精讲**。理由：Hackathon“Manager 分类 → 交接给领域 Agent → 回汇总”的路由，可用此模式实现，比 supervisor 更显式。
- 来源：`CMPE-256/Session8/InClassDemoFiles/handoffsAgent.ipynb`
- 前置：主题 2-25。后依赖：Hackathon 题一。

### 2.8 Session 9：MCP（Model Context Protocol）

**主题 2-30：MCP 协议（三角色、三原语、传输）**
- 大白话：MCP 是 AI 应用接外部工具的“USB-C 口”——不用给每个系统写定制代码；Host 跑模型、Client 发请求、Server 暴露工具和数据。
- 要点：三角色（Host / Client / Server）；三原语（Tools 模型控制、Resources 应用控制、Prompts 用户控制，另有 Sampling）；JSON-RPC 通信；HTTP (SSE) 与 STDIO 两种传输；有 MCP vs 无 MCP 的部署对照；明确 MCP 不是什么（不是模型、不是 Agent；本身不提供身份认证 / 授权；本身不提供传输安全）。
- 深度：**精讲**。理由：Agent 接工具的标准方式；“MCP 不是什么”是第一纠错点。
- 来源：`CMPE-256/Session9/SJSU_MCP_20261022.pdf`
- 前置：主题 2-25。后依赖：主题 2-31、Hackathon 题一。

**主题 2-31：MCP 安全（威胁与最佳实践）**
- 大白话：工具描述能被恶意改写诱使模型选错服务器、token 能被偷、会话能被劫——接工具必须同时接安全。
- 要点：分层威胁（弱认证与凭证盗窃、Tool Poisoning / Tool Shadowing、Session Hijacking、模型供应链篡改、Data Exfiltration、基础设施层）；最佳实践（只用批准的 MCP Server、OAuth 2.1、RFC 9728 PRM、RFC 7591 DCR、MISE token 校验、HTTPS 与 Bearer 头、密钥进 Azure Key Vault、日志不暴露敏感数据）；AI Gateway 收益（集中校验、限流、熔断、治理）。
- 深度：**精讲**（威胁模型与原则）；微软内部实现细节（MISE、Entra 配置步骤）略讲。理由：安全是 Agent 作业的加分项和面试高频点；注意部分幻灯片标注 MICROSOFT CONFIDENTIAL，不宜当作公开规范原文引用。
- 来源：同上。
- 前置：主题 2-30。后依赖：Hackathon 题一。

### 2.9 Hackathon 综合应用（两道题）

**主题 2-32：Hackathon 题一——Agentic AI 管理咨询平台（综合）**
- 大白话：把前面学的 RAG + 多智能体 + MCP 拼成一个“AI 咨询公司”：Manager Agent 分类并分发，四个领域 Agent 各查各的资料库回答，最后汇总。
- 要点：架构（Manager Agent 下挂 Technology、Cisco/IBM/Google；Clinical、Clinical PDFs / Agilent；SEC、Cisco SEC 2025 / Agilent SEC 2025；Corporate Responsibility、Food Security）；RAG 平台图（Query → Knowledge Embeddings → IR Search → Prompt + Knowledge → LLM → Response；Orchestrator 用 RabbitMQ 或 REST）；数据源清单（Agilent.txt、DataSource-Cisco.txt、Google GCP.txt 均为链接清单而非正文；Clinical.zip 四类论文 + 临床 CSV；FoodSecurity.zip FAO SOFI 2023 + 2024；SEC zip Agilent / Alphabet / Cisco 申报 PDF 共 5 份）；示例提问（限定 2023 / 2024 报告语境：粮食不安全原因、战区营养不良、涨价影响）；七个评分维度方向（多智能体编排、领域知识 grounding、RAG 引用、智能推荐、跨域推理、可解释与评估、商业价值——以任务书与课程要求为准，任务书本身未印评分标准，见第 6 节）。
- 深度：**精讲**。理由：综合应用题，前面所有单件在此汇合。
- 来源：`CMPE-256/Hackathon/SJSU_CMPE256_Hackathon_20261017_v7_Release.pdf` 及 Hackathon 数据源文件。
- 前置：主题 2-17、2-21、2-27、2-28、2-29、2-30。后依赖：无（终点）。

**主题 2-33：Hackathon 题二——结账市场篮子推荐系统（综合）**
- 大白话：购物车每加一件商品，就按历史交易数据推荐常一起买的商品；组合变了推荐跟着变；没见过的组合要优雅处理，不能乱推。
- 要点：迭代推荐流程（空购物车 → 加一件 → ranked 推荐列表 → 再加一件 → 动态更新 → 直至结账）；容错要求（无对应模式时不展示无关推荐）；部署要求（FastAPI 或微服务接入结账系统；validation、monitoring、retraining）；数据（Retail.zip 内 CMPE256_Hackathon_market_basket_analysis_Release.csv）；结账门户示例（安防电子产品 SKU：Axis 摄像机、Bosch 面板、探测器、NVR 等）。
- 深度：**精讲**。理由：Session 6 关联规则的直接落地 + 部署意识。
- 来源：同上任务书；`CMPE-256/Hackathon/Retail.zip`。
- 前置：主题 2-22、2-23、2-24、2-21。后依赖：无（终点）。

### 2.10 本批文件中没有的路线图话题（缺口，不纳入教学）

课程 Session 1 路线图还列出以下话题，但**本批文件中没有任何对应课件**，只能先记为缺口，待后续文件补齐后再排课：Time Series Modeling 与 TimeGPT（10/22，医疗用例）、音视频信号挖掘与聊天机器人（10/29）、流式架构与边缘设备推荐（11/05，网络安全用例）、大数据到边缘设备（11/12，零售用例）、超参数与 AutoML（11/19）。Session 7（Midterm）文件夹为空，期中考试本身无课件留存。

---

## 3. CMPE-272 路线图（Enterprise Software Platforms，教师 Andrew Bond）

按大纲 15 周课表顺序排列。成绩构成（大纲）：Term Project 33%（报告 3% + 演示 PPT 3% + 现场 demo 12% + GitHub 代码 15%）、Final 25%、Homework 7 次 22%、In-Class 14 次 10%、Midterm 10%。Sec 49 Final 为 12 月 9 日 17:30–19:30。期中覆盖 Session 1–7（已过，复习时以期中学习指南为目录回查）。

### 3.1 Lecture-01：第 1 周导论 + Ansible

**主题 3-1：企业应用特征与企业架构（TOGAF / Zachman）**
- 大白话：企业应用不是普通 App——要持久化、要并发、要集成、要可观测、要安全；企业架构就是给“业务 + IT 全景”画一张有规矩的图。
- 要点：企业应用特征（数据持久化、并发访问、数据多态、CI/CD、RAS/DR、集成与可观测性、数据安全、AAA 认证 / 授权 / 审计）；TOGAF 对 enterprise 的定义；Zachman Framework；TOGAF ADM / Content / Capability Framework；架构的价值（业务效率、IT 效率、投资回报与风险）；12 个主题单元总览；默认大项目（企业 HR Portal 概念验证：SSO/AD + SSL/TLS、员工数据门户、GitHub / Jenkins 集成）。
- 深度：**精讲**（特征与架构必要性）；框架细节略讲。理由：全课总纲；期中 Session 1 考点。
- 来源：`CMPE-272/Lectures/Lecture-01_CMPE-272_Bond_FA26.pdf`
- 前置：无。后依赖：全部后续主题；项目报告结构（主题 3-62）。

**主题 3-2：Ansible（无 agent 自动化）**
- 大白话：Ansible 不用在每台机器上装 agent，靠 SSH 就能批量管机器；playbook 就是用 YAML 写的操作剧本。
- 要点：无 agent（SSH / PowerShell / API）、Python / YAML、意图式（intent-based）；组件 inventory、modules、plugins、playbooks；ad-hoc 命令 vs playbook；playbook 结构（hosts、tasks、handlers、vars、vars_files、register、facts、magic variables 如 hostvars / groups）；handler 仅在 play 末运行一次、仅被 notify 才运行；privilege escalation（become / become_user / become_method）；异步任务（async / poll）；roles 目录结构；check / diff / syntax-check 模式；Cisco ASR9K OS 升级实例；HW1（两台 VM 部署 8080 端口 webserver，页面显示 “Hello World from SJSU-X”，含 deploy 与 undeploy 两个 play）。
- 深度：**精讲**。理由：handler 运行机制与 become 是经典易错点；HW1 直接用。
- 来源：同上。
- 前置：主题 3-1。后依赖：主题 3-6（Puppet / Chef / Ansible 对比）、主题 3-33（Jenkins）。

### 3.2 Lecture-02a：第 2 周企业基础设施（OS / 身份 / 文件系统 / 存储）

**主题 3-3：OS 基础与 Linux 管理**
- 大白话：先搞清操作系统管什么——进程、内存、启动、服务——再谈企业级管理。
- 要点：进程地址空间（text / data / BSS / 堆 / 栈）；多任务 / 多进程 / 多线程；单核 vs 多核；OS 类型（单 / 多任务、单 / 多用户、分布式、模板化、轻量 CoreOS、嵌入式 / 实时）；Unix 谱系与 Linux 1991 年起源、Tanenbaum–Torvalds 争论；RHEL / CentOS（CentOS 8 终结转 CentOS Stream）与衍生版；Debian（APT）、Ubuntu（LTS）、SUSE（YaST）；容器 OS（CoreOS / etcd / fleet / flannel、RancherOS、Project Atomic、Mesosphere DC/OS）；Windows、macOS（NeXT 渊源）；daemon、cron（crontab 格式）；启动流程 BIOS → MBR → GRUB → kernel → init；运行级别；systemd（取代 init.d，unit 文件、声明式配置）；GNU / GPL vs BSD / MIT 许可；负载均值（1 / 5 / 15 分钟）与性能工具（vmstat、htop、dstat、iftop、nethogs、iotop、iostat、netstat、mpstat、DTrace）。
- 深度：**精讲**（systemd、启动流程、负载均值、进程模型）；OS 家族沿革略讲。理由：期中 Session 2 考点；systemd 取代 init.d 是必考辨析。
- 来源：`CMPE-272/Lectures/Lecture-02a_CMPE-272-Bond_FA26.pdf`（完整版 160 页为准；`Lecture-02a-SESSION` 37 页为课堂精简版，只用于确认课堂实际讲了哪些页）
- 前置：主题 3-1。后依赖：主题 3-4、3-5。

**主题 3-4：身份管理（SAML / OAuth 2.0 / OIDC / AD / LDAP）**
- 大白话：身份管理回答三个问题：你是谁（认证）、你能干什么（授权）、去哪查（目录）；SAML 管认证、OAuth 管授权委托、OIDC 是 OAuth 之上的身份层。
- 要点：IDM vs 目录；SAML 2.0（协议 / bindings / profiles、SSO 最重要）；OpenID / OpenID Connect；OAuth 2.0（授权委托，区别于 OATH）；身份提供商（OneLogin、Okta、Auth0、Duo）；目录服务 X.500 / DIT / DN / RDN、LDAP；Active Directory 角色（AD DS、AD CS 与 PKI / x.509 / 证书链 / CRL、AD FS 跨组织联邦与 Web SSO、AD RMS、AD LDS）。
- 深度：**精讲**。理由：SAML / OAuth / OIDC 三者分工是最高频易混点；期中自测原题。
- 来源：同上。
- 前置：主题 3-3。后依赖：主题 3-29（策略即代码与供应链安全预告）、项目 SSO 要求。

**主题 3-5：文件系统与存储（VFS、inode、page cache、RAID、三类存储）**
- 大白话：文件系统是“文件怎么存在磁盘上”的规矩；存储分三类：块存储像裸硬盘、文件存储像共享文件夹、对象存储像带标签的仓库。
- 要点：本地文件系统（NTFS、EXT4、HFS+、ZFS）；网络 / 分布式（NFS、CIFS / Samba、AFP、HDFS、Ceph）；伪文件系统（procfs、devfs、tmpfs）；Linux VFS（superblock、dentry、inode）；dcache / inode cache / page cache（写回、4KB 页、fsync、脏页刷盘时机）；Ext4、NTFS（MFT）、ZFS（128 位、事务、快照）、NFS、GFS；Btrfs、ReFS、WAFL、FUSE；HDD vs SSD（SATA / PCIe / NVMe / NVMe-oF）；RAID；存储网络术语（SAN / FC / SCSI / iSCSI / FICON / VSAN / FCIP、LUN）；块 / 文件 / 对象三类对比；企业 vSAN vs Ceph。
- 深度：**精讲**。理由：VFS 三元数据、page cache 脏页时机、三类存储访问方式与适用场景均为期中自测原题。
- 来源：同上。
- 前置：主题 3-3。后依赖：主题 3-51（数据存储选型）、主题 3-55（湖仓）。

**主题 3-6：配置管理对比（Puppet / Chef / Ansible）与声明式 vs 命令式**
- 大白话：Puppet 用声明式语言、Chef 用 Ruby DSL、Ansible 用 YAML 且无 agent；声明式是“说清想要什么状态”，命令式是“一步步下命令”。
- 要点：三者对照；声明式 vs 命令式 shell 脚本对照；自动化价值；课堂练习（用 LLM 写情感分析程序，Positive / Negative / Neutral，附完整 ChatGPT 会话记录；HackerRank 三道题 prompt engineering 加分项）。
- 深度：**略讲**。理由：概念 + 对照表即可；Ansible 实操已在主题 3-2 精讲。
- 来源：同上。
- 前置：主题 3-2。后依赖：主题 3-33。

**主题 3-7：SNMP 专题（Deep Dive，延伸参考）**
- 大白话：SNMP 是“远程问设备状态、收设备报警”的老协议；v3 之前 community 是明文，等于没锁。
- 要点：manager / agent / MIB 三元组；UDP 161（轮询）与 162（通知）；Get / GetNext / Set / GetResponse / Trap / Inform；MIB 与 SMI / ASN.1 读法；OID 层级（ifInOctets = 1.3.6.1.2.1.2.2.1.10）；SNMPv2c 明文风险与收敛（ACL、view）；SNMPv3（USM 认证 / 加密、VACM、context、安全级别 noAuthNoPriv / authNoPriv / authPriv）；Net-SNMP 工具；NX-OS 配置；排障（抓包、慢查询定位）。
- 深度：**略讲**。理由：Lecture-02a 中“远程管理”一节的专题深化；本身不属期中 Session 2 考点清单，但与 Lecture-14 可观测性相关。
- 来源：`CMPE-272/SNMP Deep Dive.pdf`
- 前置：主题 3-3。后依赖：Lecture-14（缺口，见 3.11 节）。

### 3.3 Lecture-02b：第 2 周企业基础设施（网络）

**主题 3-8：网络基础复习与 QUIC**
- 大白话：OSI 七层和 IP 编址是既有知识快速过；QUIC 是跑在 UDP 上的新传输协议，自带加密和多路复用，不怕队头阻塞。
- 要点：OSI 七层、IP 数据网、路由器 / 交换机 / 网桥 / hub、ping / telnet / ssh / ifconfig / ip、IPv4 分类 / 子网 / 掩码 / 组播 / VLSM、IPv6 参考表；QUIC（基于 UDP、自带可靠性 / 排序 / 拥塞控制、多路复用无队头阻塞、内置 TLS 1.3、连接迁移 connection ID、0-RTT / 1-RTT 快速建连）与 HTTP/3。
- 深度：**精讲**（QUIC 部分）；OSI / IP 复习略讲。理由：QUIC 在传输层之上加了什么、如何避免队头阻塞是期中原题。
- 来源：`CMPE-272/Lectures/Lecture-02b_CMPE-272-Bond_FA26.pdf`（完整版 181 页为准；`Lecture-02b-SESSION` 33 页为课堂精简版）
- 前置：主题 3-3。后依赖：主题 3-9、3-10。

**主题 3-9：VLAN / 802.1Q / STP**
- 大白话：VLAN 是把一个物理交换网络逻辑切成多个广播域；trunk 是让多 VLAN 共用一条链路的打标签技术；STP 是防环路的算法。
- 要点：L2 桥接 vs L3 路由（路由改写 MAC）；单播 / 广播 / 组播；VLAN（广播域逻辑分区）；VLAN trunk（ISL、IEEE 802.1Q，4 字节 tag、0x8100、12 位 VLAN ID、3 位优先级、CFI、native VLAN）；VTP（server / client / transparent）；EtherChannel（PAgP、802.3ad LACP）；SVI 与 routed port 配置示例；L2 转发表（CAM / MAC 表，源 MAC 学习、未知单播泛洪）；STP（Radia Perlman 算法、无环拓扑、备份链路）与 802.1D / 802.1s MSTP / 802.1w RSTP 及 Cisco 特性（PVST / PVST+、UplinkFast、BackboneFast、BPDU Guard / RootGuard / LoopGuard / UDLD）；L2 接入环形（V 形）vs 无环（U 形）设计；Linux bonding 驱动。
- 深度：**精讲**。理由：VLAN、trunk、802.1Q、CAM 表、STP 全是期中 Session 2 明确考点。
- 来源：同上。
- 前置：主题 3-8。后依赖：主题 3-10。

**主题 3-10：路由（OSPF / BGP）与企业多宿主**
- 大白话：IGP 管一个自治域内部怎么走（OSPF 算最短路），BGP 管自治域之间怎么走（策略说了算）；多宿主就是一家企业接多个运营商防断网。
- 要点：TCP vs UDP（含滑动窗口）；IGP vs EGP（AS 概念；IGP：RIP / RIPng、IGRP、EIGRP DUAL、IS-IS、OSPF；唯一 EGP：BGP）；距离向量 vs 链路状态；有类 vs 无类路由、CIDR 与 VLSM 示例（192.168.128.0/28）、RFC 1918 私网段；OSPF（Dijkstra、泛洪 LSA、层次化 area 与 ABR / ASBR / backbone）；BGP（路径向量、eBGP / iBGP、OPEN / UPDATE / KEEPALIVE / NOTIFICATION、策略主导性能）；企业 BGP 多宿主四种场景（同 PE/CE、不同 PE 单 CE、不同 PE/CE、多 ISP）。
- 深度：**精讲**。理由：IGP vs EGP、BGP、eBGP / iBGP、多宿主均为期中原题。
- 来源：同上。
- 前置：主题 3-9。后依赖：主题 3-11。

**主题 3-11：NAT / 数据中心架构 / 计费（SESSION 版专属内容）**
- 大白话：NAT 让多个内网主机共享一个公网地址；现代数据中心用 Leaf/Spine 取代传统三层；计费分 CIR（硬上限）和 P95（允许突发）两种算法。
- 要点：NAT（inside local / global、outside local / global；静态 NAT、动态 NAT、超载 PAT）；管理 / 控制 / 数据平面区分；Clos 网络（1953 年 Charles Clos、crossbar、队头阻塞演进）；传统数据中心（fat tree、单最佳路径问题）vs Leaf/Spine Clos 架构（ToR leaf、spine、leaf 间不互联）；Cisco ACI（VTEP、VXLAN、分布式映射、无 STP 的全网状无环）；数据中心计费 CIR（承诺信息速率、硬上限、无突发）vs P95（95 百分位计费、每 5 分钟采样、允许突发）；Wireshark（抓包与协议栈对照）。
- 深度：**精讲**。理由：P95 / CIR、控制 / 数据平面、Clos / Leaf-Spine 均为期中 Session 2 明确考点；**注意：这部分内容只在 SESSION 精简版中展开，完整版 02b 前段未展开或在后段——复习时以 SESSION 版为准补全**。
- 来源：`CMPE-272/Lectures/Lecture-02b-SESSION_CMPE-272-Bond_FA26.pdf`
- 前置：主题 3-10。后依赖：主题 3-12。

**主题 3-12：QoS 与延迟模型、接入网与物理介质**
- 大白话：QoS 指标就是“网络好不好”的量尺；延迟由处理、排队、传输、传播四部分组成。
- 要点：QoS 指标（吞吐、延迟、抖动、误码率 / BER、丢包、优先级、可用性）；丢包与延迟四来源（处理、排队、传输 L/R、传播 d/s）、traceroute 实例；吞吐（瓶颈链路决定端到端速率）；接入网（cable HFC / FDM / CMTS、DSL / DSLAM、家庭网 WiFi / 路由器 / NAT、WLAN 802.11b/g/n、4G / 5G）；物理介质（双绞线 / 同轴 / 光纤 / 无线电）；包交换（存储转发、排队延迟与丢包、转发 vs 路由）；数据中心三层（接入层 L2 交换 / 链路聚合 / 端口安全 / QoS / ARP 检测 / VACL / STP / PoE / PXE；汇聚层 ACL / 路由 / VLAN 间路由 / 冗余负载均衡；核心层高速低延迟高可靠、FCAPS、云互联）。
- 深度：**略讲**。理由：背景性广度内容；QoS 延迟模型与 Lecture-04 的 SLO、Lecture-14 的可观测性呼应，概念了解即可。
- 来源：`CMPE-272/Lectures/Lecture-02b_CMPE-272-Bond_FA26.pdf`
- 前置：主题 3-8。后依赖：主题 3-20（SLO）。

### 3.4 Lecture-03：第 3 周应用框架与 API

**主题 3-13：IPC 演进与 REST 架构约束**
- 大白话：服务之间怎么说话，经历了 RPC、CORBA、SOAP，到 REST；REST 的规矩就是 client-server、无状态、可缓存、分层、统一接口。
- 要点：遗留与现代 IPC（RPC、CORBA、SOAP、WSDL、UDDI、Java RMI、XML / JSON RPC、.NET / WCF、Apache Thrift、Google Protocol Buffers）；REST（Fielding）架构约束与追求的架构属性（可扩展性、简单性、性能、可修改性、可见性、可移植性、可靠性）；RAML（YAML 描述 REST API，Jukebox API 示例）。
- 深度：**精讲**。理由：期中 Session 3 考点；REST 约束是 API 设计的判断标准。
- 来源：`CMPE-272/Lectures/Lecture-03_CMPE-272-Bond_FA26.pdf`
- 前置：主题 3-8。后依赖：主题 3-14、3-18。

**主题 3-14：Protobuf 与 gRPC**
- 大白话：Protobuf 是“写一份 .proto 定义，生成各语言读写代码”的二进制序列化；gRPC 就是基于它 + HTTP/2 的远程调用。
- 要点：.proto 定义、编译生成访问类、比 XML 小 3–10 倍、快 20–100 倍；gRPC 四种调用（unary、server streaming、client streaming、bidirectional streaming）；HTTP/2 多路复用 / 头部压缩；HTTP/3 实验支持。
- 深度：**精讲**。理由：四种调用方式是期中自测原题。
- 来源：同上。
- 前置：主题 3-13。后依赖：主题 3-16。

**主题 3-15：ESB 与企业集成模式（EIP）**
- 大白话：ESB 是“企业消息总线 + 翻译 + 路由”的集成中枢；EIP 是 Hohpe / Woolf 总结的 60+ 个集成套路，分通道、消息、路由、转换、端点五类。
- 要点：ESB 功能（分发、统一通信、订阅、松耦合、互操作、可扩展、业务流程自动化、遗留集成、实时分析）；消息总线 / 消息队列；EIP 五类（通道类：点对点、发布订阅、死信通道、保证投递、消息总线；消息构造：事件消息、请求-回复、关联标识、返回地址；路由类：基于内容路由、过滤器、动态路由、接收者列表、拆分器、聚合器、重排序器、组合消息处理器、scatter-gather、路由单、节流器、采样器、延迟器、负载均衡器、组播、循环；转换类：内容丰富器 / 过滤器、claim check、规范化器、排序、脚本、校验；端点类：消息映射器、事件驱动 / 轮询消费者、竞争消费者、消息分发器、选择性消费者、持久订阅者、幂等消费者、事务客户端、消息网关、服务激活器）；Rider Auto Parts 实例（CSV / FTP 与 XML / HTTP 两种订单入口，经基于内容路由与消息翻译归一化为 POJO，构成 Normalizer）。
- 深度：**精讲**（五类划分与 Rider 实例、基于内容路由、拆分 / 聚合）；60+ 模式逐个枚举略讲。理由：模式数量多，全背不现实；掌握分类与代表模式即可应对考试与设计。
- 来源：同上。
- 前置：主题 3-13。后依赖：主题 3-16、3-45、3-46。

**主题 3-16：现代 EIP 平台对照（Kafka / Pulsar / Dapr / Temporal）**
- 大白话：Kafka 是“分布式日志”，Pulsar 是“broker + 存储分离”，Dapr 是“sidecar 帮你接一切后端”，Temporal 是“工作流即代码且断点续跑”。
- 要点：Kafka（topic / partition / broker、生产者 / 消费者组、append-only commit log、retention / compaction、Kafka Streams / ksqlDB、KRaft 无 ZooKeeper、Schema Registry、EOS 幂等 + 事务、CDC Debezium）；Pulsar（broker + BookKeeper、租户 / 命名空间、地理复制、分层存储、四种订阅、Pulsar Functions、内置 DLQ）；Dapr（sidecar、Service Invocation / Pub-Sub / Bindings / State / Actors / Secrets / Config / Observability、CloudEvents、可插拔后端）；Temporal（确定性工作流、活动、任务队列、信号与查询、事件历史持久化、重试 / 退避 / 超时 / cron、版本化）；四平台在 Pub/Sub、通道、竞争消费者、路由、DLQ、请求-回复、幂等、Outbox / CDC、Saga 上的对照表；Mule ESB。
- 深度：**精讲**（四者定位与对照表）；各平台内部机制细节略讲。理由：选型对照是期中 Session 3 考点。
- 来源：同上。
- 前置：主题 3-15。后依赖：主题 3-45、3-49。

**主题 3-17：服务网格（Service Mesh）三代与取舍**
- 大白话：服务网格是“专门管服务间通信的基础设施层”，把超时、重试、熔断、mTLS、监控从业务代码里抽出来统一做。
- 要点：服务组件通用需求（服务发现、负载均衡、健康检查、超时、重试、熔断、路由控制、TLS、监控追踪、故障注入）；Netflix 混沌；网格定义与意图（消除语言专属库、外置通信配置、被动 / 主动监控、策略去中心化、可观测性默认）；功能（命名与逻辑路由、流量整形 / 切分、负载均衡、金丝雀、逐请求路由、健康检查 / 超时 / 熔断 / 重试预算、mTLS 与 ACL、指标 / 追踪 / 抓包、平台默认值）；演进三代（1G 共享库 Hystrix / Stubby / Finagle；2G Linkerd，per-node vs sidecar 模型；3G Linkerd2、Envoy、Istio）；路由与可视化（Istio Pilot）；Service Mesh Interface（SMI，K8s CRD）；AWS App Mesh（mesh、虚拟服务、虚拟节点、虚拟路由器与路由、代理）与 Fargate / ECS / EKS 示例；2026 年更新（sidecar → ambient / sidecar-less：Istio Ambient、eBPF / Cilium）。
- 深度：**精讲**。理由：定义、模式、per-node vs sidecar、三代、App Mesh 均为期中 Session 3 考点；per-node 模型的一个缺点是自测原题。
- 来源：同上。
- 前置：主题 3-15。后依赖：主题 3-24。

**主题 3-18：契约优先（Contract-first）与 OpenAPI 3.1**
- 大白话：先写 API 契约（长什么样、传什么、回什么），再写代码；契约变了要走版本规则，不能悄悄改语义。
- 要点：契约优先（OpenAPI 管 HTTP、AsyncAPI 管事件）；OpenAPI 3.1 要点（JSON Schema 2020-12 兼容、paths / operations、components 复用、servers 变量、tags、webhooks / callbacks、openapi.yaml 放仓库根）；资源建模（名词而非动词）、状态码（201 + Location、200 / 204、4xx）、分页（page / per_page、Link 头）、幂等键、ETag / If-Match、错误体 Problem Details（RFC 9457）+ correlation id；版本与演进（只加可选字段、不改语义、弃用与 Sunset、header 或 URL 前缀版本、CI 兼容性检查）；工具链 Design → Mock → Generate → Test → Ship（Spectral lint、Prism mock、OpenAPI Generator、Dredd 契约测试、Schemathesis 属性测试）；Issues Gateway 契约作业要点与完整 OpenAPI 3.1 示例；Swagger 工具生态；HW2（GitHub Service：包装 GitHub REST API Issues、自有 HTTP API 的 issue CRUD 与评论、校验并处理 GitHub webhooks、OpenAPI 3.1 契约、单元 + 集成测试、一键 dev-container / Docker 运行）。
- 深度：**精讲**。理由：契约优先是后续项目 API 设计的范式；HW2 直接用。
- 来源：同上。
- 前置：主题 3-13。后依赖：主题 3-21、项目 API 设计。

**主题 3-19：UI 与传统应用平台、Spring 与 IoC / DI**
- 大白话：前端框架换了一茬又一茬，但思路一样：组件 + 数据绑定；Spring 的核心思想是“控制反转”——别自己 new 对象，让容器给你。
- 要点：UI 框架谱系（jQuery、Prototype、MooTools、React、YUI、Ext JS、Dojo、Bootstrap、Foundation、AngularJS、MEAN、Vue、Node.js、Ember）；Java / Jakarta EE 历代版本与应用服务器（Tomcat、GlassFish、WebLogic、WebSphere、JBoss / WildFly、Jetty）；Spring Framework（IoC 容器）；控制反转示例（命令行 vs 窗口系统回调）；依赖注入三种（构造器、setter、接口注入）；另提 Salesforce Lightning、IBM、MuleSoft、Dell Boomi；2026 年更新（服务端框架 Spring Boot 3.x、Quarkus 3、Micronaut 4、ASP.NET Core .NET 9、NestJS 11、Fastify、FastAPI、Gin / Fiber、Axum / Actix；前端 React 19 Server Components、Next.js App Router、SvelteKit 2、Angular 18/19 signals、Qwik、Vue 3、islands、htmx；K8s Gateway API 取代 Ingress、Istio Ambient、Cilium Mesh；安全 OAuth 2.1 / OIDC、mTLS、零信任、OPA / Gatekeeper、OpenFeature）。
- 深度：**精讲**（IoC 与 DI 的关系）；框架谱系枚举略讲。理由：IoC 与 DI 关系是期中自测原题；框架名单了解即可。
- 来源：同上。
- 前置：主题 3-13。后依赖：主题 3-33。

**主题 3-20：事件驱动架构（EDA）与课堂练习 ECS Service Connect**
- 大白话：EDA 就是“发生一件事，就广播一个事件，谁关心谁来处理”，生产者和消费者互不认识。
- 要点：事件定义（离散 vs 连续）；生产者 / 消费者；事件代理（Kafka、RabbitMQ、AWS EventBridge）；同步 vs 异步；课堂练习（AWS ECS Service Connect：AWS CLI 建集群与服务、Fargate、Service Connect 代理）；2026 年趋势（API 管理与事件流融合、Kafka 话题从扩容转向治理；Arazzo 1.1.0、Apigee MCP Gateway、Kong Event Gateway、Gravitee Kafka Gateway）。
- 深度：**精讲**（离散 vs 连续事件、事件代理）；厂商新闻略讲。理由：离散 vs 连续是期中自测原题；EDA 是 Lecture-07 的前置。
- 来源：同上。
- 前置：主题 3-15。后依赖：主题 3-21、3-45。

### 3.5 Lecture-04：第 4 周云原生服务

**主题 3-21：微服务定义、特征、收益与成本 + Modulith**
- 大白话：微服务就是“一堆小而专注、能独立部署的服务”；但它不是免费的——分布式、最终一致性、运维复杂度就是它的账单。
- 要点：Fowler / Lewis 定义（小服务套件、独立进程、轻量机制、独立部署、围绕业务能力、自动化部署、最小集中管理）；九大特征（组件化、围绕业务能力组织、产品而非项目、智能端点与哑管道、去中心化治理、去中心化数据管理、基础设施自动化、为失败而设计、演进式设计）；收益（强模块边界、独立部署、技术多样性）与成本（分布式编程难、最终一致性、运维复杂度高、“微服务溢价”）；2026 更新 Modulith（单体内的模块化，兼顾单体简单部署与微服务模块化）。
- 深度：**精讲**。理由：期中 Session 4 考点；“微服务的两项成本”是自测原题。
- 来源：`CMPE-272/Lectures/Lecture-04_CMPE-272-Bond_FA26.pdf`
- 前置：主题 3-13、3-17。后依赖：主题 3-22、3-23、3-24。

**主题 3-22：SLI / SLO / SLA / error budget**
- 大白话：SLI 是“量出来的指标”（如延迟），SLO 是“定下的目标”（如平均延迟 <120ms），SLA 是“写进合同的承诺”，error budget 是“允许犯错的额度”。
- 要点：SLI（延迟 / 错误率 / 吞吐 / 可用性的定量度量）；SLO（目标值；五个 9 = 每年最多 5.26 分钟停机）；SLA（含违约后果的合同）；error budget（指导发布与实验窗口）。
- 深度：**精讲**。理由：定义四件套 + 五个 9 换算均为期中自测原题。
- 来源：同上。
- 前置：主题 3-21。后依赖：主题 3-24、Lecture-14（缺口）。

**主题 3-23：同步 vs 异步、编排（orchestration）vs 编排事件（choreography）**
- 大白话：同步是“打电话等对方说完”，异步是“发消息不等回”；编排是“一个指挥中心按剧本调服务”，编排事件是“各服务听到事件自己反应，没有指挥”。
- 要点：同步（调用阻塞、实现简单）vs 异步（调用方不等结果）；去中心同步、带中心编排器的同步（编排器单点、负担重、适合读多）、并行独立请求同步；异步编排（choreographed 事件：各组件监听中心消息总线、事件载荷带上下文）与带编排器的异步（编排器路由与转换）；混合编排 + 编排事件；同步 / 异步对照矩阵；MusicCorp 客户创建示例（忠诚积分、邮寄欢迎包、欢迎邮件）的编排 vs 编排事件两种实现。
- 深度：**精讲**。理由：两种实现的权衡是期中与 Lecture-07 的共同考点。
- 来源：同上。
- 前置：主题 3-20、3-21。后依赖：主题 3-48、3-49。

**主题 3-24：集成五要素（契约 / 投递 / 可靠性 / 状态 / 可观测性）**
- 大白话：服务集成要同时答对五道题：数据长什么样、消息保证送到吗、失败了怎么办、状态存在哪、出问题怎么查。
- 要点：契约（CloudEvents 1.0 属性 id / source / type / subject / time / datacontenttype / dataschema；JSON 易调试、Protobuf / Avro 高吞吐；事件 type 版本化、向后兼容、Schema Registry BACKWARD / BACKWARD_TRANSITIVE、发布 / 消费校验）；投递（at-least-once + 幂等处理器；exactly-once 是应用效果而非传输保证；幂等键、upsert / ON CONFLICT、ProcessedEvents 表 + TTL + 唯一索引、聚合版本号乐观并发；排序：同 key 同分区、Kafka key / SQS FIFO group / Pub-Sub ordering key）；可靠性（指数退避 + 全抖动、瞬时 vs 永久错误分类、DLQ 含失败元数据与重放护栏、并发限制、熔断、毒丸检测）；状态（outbox：业务行与 OUTBOX 行同本地事务提交，poller 或 Debezium CDC 中继发布，标记 SENT）；可观测性（W3C traceparent 跨生产者 → broker → 消费者传播、业务 correlationId、发布 / 消费速率、端到端 p50 / p95 / p99、消费者 lag、重试数、DLQ 深度、schema 校验失败，SLO 导向告警）。
- 深度：**精讲**。理由：Lecture-07 消息章的前置知识；每一要素都有现成坑（ack 时机、排序 key、毒丸）。
- 来源：同上。
- 前置：主题 3-23。后依赖：主题 3-45、3-46、3-48。

**主题 3-25：韧性模式（熔断、bulkhead、幂等、outbox、CQRS）**
- 大白话：系统总会坏一部分；韧性模式就是“坏一部分时，别让整系统跟着垮，别让一笔钱扣两次”。
- 要点：超时、熔断器（Nygard《Release It!》，阈值跳闸、快速失败、监控告警、复位机制）、bulkhead、隔离；幂等性（GET / PUT / DELETE 天生幂等、POST 需幂等键；幂等 ≠ 无状态）；三大故障模式（依赖拖垮 → 超时 → 级联失败；饱和 / 背压资源耗尽；契约与状态正确性失败：schema 漂移、重复、解析错误、静默截断、双重收费 / 幽灵记录）及防护（严格单跳超时、重试预算 + 指数退避 + 抖动、熔断与优雅降级、热点读小缓存；bulkhead、有限队列与并发、限流 / 弃载、按队列深度扩容、按 cell / AZ 隔离；版本化 schema、schema registry + 契约测试、幂等键与唯一约束、outbox、saga / 补偿、对账任务）；扩展（垂直 vs 水平、亲和 / 反亲和、负载均衡 Worker 模型 Spark / Flink / Ray）。
- 深度：**精讲**。理由：熔断与幂等是期中 Session 4 考点；故障模式清单是设计题素材。
- 来源：同上。
- 前置：主题 3-23、3-24。后依赖：主题 3-45、3-48。

**主题 3-26：负载均衡、扩展、缓存、服务发现与容器编排**
- 大白话：流量大了就加机器、加缓存、加负载均衡；服务多了就得有个“电话簿”让服务互相找到。
- 要点：AWS ELB 演进（ELB → ALB L7 基于 host / path / query / method / header / IP / port 路由、可路由到 Lambda；NLB L4 target group；GWLB：GENEVE UDP 6081 封装、GWLBe / PrivateLink、流哈希粘性、TGW Appliance Mode 对称回程、集中检测 VPC）；数据库扩展（读：缓存与读副本；写：分片哈希；CQRS：命令与查询模型分离、任务式命令、查询返回 DTO 不改数据）；缓存三层（客户端、代理 / CDN、服务端 Memcached / Redis / ElastiCache）；服务发现（DNS 不足、CoreDNS、动态注册表 ZooKeeper / Consul / Eureka）；容器 = 带文件系统镜像与资源限制（namespaces、cgroups）的进程；编排器（Kubernetes / ECS / Cloud Run / Nomad）负责放置 / 重启 / 扩缩 / 路由 / 滚动；K8s 对象 Pod / Deployment / Service / Ingress / ConfigMap / Secret / Namespace、声明式 YAML 与控制器调和；托管控制平面（EKS / GKE / AKS）后仍属自己的部分（镜像、request / limit、健康探针、扩缩、成本；超配即付费且在共享集群属策略违规）；服务网格再述（sidecar / per-node 代理、流量策略配置化、默认 mTLS、工作负载身份、代理层授权、免费可观测性；2024 年后 sidecar 可选 ambient / sidecar-less；何时值得 vs 不值得；成本：每 pod 代理 CPU / 内存、每跳约 1ms、控制平面升级、第二处策略、两层排障；经验法则：先边缘 API 网关 + 库内韧性，20+ 服务 / 第二语言 / 合规驱动时再评估）。
- 深度：**略讲**。理由：广度 survey；网格取舍概念已在主题 3-17 精讲，此处为应用视角。
- 来源：同上。
- 前置：主题 3-17、3-21。后依赖：主题 3-27。

**主题 3-27：组织与反模式（Conway 定律、逆 Conway、技术蔓延）**
- 大白话：组织结构会长成系统结构；想做出微服务，就得先长出能对齐的小团队；1000 个服务 × 每队自选工具就是失控。
- 要点：Conway 定律与逆 Conway 定律（微服务组织会被迫变成大量小而孤立独立的团队）；技术蔓延图景（1000 服务 × 每队自选工具 / 语言 / 部署 / 指标）。
- 深度：**略讲**。理由：概念 + 一个例子；逆 Conway 对组织的要求是期中自测原题，讲时点到即可。
- 来源：同上。
- 前置：主题 3-21。后依赖：主题 3-28。

**主题 3-28：Serverless 与 Prime Video 回摆案例**
- 大白话：Serverless 是“不用管服务器、按毫秒用多少付多少”；但它不适合长时、有状态、重计算的活——Prime Video 曾经微服务化过度，又改回单体省了 90% 成本。
- 要点：定义（短时、无状态、事件驱动、瞬时自动扩缩、按毫秒实际用量计费；“无服务器”实为“少操心服务器”）；触发（事件编程模型）；吸引力（开发与运维更快更便宜、基础设施省钱）；适用（短时无状态事件驱动、微服务、移动后端、Bot、ML 推理、IoT、适度流处理、服务集成）vs 不适用（长时有状态、数值计算、数据库、深度学习训练、重型流分析、视频流）；平台（AWS Lambda、Azure Functions、Google Cloud Functions、IBM Cloud Functions、K8s 相关）；课堂练习（第一个 Lambda 函数；进阶 Lambda + API Gateway、Lambda + RDS via RDS Proxy、S3 触发缩略图）；HW3（AWS Serverless Patterns 工作坊 Module 1–5：入门、同步调用、同步 + 幂等、异步调用、长任务长轮询状态；须披露 AI 工具使用）。
- 深度：**精讲**。理由：适用 vs 不适用的判断是理解题核心；Prime Video 案例说明了什么是期中自测原题。
- 来源：同上。
- 前置：主题 3-21、3-25。后依赖：主题 3-49。

### 3.6 Lecture-05：第 5 周平台工程与交付生命周期

**主题 3-29：平台工程（IDP、golden path、paved road）**
- 大白话：DevOps 让每队自有流水线，规模化后变成“100 队 × 100 条雪花流水线”；平台工程就是由平台团队修一条“铺好的路”，让各队直接发货。
- 要点：IDP（自助门户 + 服务目录 + 模板 + 按需环境）；Backstage（Spotify → CNCF）、Port、Cortex，build-vs-buy 是真实决策；golden path（脚手架 → 仓库 → CI/CD → 部署 → 可观测性，预接策略）；平台是内部产品（有用户、路线图、SLA），不是工单队列；Gartner 数据（2026 年 80% 大型工程组织设有平台团队，2022 年为 45%）。
- 深度：**精讲**。理由：golden path 是期中 Session 5 考点与自测原题。
- 来源：`CMPE-272/Lectures/Lecture-05_CMPE-272-Bond_FA26.pdf`
- 前置：主题 3-21、3-33。后依赖：项目交付链。

**主题 3-30：DORA 四指标与 SPACE 框架**
- 大白话：DORA 四指标是量团队健康度的体温计——部署多勤、变更多快、失败多频、恢复多快；但绝不能拿来考核个人，否则一定被玩坏。
- 要点：DORA 四指标（部署频率、变更前置时间、变更失败率、恢复时间；精英 vs 低绩效：按需部署 vs 月度、1 小时内恢复 vs 超过一周；只作团队健康信号，不作个人绩效，防 Goodhart 定律；SPACE 框架补位：满意度、绩效、活动、沟通、效率）；DORA 2025 数据（近 5000 受访者，90% 工作中使用 AI，吞吐升、不稳定性亦升，平台质量决定 AI 是否有帮助）。
- 深度：**略讲**。理由：概念 + 数字即可；“为何不用于个人绩效”是自测原题，讲时点到。
- 来源：同上。
- 前置：主题 3-29。后依赖：无。

**主题 3-31：策略即代码与合规即代码（OPA、Kyverno、SBOM 预告）**
- 大白话：把“能不能上线”的规矩写成代码，让流水线自动拦，而不是开评审会人工拦。
- 要点：策略即代码（OPA / Rego、Kyverno，流水线内强制而非评审会）；生产就绪记分卡即代码（安全、可观测、归属检查）；平台自产合规证据（SBOM、provenance、审计轨迹）；预告供应链安全在 Unit 11（第 13 周）回归。
- 深度：**略讲**。理由：本单元为预告性质；完整内容在缺失的 Lecture-13，待补。
- 来源：同上。
- 前置：主题 3-29。后依赖：Lecture-13（缺口）。

**主题 3-32：SDLC 阶段与里程碑、流行模型**
- 大白话：SDLC 是“利益相关者与 IT 之间的过程契约”——规定每个阶段交什么、谁签字。
- 要点：SDLC 定义与价值（一致性、可重复、交付物明确、统一模板、早期发现问题、正式规划与跟踪、不过度文档化）；覆盖与不覆盖（覆盖评估完成后的增强 / 新应用生命周期；不覆盖需求合并与优先级、不覆盖小型运维项）；阶段与里程碑总表（评估 ID & Assess、需求定义、分析、设计规格、构建与测试、生产上线、支持；里程碑 CC 概念承诺、EC 执行承诺、DR 设计评审、RR 就绪评审、PPA 上线后评估、AR 采纳评审）；流行模型（瀑布、螺旋风险驱动、敏捷、快速原型、迭代增量、同步与稳定）。
- 深度：**略讲**。理由：流程性知识；阶段名与里程碑名了解即可。
- 来源：同上。
- 前置：主题 3-1。后依赖：主题 3-34、3-35。

**主题 3-33：DevOps 原则与 CI / CD 流水线**
- 大白话：DevOps 就是“开发 + 运维 + 业务一队人 + 自动化工具”，目标是端到端快速可重复发布；CI 是“每天集成”，CD 是“软件始终处于可部署状态”。
- 要点：DevOps 定义；DevOps 前后对照（竖井 vs 协作整队）；五原则（凝聚团队、自动化一切、强源码控制、尽早频繁测试、持续改进）；技术（CI、持续测试、持续交付 / 部署、编排自动化流水线、云 / PaaS / 容器化微服务、SaaS 组织成为自身软件运营者与 SLA）；大型企业 CI/CD 示例（DEV → QA → UAT → STG → PRO，编译单元测试、集成测试、漏洞扫描、容器构建、S3 / Nexus 制品、CloudFormation / Terraform 建栈、冒烟 / 集成 / 性能 / 负载测试、SOX 合规组）；合规即代码（PCI、HIPAA、GDPR，DevSecOps AWS CodePipeline 审计防御工具包）；配置管理（一切入 CM：代码、测试、配置文件、构建脚本、环境、文档，即基础设施即代码）；分支策略（除特殊情况不分支、主干提交、发布分支、长周期功能用渐进发布或功能开关）；多环境管理；CI 示例九步（开发者提交 → CI 监控仓库 → 拉取 → 构建 → 单元测试 → 静态分析 → 部署测试环境 → 冒烟 → 生产）；部署流水线（CD 核心、即时反馈生产就绪度、自动化一切直至一键部署、装配线比喻）。
- 深度：**精讲**。理由：CI 与 CD 区别是期中自测原题；流水线九步是 Jenkins 的前置。
- 来源：同上。
- 前置：主题 3-32。后依赖：主题 3-34。

**主题 3-34：Jenkins（Pipeline as Code、触发器、插件、SonarQube）**
- 大白话：Jenkins 是最老牌的开源自动化服务器；Pipeline as Code 就是“把流水线定义写进 Jenkinsfile、放进代码库”，而不是在网页上点点点。
- 要点：定位（Java、Hudson 分叉、1500+ 插件、MIT 许可、运行于 servlet 容器如 Tomcat）；有 Jenkins vs 无 Jenkins 对照（提交 → 5 分钟后开发环境自动更新、项目经理一键部署到 staging）；自动化测试、定时构建、通知（邮件等）、报告（JUnit）、代码分析（Checkstyle / PMD / SpotBugs / 编译警告）、分布式构建（agent）、自动部署、度量趋势（MTTF / MTTR / 构建时间标准差）、服务器维护、安全（用户与权限）；Jenkins Pipeline（Pipeline as Code、Jenkinsfile 入库、Blue Ocean 可视化 / 流水线编辑器 / 按角色个性化 / 精准定位异常 / 原生分支与 PR 集成）；插件分类（构建触发器、源码管理、构建工具、包装器、通知器、报告、制品上传、UI）；构建触发器（手动、定时、SNAPSHOT 依赖、上下游、轮询 SCM、WebHook HTTP POST）；构建工具（Java Maven / Ant / Gradle、.NET MSBuild / PowerShell、Shell / Python / Ruby / Groovy、Node / npm）；构建报告（静态分析、测试报告与覆盖率 JUnit / TestNG / JaCoCo / Cobertura、开放任务、构建历史）；制品上传（AWS / Azure / GCP / Heroku、Dropbox、WebSphere、FTP / SCP / SSH、Artifactory）；安全管理（安全域 SAML SSO / LDAP / Jenkins 自有用户库 / servlet 容器委托；授权：人人可为、登录用户可为、矩阵授权、项目矩阵、legacy）；SonarQube（持续代码质量检查、技术债、仪表盘，2026.4 版，社区版 LGPL v3）；版本注意（Jenkins 2.568.3 LTS 需 Java 21 或 25，Java 17 自 2.555 起不再运行；教程页仍写 17 或 21，以 21 为准）；课堂 Jenkins 作业（官方 Pipeline Tour）；HW4（A：Jenkins 集成项目 GitHub 仓库，至少一个构建触发器如 WebHook；B：GitHub Projects 快速入门）。
- 深度：**精讲**。理由：“pipeline as code 含义、流水线定义存何处”是期中自测原题；HW4 与大项目交付链直接用。
- 来源：同上。
- 前置：主题 3-33。后依赖：项目交付链。

**主题 3-35：Scrum 与 Kanban**
- 大白话：Scrum 是“按固定短周期（sprint）交付最高价值”的玩法；Kanban 是“看板拉动、限制在制品”的玩法，源自丰田生产系统。
- 要点：Scrum（业务定优先级、团队自组织、sprint 不超过 1 个月、常见 2 周、sprint 计划会与 sprint backlog、每日站会 ≤15 分钟）；顺序 vs 重叠开发（Takeuchi / Nonaka 1986《The New New Product Development Game》）；Kanban（丰田 TPS 1953 年，看板 = 信号板，拉动系统；丰田六规则：后工序领取、前工序按量按序生产、无看板不生产 / 不搬运、看板随货、次品不流向后工序、减少看板数提高敏感度；软件 Kanban：David J. Anderson，基于产能的准时交付、可视化工作流、拉动；九价值观：透明、平衡、协作、客户聚焦、流动、领导力、理解、共识、尊重；看板板 To Do / In Progress / Done，单一事实来源）。
- 深度：**精讲**（Scrum 事件与角色、Kanban 拉动思想）；丰田六规则与九价值观略讲。理由：敏捷是项目协作的共同语言。
- 来源：同上。
- 前置：主题 3-32。后依赖：主题 3-36、项目协作。

**主题 3-36：GitHub Projects**
- 大白话：GitHub 自带的项目管理板：看板、时间线、自动化，issues 和 PR 自动同步进来。
- 要点：核心功能（看板列、时间线甘特视图、自定义字段、issue / PR 同步、自动化规则、洞察图表 burndown / velocity / 瓶颈）；用法（sprint 规划、持续交付流水线关联、站会可视化、回顾）。
- 深度：**略讲**。理由：工具操作，HW4 B 部分用一次即可。
- 来源：同上。
- 前置：主题 3-35。后依赖：项目协作。

### 3.7 Lecture-06：第 6 周企业应用（ERP / SCM / CRM）

**主题 3-37：ERP / SCM / CRM 全景与当今三巨头**
- 大白话：ERP 管企业内部资源、SCM 管供应链、CRM 管客户；当今三巨头是 SAP、Salesforce、微软 Dynamics——而且它们都在往“AI agent 干活的地方”变。
- 要点：SAP S/4HANA（内存 ERP、RISE with SAP、ECC 2027 维护截止逼迁移）；Salesforce（CRM 长成平台：Data Cloud、Agentforce、AppExchange 生态）；Microsoft Dynamics 365 + Power Platform（ERP / CRM 缝入 M365 与 Azure）；另有 Oracle Fusion / NetSuite、Workday（HR 与财务）；Dreamforce 2026 与 SAP 新闻（Agentforce 层、MCP 安全扫描 prompt injection 与 tool poisoning、TabPFN-3.5 Plus 表格预测模型进 SAP AI Core）；本课问题：当 ERP / CRM 厂商自带 AI agent，谁拥有业务流程——你的团队还是厂商？
- 深度：**精讲**。理由：期中 Session 6 考点；“厂商 AI agent 拥有流程”的取舍是课堂讨论原题。
- 来源：`CMPE-272/Lectures/Lecture-06_CMPE-272-Bond_FA26.pdf`；课堂口头版见 `Transcripts/9-23.txt`（见主题 3-63）。
- 前置：主题 3-1。后依赖：主题 3-38、3-39、3-40。

**主题 3-38：Clean Core 与替换 ERP 之难**
- 大白话：定制债是 ERP 升级耗时数年的原因；干净核心就是“厂商核心保持原装，扩展走平台层”；换 ERP 难不是因为代码难，而是数据、流程、人三座山。
- 要点：Clean Core（厂商核心保持 vanilla，经平台层扩展：SAP BTP、Salesforce Platform、Power Platform；扩展点即已学模式：事件、API、side-by-side 应用）；替换 ERP 之难（数据引力：数十年交易与主数据、流程假设；流程即组织架构图：改系统 = 改人的工作方式；大爆炸 vs 分阶段切换：Hershey 与 Lidl 经典失败案例；现实姿态：边缘绞杀者 strangler-fig，rip-and-replace 极少是答案）；企业系统基础（职能型结构、筒仓效应、各职能只做自己一段、不见上下游全貌；企业系统支撑跨部门、跨地域的端到端流程；群件 Engelbart“增强人类智力”、IBM Notes / Lotus Domino）；企业流程谱系（采购 buy、生产 make、销售 sell、物料计划 plan、库存与仓储 store、生命周期设计 design、项目管理 projects、财务 FI、人力 HCM、资产与客户服务 service、管理会计 CO、资产管理 track）；架构（三层客户端-服务器；SOA 四属性：代表有明确结果的业务活动、自包含、对消费者为黑盒、可由底层服务组成；ERP 架构聚焦公司内流程、整合职能与跨职能流程）。
- 深度：**精讲**。理由：绞杀者替换为何比大爆炸切换安全是期中自测原题；数据引力与筒仓效应是理解题核心。
- 来源：同上。
- 前置：主题 3-37。后依赖：主题 3-39、3-40。

**主题 3-39：SAP 数据与流程（主数据 vs 交易数据、FI / MM / PP / SD、MRP）**
- 大白话：主数据是“长期不变的实体”（客户、供应商、物料），交易数据是“流程跑起来才产生的数据”（订单、发票）；MRP 就是“按订单倒推要买多少料”。
- 要点：术语表 S/4HANA（SAP Business Suite 4 SAP HANA，内存数据库）、BP（业务伙伴，客户 / 供应商统一主记录）、MM 物料管理、PP 生产计划、SD 销售与分销、FI 财务会计、AR / AP、WM / EWM 仓储 / 扩展仓储、MRP 物料需求计划、SKU、UoM 计量单位、GR / IR（收货 / 发票收据清算科目）、VAT、MDG（主数据治理）、价格控制 S（标准价）/ V（移动平均价）；ERP 定义与运作（各部门数据库合并为单一数据库供全员访问；自动化业务流程任务）；组件（财务：总账 GL、应收 AR、应付 AP；制造与物流：生产计划、物料管理、订单录入与处理、仓储管理；HR：人事管理、薪资、自助 HR）；模块谱系（ERP、SCM、CRM、HRM、协作、内容管理、商业智能、身份管理）；ERP 前后对照（实施前各执文件、电话确认缺货；实施后统一数据库、订单 → 采购 → 库存 → 发票联动）；SAP 销售流程与采购流程的审计轨迹；销售订单创建三类关键主数据（客户、物料、定价）与步骤（客户主数据、物料主数据、定价条件记录、装运点与路线配置表；可由询价 / 报价转化；订单录入屏、唯一客户号、SAP 校验录入有效性）；订单管理全流程；企业系统与 ERP 包的优缺点（多页图片，文本未完全提取，见第 6 节）。
- 深度：**精讲**。理由：主数据 vs 交易数据各举一例是期中自测原题；MRP 是 BlueFin Lab 的核心。
- 来源：同上。
- 前置：主题 3-38。后依赖：主题 3-40。

**主题 3-40：CRM 与 SFA、营销自动化、云 vs 本地 ERP、ERP 实施 11 步**
- 大白话：CRM 不只是软件，更是“让客户满意并回头”的经营哲学；SFA 只是 CRM 里管销售的那一块；上云还是本地，核心是取舍不是站队。
- 要点：CRM 定义（技术帮电商管理客户群、匹配需求与产品计划、提醒服务需求、追踪购买）；营销管理（营销资源与预算优化、对齐战略目标、流程可见与控制、品牌一致、跨团队协作）；销售管理用例（账户活动与沟通管理、销售预测报表、线索 qualification 与追踪、客户数据集中、跨团队共享）；核心活动（一对一营销、呼叫中心自动化、销售队伍自动化 SFA、销售活动管理、联系人管理、销售活动经理）；成功关键要素；SAP CRM（Business Warehouse 报表分析交易数据、APO 高级计划与优化器支撑供应链计划；三大任务域：营销、销售、服务）；营销自动化（基于事件触发的触达与效果度量）；双重确认订阅（double opt-in 三步：表单 → 确认邮件点击 → 获许可，防冒用，每封信须含退订）；客户关系培育四阶段（prospecting、acquiring、servicing、retaining）；CRM vs SFA（SFA 是 CRM 的子集，面向销售人员与经理：联系人 / 账户 / 活动 / 商机管理，偶含订单处理、PRM）；CRM 收益（识别潜客、理解现有客户、预判需求、快速响应、提升满意度与留存、降低营销费用、提升效率与精准营销、更快服务；小企业同样受益于统一客户数据）；CRM 邮件管理（自动收信、按工作流路由、自动回复、关联事件与客户、多附件、自动消息：欢迎 / 感谢 / 唤醒流失 / 交叉销售 / 多触点营销活动）；本地 vs 云 CRM（本地：数据与软件在企业内；云 / SaaS：浏览器访问）；云 ERP vs 本地 ERP 对照（部署、成本结构、可达性、更新维护、可扩展性、控制力）与混合方案（数据驻留、成本、集成、可扩展四维取舍；云如 Prime Video 订阅、本地如 DVD 收藏的比喻）；ERPNext（开源企业管理工具）；ERP 实施 11 步（明确目标与需求分析 → 选型 → 组建跨职能实施团队与项目经理 → 详细计划 → 数据迁移与清洗 → 配置与定制 → 培训与变革管理 → 试点测试 → 全面上线 → 监控与优化 → 评估与迭代）；HW5 Salesforce 个人作业（完成 Trailhead“Developer Beginner”trail，要求 6500 分，交 Word 文档附 Trailhead 账户截图）。
- 深度：**精讲**（CRM vs SFA 区别、double opt-in、云 vs 本地取舍）；实施 11 步与厂商名单略讲。理由：CRM 与 SFA 区别是期中自测原题。
- 来源：同上。
- 前置：主题 3-39。后依赖：主题 3-41（BlueFin Lab）。

**主题 3-41：BlueFin ERP Lab（O2C / P2P / MRP / SoD，动手）**
- 大白话：虚构电动水翼冲浪板公司 BlueFin eFoils 需求暴涨、库存紧张——动手跑一遍“接单 → 分库存 → 开票”和“缺货 → 补货 → 收货”，再把供应商主数据洗干净、把职责分开。
- 要点：`In-Class_ERP-Lab_BlueFin.ipynb`（35 cells：Part 1 画 Order-to-Cash 与 Procure-to-Pay、写模块与主数据、每流一个风险与一个控制；Part 2 按先到先得分配库存、再开票，书面答哪些订单 backorder 及各差多少；Part 3 清洗与去重供应商主数据，书面答去重键及为何选它；Part 4 写访问检查与冲突检查，书面答为何 hasConflict({"Buyer","APClerk"}) 返回无冲突；可选 A P2P、B 一层 MRP、C 履约 KPI 图）；`ERP_BlueFin_InClass_Assignment.ipynb`（19 cells，90–120 分钟另一版本：P2P 与一层 MRP 均为必做，另有 Quick setup、Wrap-up、电话标准化 E.164-lite、reorderPoint 补货建议、bom 一层展开算 gross requirements / available / shortage / plannedReleaseQty 与按 lead time 的 releaseDate）；`BlueFin_ERP_BPMN.bpmn`（Camunda 8.8+ 可执行模型：BlueFin ERP 主流程 + Customer + Vendor 三方协作；消息关联键 invoiceId / poId；O2C 支线：Create Sales Order → Allocate Inventory → Stock sufficient? 排他网关 → 不足 Backorder & Run MRP / 充足 Pick/Pack/Ship → Create Invoice → Invoice Sent → Payment Received → Apply Cash & Post GL；P2P 支线：Create Purchase Order → PO Sent → Send ASN/Invoice → 3-Way Match & Enter AP → Pay Invoice）。
- 深度：**精讲**。理由：Lecture-06 的课堂作业线；O2C / P2P / SoD / MRP 四件套是 ERP 理解的落地点；注意两个 notebook 是同题不同版本，不可互相替代，提交以 Canvas 作业要求的版本为准。
- 来源：`CMPE-272/In-class/In-Class_ERP-Lab_BlueFin.ipynb`、`CMPE-272/ERP_BlueFin_InClass_Assignment.ipynb`、`CMPE-272/BlueFin_ERP_BPMN.bpmn`。
- 前置：主题 3-39、3-40。后依赖：主题 3-43（BPMN）、项目流程建模。

### 3.8 Lecture-07：第 7 周业务流程、消息与服务组合

**主题 3-42：UML（类 / 用例 / 活动 / 时序图）与 ER 图**
- 大白话：UML 是“画系统”的标准语言；ER 图是“画数据结构”的标准语言；multiplicity 是“几个对几个”，基数是“最多几个”、参与度是“最少几个”。
- 要点：UML（OMG 1997 采纳、ISO 2000 标准；核心概念 actor、attribute、class、interface、object、activity、event、message、state、use case、association、composition、depends、generalization、inheritance、multiplicity、role）；multiplicity（0、0..1、1、0..*、1..*、5、5..n 的基数语义）；关联（约束 implicit / ordered / changeable / addOnly / frozen、关联类、自反关联）；关联 vs 聚合 vs 组合对照（箭头、强弱、删除影响：教师-学生、汽车-轮子、文件夹-文件三例）；类图（三段式：名 / 属性 / 操作）；用例图（参与者与功能总览，项目讨论起点）；活动图（业务 / 组件工作流，可替代状态机图）；时序图（对象交互与顺序、选择与循环框 opt / alt / loop、订单行 >10000 走谨慎分销商的例子）与“为何不直接写代码”（高于代码层、语言无关、非编码者可画、团队协作、可视带宽）；ER 图（数据结构文档、设计沟通基础、实现依据；记号 Crow's Foot 为主流；基数 vs 参与度；主键与外键）。
- 深度：**精讲**。理由：基数 vs 参与度、关联 / 聚合 / 组合对照均为期中 Session 7 考点与自测原题。
- 来源：`CMPE-272/Lectures/Lecture-07_CMPE-272-Bond_FA26.pdf`
- 前置：主题 3-1。后依赖：主题 3-43、项目报告第 3–4 章。

**主题 3-43：BPMN 与 Camunda 8 流程引擎**
- 大白话：BPMN 是“画业务流程”的标准符号：池是谁的地盘、泳道是谁负责、任务是干活、事件是发生、网关是分叉。
- 要点：业务流程建模 BPM（表示流程以便分析 / 改进 / 自动化，执行前 what-if 建模仿真、执行后按实际指标优化）；BPMN（OMG 标准、ISO 19510，最新 2.0.2）；池与泳道（池 = 流程边界、至多一个流程，白盒池以流程命名、黑盒池以组织 / 人 / 系统命名；泳道 = 池内分区，多为组织角色，也可为阶段）；活动多样性（手动 / 系统支持 / 全自动任务、可重复任务、子流程、事务性子流程；“可重复的基于服务的补偿任务”拆解：服务任务 + 标准循环标记 + 补偿属性）；任务 vs 子流程（可再分解才用子流程，否则用任务）；循环（标准循环标记）vs 多实例（三线标记，不同数据集多次执行）；事件（常见开始 / 中间 / 结束事件类型）；网关（排他 exclusive 仅一条、包容 inclusive 多条按条件、并行 parallel 同时无条件、复杂 complex 逻辑组合、基于事件 event-based 与排他 / 并行事件网关）；BPMN 示例 #1 Pizza Delivery（含事件子流程）；BPM 平台通用架构；BPM 建模工具选型标准；Camunda 2026（Camunda 8 流程编排平台：BPMN 作图、部署、Zeebe 引擎执行实例；组件 Zeebe / Operate / Tasklist / Optimize / Modeler / Connectors / Identity；服务作 worker，经 gRPC / REST 认领任务、任意语言；SaaS camunda.io 或 K8s Helm 自托管；每年 4 月与 10 月发版，8.9 新增 Agent2Agent 与关系库次级存储；Camunda 7 社区版 7.24 于 2025 年 10 月 14 日终结，企业版补丁至 2030 年 4 月、扩展支持至 2032 年，新工作一律上 Camunda 8）。
- 深度：**精讲**（池 / 泳道、任务 / 子流程、循环 / 多实例、四种网关）；工具选型标准与版本编年略讲。理由：排他 / 包容 / 并行网关对比是期中自测原题。
- 来源：同上；成品示例见 `BlueFin_ERP_BPMN.bpmn`。
- 前置：主题 3-42。后依赖：主题 3-49、3-50（Camunda 练习）。

**主题 3-44：消息基础（为何排队、队列 vs 主题、投递保证）**
- 大白话：不直接调下一个服务，是因为同步链会共失败、最慢一跳决定响应时间；队列是“每消息给一个消费者”，主题是“每消息给全部订阅者”。
- 要点：为何不直接调下一个服务（同步链共失败、最慢一跳决定响应时间；队列实现时间解耦、生产者存下即完成、削峰、消费者宕机后追赶；代价：调用方不再即知结果，结果以后消息或可查询状态返回；经验法则：调用方须拿答案才继续就直调，只须最终完成就排队）；队列 vs 主题（队列点对点：每消息给一个消费者、多消费者分担；主题发布订阅：每消息给全部订阅者、发布者不知听众；常见组合：主题扇出到每消费服务一个持久队列、各服务以 worker 池自 drain；每消息问两问题：几类消费者需要它、消费者宕机时是否须留存）；投递保证三选一（at-most-once：发后不管、可丢，适合指标采样、不适合订单；at-least-once：重发直至 ack、可重复，SQS 标准队列 / SNS / Kafka 默认；exactly-once：两系统间是你要建的契约而非开关，Kafka 事务与 SQS FIFO 只在各自边界内给 exactly-once 处理；工作假设一律 at-least-once，重复是正常流量；ack 须在副作用提交后，提交前 ack 会把 at-least-once 退化成 at-most-once）。
- 深度：**精讲**。理由：队列与主题各收一条消息时谁拿到、消费者为何须副作用提交后才 ack，均为期中自测原题。
- 来源：同上。
- 前置：主题 3-20、3-24。后依赖：主题 3-45、3-46。

**主题 3-45：幂等键、排序、重试 / DLQ**
- 大白话：消息会重复送达，所以消费者必须“做两次等于做一次”；排序靠“同 key 同分区”；失败的消息先退避重试，实在不行进死信队列等人处理。
- 要点：重复与幂等键（每消息带键：订单 / 支付 id 或生产者 UUID；消费者在同一数据库事务内随副作用记录键，重发时查键跳过；处理器写“设值”而非“递增”，SET balance=60 安全、balance+20 不安全；键进日志行，客诉双收费时靠键自证）；排序（broker 按分区扩容，分区内有序、跨分区无序；同 key 同分区，key 取订单 / 账户 / 设备 id；SQS FIFO 以 message group id 同理，标准队列不承诺顺序；热 key = 热分区；跨 key 乱序须无关紧要，否则 key 选错）；重试 / 退避 / 死信（失败释放、延迟后重投；指数退避 + 抖动如 2s / 4s / 8s + 随机偏移，固定 1 秒千 worker 重试即制造 outage；N 次失败后进 DLQ，主队列继续流、坏消息等人处理；DLQ 深度须告警；修好消费者后把 DLQ 重放回主队列，因幂等故重放安全）。
- 深度：**精讲**。理由：幂等键与 SET vs 递增是全课最实用的工程判断之一。
- 来源：同上。
- 前置：主题 3-44。后依赖：主题 3-46、3-48。

**主题 3-46：双写问题与 outbox、Kafka / SQS / SNS / EventBridge 选型、schema 兼容**
- 大白话：先写库再发消息，任何一步失败都会让两个系统说的不一样；outbox 就是“把事件和业务数据写在同一个本地事务里”，要么都发生要么都不发生。
- 要点：双写问题（先提交数据库行再发布事件：发布失败则库间永久不一致，提交失败而事件已发则事件撒谎；数据库与 broker 间不存在你想在生产跑的分布式事务）；outbox（同一本地事务内把事件写入 outbox 表；中继发布 outbox 行，轮询可行、Debezium 读库日志 CDC 是生产常见选择；中继本身 at-least-once，故消费者必须幂等）；Kafka 一页（topic = 分区集、分区 = 磁盘 append-only 日志、每消息有 offset；消费者不删除消息，各消费组自追踪提交 offset；保留按时间或大小，常见 7 天，压缩主题按 key 保留最新值；重放内置；4.x 无 ZooKeeper，4.3 为当前版，托管 Confluent Cloud / Amazon MSK / Azure Event Hubs Kafka 协议）；SQS / SNS / EventBridge 选型（SQS 队列：标准 at-least-once、尽力排序、近无限吞吐，FIFO 分组内有序与 exactly-once 处理但分组吞吐较低，可见性超时、DLQ、长轮询；SNS 发布订阅：扇出到 SQS / Lambda / HTTP / 邮件 / 短信，订阅过滤按消息属性路由；EventBridge 事件总线：规则按事件内容匹配、路由到 AWS 服务 / 他账户 / SaaS 伙伴，含 schema registry 与归档重放；选择：单消费者缓冲用 SQS、一对多扇出用 SNS、跨团队 / 账户 / 厂商按内容路由用 EventBridge；SQS 与 SNS 载荷上限均已提至 1 MiB，但大消息仍多为设计异味，应传引用而非文档）；事件 schema（无约定 schema 的消息是看不见的耦合；序列化用 Avro / Protobuf / JSON Schema，版本注册 Confluent / AWS Glue / EventBridge schema registry；兼容规则 backward（新读旧）/ forward（旧读新）/ full（双向）；实践：只加可选字段、不改名不改类型、不复用字段号、信封放事件类型与版本；schema 视同 API，改动须拉消费者一起评审）。
- 深度：**精讲**。理由：两句话解释 outbox 是期中自测原题；选型对照是设计题素材。
- 来源：同上。
- 前置：主题 3-44、3-45。后依赖：主题 3-47、3-48。

**主题 3-47：命令 / 事件 / CDC / 事件溯源的区分**
- 大白话：命令是“要求某人做事”（可拒绝，走队列）；事件是“陈述已发生的事”（过去时、不可拒绝，走主题）；CDC 是“把数据库日志逐行变成事件”，让老系统不重写也能加入事件架构。
- 要点：命令（要求单一接收者做事、可拒绝，如 ReserveStock，走队列）；事件（陈述已发生事实、过去时、不可拒绝，如 StockReserved，走主题；混用导致主题上每个订阅者都以为自己负责）；事件通知（只带 id、消费者回调取详情）vs 事件携带状态转移（带数据、消费者自持副本不再回调，后者扩容更好、前者更一致）；CDC（把数据库提交日志逐行变事件，Debezium 为常见开源工具，遗留系统不重写即可加入事件架构）；事件溯源（以事件日志为系统记录，强大但属承诺，勿 accidental 采用）；幂等消费者清单（每消息有生产者设定的键；键与副作用同事务存储；处理器设值不递增；提交后 ack；重试退避抖动、N 次后进有人值守的 DLQ；每日志行带键与 correlation id；消费者 lag 与 DLQ 深度上仪表盘；拿昨天消息对数据库副本重放须无变化，否则未完成）。
- 深度：**精讲**（命令 vs 事件的区分）；事件溯源略讲。理由：混用命令与事件是真实系统常见病。
- 来源：同上。
- 前置：主题 3-46。后依赖：主题 3-48。

**主题 3-48：服务组合——编排 vs 编排事件、Saga 与补偿**
- 大白话：编排是“一个指挥按剧本调服务”，编排事件是“各服务听到事件自己反应”；Saga 是“一个业务交易拆成每服务一个本地交易，某步失败就按逆序跑补偿动作”——退款是新交易，不是撤销。
- 要点：编排（单一组件持流程依次调服务，流程显性、可读、可单点测试，编排器须保护、可长成新单体）vs 编排事件（各服务对事件反应并自发事件，无中心流、加监听者不动他处、无人能读端到端流程、缺失事件静默；有 owner / 截止 / 人参与的流程用编排，分析 / 通知 / 搜索索引等副作用用编排事件；真实系统多为核心交易编排 + 边缘编排事件）；Saga（一个业务交易 = 每服务一个本地交易，各自提交、无跨服务回滚；某步失败则按逆序对已提交步骤跑补偿动作；补偿是业务决策：取消订单？扣费退款？照常发货并道歉？写步骤前先定；不可补偿步骤（已发邮件、已结算支付）放最后或作 pivot 步，之后不许失败；编排式 saga 状态在编排器，编排事件式 saga 状态在事件中；saga 须有 id 与超时）；saga 中补偿动作是期中自测原题。
- 深度：**精讲**。理由：组合选型是 Lecture-07 的压轴考点；补偿的业务属性是理解重点。
- 来源：同上。
- 前置：主题 3-23、3-46、3-47。后依赖：主题 3-49。

**主题 3-49：三引擎选型与组合陷阱**
- 大白话：Camunda 适合“业务分析师要读改流程、流程里有人行动”；Temporal 适合“开发者拥有流程、多为机器对机器”；Step Functions 适合“云内短 serverless 胶水”。
- 要点：三引擎（Camunda 8：BPMN 模型、Zeebe 执行，人任务 / 定时器 / 消息关联 / DMN 决策表一等公民，任意语言 worker 经 gRPC / REST 领任务，SaaS 或 K8s；Temporal：流程即 Go / Java / Python / TypeScript / .NET 普通代码，服务器以事件历史记录每步、崩溃后重放，工作流可睡一个月再续，无图、代码即模型，Temporal Cloud 或自托管；AWS Step Functions：流程即 JSON 状态机，serverless、按状态转换计费、直连 200+ AWS 服务无需代码，AWS 之外弱；同空间还有 Azure Durable Functions / Logic Apps、Google Cloud Workflows、Restate、Flowable、Netflix Conductor；三者共性：步骤间持久状态、带策略重试、看清每个实例位置的地方）；BPMN 引擎适用边界（两轴：谁写流程、实例活多久；业务分析师须读改流程且有人在其中行动：审批、理赔、入职、以天计的流程，BPMN 引擎胜；开发者拥有流程且多为机器对机器：订单管道、开通、数据任务、AI agent 步骤，持久执行引擎胜；云内短 serverless 胶水，云状态机胜；纯扇出不设引擎，主题前勿放工作流引擎）；组合陷阱（分布式单体：服务同步互调且共享数据库，微服务成本全占、独立性全无；叠加重试：三层各重试三次 = 底层 27 次，只一层重试、顶层设 deadline；啰嗦流程：一页渲染调 12 次，边缘组合或事件带状态；无 correlation id：事故即考古；无所不知的编排器：业务规则迁入直至变回单体；无人能追踪的编排事件：订单 123 问不到位置就加编排器或流程跟踪视图；经 CDC 耦合生产者内表：发布公开事件 schema 而非数据库）；项目选型短清单（中间须人行动 → 带人任务的工作流引擎；少数开发者拥有、机器对机器 → Temporal / Step Functions 或普通队列 + 幂等消费者；只须告诉他服务发生了什么 → 主题 + 队列、无引擎；有不可逆步骤 → 先设计补偿或放最后；昨天消息重放无损？否则停加功能先修消费者；答案写入项目摘要的架构节）。
- 深度：**精讲**。理由：选型清单直接用于项目摘要架构节；陷阱清单是设计评审素材。
- 来源：同上。
- 前置：主题 3-43、3-48。后依赖：项目架构设计。

**主题 3-50：SQS 与 Camunda 课堂练习（动手）**
- 大白话：把 Lecture-07 的消息与流程理论各动手跑一遍：SQS 是建队列、发消息、收删消息；Camunda 是建模首流程、建集群、编排人任务。
- 要点：`In-Class_Amazon-SQS.ipynb`（23 cells：Part 1 控制台教程约 10 分钟，每步贴截图；Part 2 同四步改用 Python 约 8 分钟，boto3 + moto mock_aws 本地模拟：create_queue、send_message、receive_message，含 visibility 相关逻辑；Part 3 消息回来约 10 分钟：Wave Riders 被重复收费案例——SQS 本无错，它兑现的正是 at-least-once 承诺；两道简答各一两句；可选不计分：毒消息与死信队列；末尾 Validation 单元格）；`In-Class_Camunda.ipynb`（12 cells：Part 1 六步约 15 分钟，1–4 步必做、5–6 步有时间再做；先启动 cluster，因需数分钟，建模同时等它起来；无 Camunda 账号则在 Step 1 写 BROKE: 及原因，改用免账号的 demo.bpmn.io 建模并下载；Part 2 把下载的 .bpmn 粘入，notebook 用 XML 解析读 BPMN 并检查其形状；Part 3 两道简答约 5 分钟；末尾 Validation 单元格；跑不通处按约定写 BROKE: 及错误，诚实答案计分）。
- 深度：**精讲**（动手环节）。理由：理论到操作的闭环；BROKE 诚实标注规则本身值得讲清。
- 来源：`CMPE-272/In-class/In-Class_Amazon-SQS.ipynb`、`CMPE-272/In-class/In-Class_Camunda.ipynb`。
- 前置：主题 3-44、3-43。后依赖：无。

### 3.9 Lecture-09 缺口与 Lecture-10：第 9–10 周数据

**主题 3-51：数据存储选型——六类存储（Lecture-09 缺失，以 Datastore notebook 讲授）**
- 大白话：同一份数据，不同问题要用不同存储：关系型查关系、文档型存整篇、键值型按键取、宽列型按列扫、图型走关系、向量型比相似。
- 要点：`In-Class_Datastore-Speed-Dating.ipynb`（20 cells：SpartanEats 南湾外卖应用，同一份数据存于六类存储，每类取自当晚讲授的一个家族：relational、document、key-value、wide-column、graph、vector；Setup 以固定种子生成数据并载入六个模拟存储；Store guide 列出可调用方法；每存储统计“触及项数”（读行数、读键数、读文档数、读分区行数、走边数、比向量数），六库同一单位以便比较，触及越少 = 数据库做功越少；Round 1 Match（10 分钟）：为 P1–P8 八个应用请求各选存储家族、访问键与理由；Round 2 Date（20 分钟）：对所选存储写 P2 / P3 / P4 / P5 的查询，单元格自检打印 PASS / NOT YET 并把成本与 SQL 基线并列，P6 可选；Round 3 Two-store budget（10 分钟）：CTO 只付两个存储的钱，全部八请求重分配并说明损失；末尾 Check your work；跑不通写 BROKE: 及原因）。
- 深度：**精讲**（以 notebook 为教材）。理由：这是第 9 周唯一在手教材；polyglot persistence 与“按访问模式选存储”是期末必补内容。
- 来源：`CMPE-272/In-class/In-Class_Datastore-Speed-Dating.ipynb`。
- 前置：主题 3-5（存储三类）、3-39（数据模型）。后依赖：主题 3-55。
- 缺口标注：Lecture-09 讲义本身不在本批文件中（见第 6 节）；期末前须另从 Canvas 补 Lecture-09，不能只凭 notebook 复习第 9 周。

**主题 3-52：经典仓库（BI、OLAP、数据立方体操作）**
- 大白话：数据仓库是“为分析而建的、与接单系统分离的库”；OLAP 就是对着多维立方体切来切去看数据。
- 要点：BI 定义（支持收集 / 分析 / 呈现 / 传播业务信息的战略 / 流程 / 应用 / 数据 / 产品 / 技术 / 架构）；BI 史（1960 年代末起源、1970 年代 DSS、1980 年代 EIS / OLAP / GIS、1990 年代数据仓库与仪表盘 / 记分卡）；BI 活动（数据挖掘、OLAP、查询、报表）；分析三类（描述性：发生了什么；预测性：会发生什么；处方性：该发生什么，Harrah's 酒店定价例）；动机与权衡（多异构源整合清洗后查询；分析查询性能、虚拟化远程访问开销、对源系统影响、同步 vs 异步、时效、冗余、读写优化存储、数据交换工作量）；数据仓库架构（操作源系统 → 物化非易失集成 → 面向分析的独立子集即数据集市 data mart；异步复制、ETL vs ELT）；Inmon 定义（面向主题、集成、随时间变化、非易失、支持管理决策的数据集合）；DWH 实例化（单 DWH + 虚拟 / 物化视图数据集市；独立 DWH 与聚合 / 数据集市分离系统；数据集市本地 staging 与 ETL 的独立数据集市）；OLAP vs OLTP（OLAP 决策支持、多维分析、读优化；OLTP 大量较简单事务、读写删全有）；多维建模：数据立方体（限定数据为维度、量化数据为度量单元格、常稀疏）、维度层次（Day → Month → Quarter → Year → Top 的偏序集）、操作 slice（单维度过滤）、dice（多维度布尔过滤取子立方）、roll-up（聚合到更粗粒度）、drill-down（拆到更细粒度）、drill-across（同粒度邻格导航）、drill-through（钻到最细底层关系元组）、pivot（交换维度旋转立方）；ROLAP（关系型 OLAP：对关系库动态多维分析；优点：关系环境成熟、可复用关系库功能、可接仓库与 OLTP、无预聚合爆炸、可处理大数据、RDBMS 安全管理、稀疏数据优于 MOLAP、OLAP 函数与存储优化持续改善性能；缺点：每报表即 SQL 故可能慢、无 MOLAP 复杂函数、受 SQL 功能限制、聚合表难维护）；DWH / OLAP 工作负载演进（报表 → 分析 → 预测 → 运营 BI；SotA：列存 + 多级写缓冲、批量即席分析更新）。
- 深度：**精讲**。理由：立方体八操作与 OLAP vs OLTP 是数据单元的核心词汇。
- 来源：`CMPE-272/Lectures/Lecture-10_CMPE-272-Bond_FA26.pdf`
- 前置：主题 3-51。后依赖：主题 3-53、3-55。

**主题 3-53：星型 / 雪花 / Galaxy 模式**
- 大白话：星型是“中间一张事实表、周围一圈维度表”；雪花是把维度表再规范化拆细；Galaxy 是多个事实表共享维度。
- 要点：星型模式（中心事实表 Order：OrderID / Date / CustomerID / SalespersonID / ProdID / Quantity / Total Price；维度表 Salesperson / Customer / Product / Date / City；维度表去规范化）；雪花模式（维度表规范化：Product → Category、Date → Month → Year、Customer → City → State → Country）；其他模式（Galaxy 多事实表共享维度、Snow-Storm 多雪花；基准 TPC-H 8 表规范化、SSB 5 表星型简化 TPC-H、TPC-DS 24 表 snow-storm）。
- 深度：**精讲**。理由：事实表 vs 维度表、roll-up 含义是 Modern Data Stack notebook 的直接前置。
- 来源：同上。
- 前置：主题 3-52。后依赖：主题 3-60。

**主题 3-54：云数据仓库五家**
- 大白话：BigQuery、Redshift、Synapse、Databricks Lakehouse、Snowflake 各有各的卖点，知道定位即可。
- 要点：Google BigQuery（serverless 高速 SQL、BigQuery ML、Looker / Vertex AI / Dataform 生态）；Amazon Redshift（传统 MPP，现 Redshift Spectrum 查 S3、RA3 节点托管存储、AQUA 加速、ML 推理）；Microsoft Azure Data Warehouse（现整合 Synapse / Power BI / Data Factory / AI Copilot 的新平台）；Databricks Lakehouse（结构化 / 半结构化 / 非结构化统一、湖的灵活性 + 仓库性能）；Snowflake（弹性扩缩、湖仓集成、Snowpark 开发者支持）；Redshift 详解（MPP、列存、压缩、zone map、直连存储、成本模型）；Kinesis Streams（流式摄入处理、按 shard 吞吐、按 shard 小时费 + 每百万 PUT 费）；场景 1 企业数据仓库（数据源 → S3 → EMR → S3 → Redshift → QuickSight）；场景 2 传感器数据捕获分析（Kinesis Enabled App → Kinesis → DynamoDB → Dashboard，另路 S3 → Redshift → QuickSight）。
- 深度：**略讲**。理由：厂商定位 survey；成本模型了解即可。
- 来源：同上。
- 前置：主题 3-52。后依赖：主题 3-55。

**主题 3-55：仓库 / 湖 / 湖仓与开放表格式（Iceberg / Delta Lake）**
- 大白话：仓库是“管得严、查得快、按算力付费”；湖是“便宜、什么都能装、不管就成沼泽”；湖仓是“湖 + 表格式”，给湖加上事务、schema 演进和时间旅行。
- 要点：仓库（Snowflake / BigQuery / Redshift：SQL、受治理、快、按算力付费）vs 湖（S3 对象存储文件、便宜、任何引擎可读、无纪律则成 swamp）vs 湖仓（湖 + 开放表格式 Iceberg / Delta Lake，加事务、schema 演进、时间旅行；界线模糊：仓库现读写 Iceberg，湖仓现跑 SQL 事务）；开放表格式原理（湖只是文件，两写并发或写中读可见半张表；表格式在数据旁加元数据文件：schema、数据文件清单、每次提交的快照；提交先写新文件、再原子交换 catalog 一个指针，读者只见旧或新快照、永不见一半；旧快照保留，可查昨天表状态即时间旅行、可回滚坏加载；Iceberg 与 Delta Lake 为两大格式，Snowflake / Databricks / BigQuery / Redshift / Spark / Flink / Trino / DuckDB 均可读 Iceberg）；2026 年新闻（Snowflake Iceberg 表 format v2 升 v3；Databricks 托管 Delta Lake 与 Iceberg 表多语句事务 GA；Flink CDC 3.7；Boomi 收购 Elementary Data）。
- 深度：**精讲**。理由：湖仓是现代数据栈的核心判断；“原子交换指针”与“时间旅行”是理解重点。
- 来源：同上。
- 前置：主题 3-51、3-52。后依赖：主题 3-56、3-58。

**主题 3-56：ETL vs ELT、dbt、bronze / silver / gold 分层**
- 大白话：ETL 是“先洗好再进仓库”，ELT 是“先进仓库再用 SQL 洗”；仓库算力便宜后 ELT 胜出，因为洗错了只需重跑 SQL，不用重抽源头。
- 要点：ETL（抽取 → 专用流 / staging 转换 → 载入 DWH；利于隐私合规与复杂转换、可能更省钱）vs ELT（抽取 → 原始数据直载 DWH → 库内 SQL 转换、可自动优化执行计划；保留原始数据意味着错转换只需重跑 SQL 而非重抽源）；转换层即代码（dbt / SQLMesh 把 SQL 模型放 Git、带测试与文档）；dbt 模型示例（silver / orders.sql：event_id → order_id、kiosk 来源且 2026-10-01 后金额除以 100、QUALIFY ROW_NUMBER() OVER (PARTITION BY event_id ORDER BY loaded_at)=1 去重；ref() 记录依赖、画 lineage；YAML 旁声明测试 order_id unique / not_null、amount_usd 0–1000；代码评审 / 版本控制 / 测试即软件工程用于分析 SQL）；bronze / silver / gold 分层（bronze 原始、silver 清洗：去重、类型与单位修正、坏行附原因隔离；gold 面向人与工具：星型事实 fact_orders、维度 dim_customer / dim_restaurant，每箭头即带测试的 SQL 模型；silver bug 改 SQL 从 bronze 重建）；批量 ETL 管道六步（建参考数据定容许值 → 多源抽取统一格式 → 校验 → 转换 → staging → 发布到仓库；工具 Stitch / Blendo）。
- 深度：**精讲**。理由：分层思想与“错转换只需重跑 SQL”是数据工程的核心收益；dbt 示例可直接当练习。
- 来源：同上。
- 前置：主题 3-53、3-55。后依赖：主题 3-60。

**主题 3-57：批 vs 流、事件时间与 watermark、迟到数据**
- 大白话：批是“定时跑一波”，流是“来一条算一条”；选哪个先问“决策截止期”——拦截欺诈支付等不起，报表等得起。
- 要点：批（按计划 nightly / hourly、简单便宜易重跑）vs 流（每事件数秒内处理，Kafka 载事件、Flink / Spark Structured Streaming 计算；流值得当决策有截止期：拦截欺诈支付、停售最后一件、改派司机；许多所谓实时实为伪装的微批；选架构前先问决策截止期）；流式 ETL 管道（工具 Samza / Storm / Kafka；Confluent Kafka 示例：JDBC 连接器把源表每行写成 key/value 进 Kafka topic → ETL 应用取 Avro 记录、建 schema 文件、反序列化、建 KStream → Kafka Streams API 逐条处理产出 → 载入仓库 / 湖，如经 Kinesis 入 Redshift）；事件与 CDC（显式消息 / 触发器异步传播更新；基于日志捕获，结合复制、利用审计列 / 内部时间戳；快照 diff：算新旧快照差，通用但更贵；EAI 企业应用集成、MoM 面向消息中间件）；流式难题（事件时间 vs 处理时间：9:59 下单、10:02 到达算哪小时；窗口：每 5 分钟收入需窗口完备规则；迟到数据：watermark 等多久、更迟的丢弃或走纠正路径；重复：网络重试致消费者见两次，exactly-once 结果来自幂等写或事务而非网络；状态：运行中总计活在流处理器内、重启须存活，Flink checkpoint）。
- 深度：**精讲**。理由：事件时间 vs 处理时间、watermark 是流处理最易混的一组概念。
- 来源：同上。
- 前置：主题 3-46（CDC）、3-55。后依赖：主题 3-58。

**主题 3-58：数据质量与契约、lineage**
- 大白话：像测代码一样测数据——键唯一、必填非空、值域、新鲜度，测试跑在管道内、仪表盘读之前；数据契约就是数据的 API，生产方承诺列 / 类型 / 规则，breaking 变更提前公告。
- 要点：测试（键唯一、必填非空、值域、新鲜度；工具 dbt tests / Great Expectations / Soda）；数据契约（生产团队承诺列 / 类型 / 规则、breaking 变更提前公告；lineage OpenLineage 回答“改这列、下游谁崩”；模型也是数据消费者，单位变化悄悄崩仪表盘同样悄悄崩模型）；契约示例（dataset orders version 2、owner orders-team；列 order_id string unique not_null、customer_id string not_null、amount_usd decimal 0–1000、placed_at timestamp freshness 1h；breaking_changes：新版本、提前 30 天通知；美元变美分即 breaking，有契约走新版本公告、无契约则每个仪表盘静默出错）。
- 深度：**精讲**。理由：契约思想是 Lecture-11 企业 AI（模型作为仓库消费者）的前置；“美元变美分”是最生动的 breaking 例子。
- 来源：同上。
- 前置：主题 3-56。后依赖：主题 3-60、Lecture-11（缺口）。

**主题 3-59：增量加载与幂等（MERGE）**
- 大白话：全量刷新是“每跑重建整表”，简单但越来越贵；增量是“只处理上次后到达的”；幂等是“重跑得同结果”，任务失败会被重试，非幂等步骤第一次重试即 double-count 收入。
- 要点：全量刷新 vs 增量（只处理上次后到达的、以 key MERGE：MATCHED UPDATE、NOT MATCHED INSERT）；幂等 = 重跑得同结果；新批直 INSERT 非幂等，按 key MERGE 才幂等。
- 深度：**精讲**。理由：与 Lecture-04 / 07 的幂等思想呼应，是数据管道的必考判断。
- 来源：同上。
- 前置：主题 3-56、3-58。后依赖：主题 3-60。

**主题 3-60：Modern Data Stack notebook 四轮（动手）**
- 大白话：用 DuckDB 在 Colab 里徒手建一个微型现代数据栈：原始 feed 落地 → 清洗建星型 → 写测试与契约 → 增量加载且跑两次结果不变。
- 要点：`In-Class_Modern-Data-Stack.ipynb`（24 cells：Setup SpartanEats feed 与仓库；Round 1 Extract and load（8 分钟）：原始 feed 原样落地、SQL 画像找数据问题；Round 2 Transform（14 分钟）：清洗进 staging、建星型模式（2b star schema）、答 roll-up 与 drill-down（2c）；Round 3 Data quality and a data contract（10 分钟）：写数据测试、再写数据契约（3b），用新 kiosk 批对契约检查；Round 4 Incremental load（8 分钟）：新批只载新增、证明跑两次结果不变（幂等）；末尾 Check your work；graded view 逐项列 staging / star schema / roll-up / drill-down / tests / contract / incremental 的状态；DuckDB in Colab：无账号、无云、全 SQL；提交要求：Colab 打开 notebook、Drive 存副本并共享给组员、每组一份、validation 单元格跑出 READY、跑不通写 BROKE: 及原因、Restart and run all 后下载 .ipynb、一人上传到 Canvas“In-Class: Amazon QuickSight”（沿用去年名，无需 AWS 账号））。
- 深度：**精讲**（动手环节）。理由：前面数据单元的综合落地点；与先前 DuckDB 小组数据作业（剖析 → 清洗建模 → 数据测试 → 增量加载四轮）为同一 notebook 骨架。
- 来源：`CMPE-272/In-class/In-Class_Modern-Data-Stack.ipynb`。
- 前置：主题 3-52、3-53、3-56、3-58、3-59。后依赖：无。

**主题 3-61：Tableau 走查与 HW6**
- 大白话：Tableau 就是拖拽式可视化：连数据源、拖字段、选图表、拼仪表盘。
- 要点：Tableau 概览（商业可视化软件、学生免费、拖拽式；数据源：本地 Excel / 文本 / Access、SQL Server / MySQL / Oracle / PostgreSQL / DB2、云 Aurora / EMR / Redshift / BigQuery、大数据 Hadoop / Hive / Spark SQL；可视化：柱线 / 时序 / 箱线、地理、词云、树图、网络分析（注：网络分析有更好工具如 Gephi）；可组合成交互仪表盘、可在线发布分享）；Tableau 走查示例（NFL 进攻球员 1999–2013 约 40000 行 Excel：连数据源选 Excel 工作簿、拖“Unique players”与“Zip codes”两表、Inner join 按 zip code；柱图：Conference 拖 Rows、College Wins 拖 Columns 取 Sum、选柱图、Conference 拖 Color；词云：Marks 切 Text、Conference 拖 Text 与 Size、度量取 Count；地理图：Longitude 拖 Columns、Latitude 拖 Rows、选地图、Birth Zip Code 拖 Color；仪表盘：开 dashboard 视图拖入各 sheet、可加格式与过滤器）；HW6 Tableau（下载学生版 Tableau Desktop、完成入门教程 Companion Workbook 并记录、小组交 Word 文档附截图）。
- 深度：**略讲**。理由：工具走查，照着做即可；概念已在主题 3-52 讲清。
- 来源：`CMPE-272/Lectures/Lecture-10_CMPE-272-Bond_FA26.pdf` Part III。
- 前置：主题 3-52。后依赖：无。

### 3.10 项目文档、课堂记录与参考资料

**主题 3-62：项目报告格式与项目计划模板**
- 大白话：大项目要交两份文档——报告是“做了什么、怎么做的、测得怎么样”，计划是“谁干什么、何时交、风险在哪”。
- 要点：`Project Report Format v1.doc`（注意模板抬头仍写 CMPE-131、Fall 2021，属旧模板沿用；结构：封面、摘要、致谢、目录；第 1 章 引言；第 2 章 背景与相关工作；第 3 章 系统需求与分析，要求配 UML 活动图、领域类图、状态机图；第 4 章 系统设计；第 5 章 实现；第 6 章 测试与实验；第 7 章 结论与未来工作；参考文献；附录；图 / 表清单）；`Project_Plan_document_v1.0.docx`（通用模板，占位符为购物类应用示例；章节：引言、背景与目标、架构与高层设计、组织分工表、开发过程、交付物表、项目风险表、沟通 Canvas / Git / GitHub、项目计划里程碑时间表与测试计划表）。
- 深度：**略讲**。理由：模板性文档，写项目时对照用，不必提前精读。
- 来源：`CMPE-272/Project Report Format v1.doc`、`CMPE-272/Project_Plan_document_v1.0.docx`。
- 前置：主题 3-42、3-43。后依赖：项目交付（报告占 3%，计划为交付物之一）。

**主题 3-63：课堂文字记录 9-9 与 9-23（口头版对照）**
- 大白话：两份课堂录音文字稿，分别是 Lecture-04 和 Lecture-06 的老师口头版——用来对照讲义，看老师上课实际强调了什么。
- 要点：`Transcripts/9-9.txt`（2123 行，约 00:16:40–02:51:16，发言人主要为 Andrew Bond；对应第 4 周云原生服务，与 Lecture-04 高度吻合；开篇去中心化治理“guardrail 内的自由”——各队自选技术栈，但共享 paved roads：OpenAPI / AsyncAPI、事件机制、遥测机制、公共框架与公共服务；基础设施即代码、与 GitHub CI / Jenkins 等 CI/CD 集成、渐进交付金丝雀、策略即代码、成本与配额 guardrail；消息与集成：中心消息总线、重试、DLQ、退避；exactly-once 是应用效果而非传输保证；编排 vs 编排事件对照；注意记录起于 00:16:40，并非从开课起完整记录）；`Transcripts/9-23.txt`（2201 行，约 00:27:50–03:26:21，发言人主要为 Andrew Bond，间有学生发言；对应第 6 周 ERP / SCM / CRM，与 Lecture-06 高度吻合；开篇扩展与核心的交互方式：扩展经由事件、API、side-by-side 应用调核心而非改核心；若厂商在核心内自带 AI agent 而你保持核心干净，厂商便比以往拥有你更多的流程；替换 ERP 之难：数据引力、流程即组织架构图；CRM 的经营哲学；呼叫中心自动化；注意记录起于 00:27:50，并非从开课起完整记录）。
- 深度：**略讲**。理由：对照性材料；讲对应 Lecture 时引用老师原话加强理解即可，不必逐行读。
- 来源：`CMPE-272/Transcripts/9-9.txt`、`CMPE-272/Transcripts/9-23.txt`。
- 前置：主题 3-21（对应 9-9）、3-37（对应 9-23）。后依赖：无。

**主题 3-64：厂商与参考资料（Cisco 协作两份、ATLAS BOM、诚信承诺、杂项）**
- 大白话：这几份不是考试内容，是背景参考：Cisco 协作架构是 2019 年厂商演讲，ATLAS BOM 是一台 GPU 工作站的配置单，诚信承诺是学术规范文件。
- 要点：`BRKCOL-1101.pdf`（54 页，Cisco Live 2019，Cisco Collaboration Overview：从分离的语音 / 视频 / 数据网络走向融合 IP 网络；Preferred Architecture：Jabber、PSTN、IP PSTN、CUBE、SX / MX / C 系列、IX 系列、Expressway C/E、CMS、TMS、VMN；托管协作 HCS；云协作 BroadCloud；本地平台 BE4000 / BE6000 / BE7000 家族）；`TECCOL-2982.pdf`（274 页，Cisco Live 2019，Unified Collaboration Architecture：Preferred Architectures、身份体系 Identity One Source、LDAP、SAML SSO、SCIM、本地 / 云 / 混合架构、联络中心；与 Lecture-02a 的身份管理有概念交集，可作厂商实现参考）；`ATLAS_BOM.pdf`（3 页，HP Z840 双 GPU 工作站配置单：2× Xeon E5-2690 v3、256GB 内存、2× Quadro GV100 32GB、NVMe + RAID1 + RAID5、Ubuntu 24.04.2、CUDA 12.8、PyTorch 2.10；散热为真实瓶颈；无 NVLink 故规划单 GPU 训练或数据并行；仅在 Lecture-11 / 12 企业 AI 需要本地 GPU 实验环境时作硬件参考）；`honestyPledge 20160202.pdf`（SJSU 政策 F15-7 学术不端定义：作弊与剽窃；承诺正文与签名栏；与大纲及 Lecture-01 的学术诚信、Lecture-05 的 AI 披露政策同属合规线）；`Hydroinformatics_Data.zip`（Readme.docx + 两份 2012 年 CR200 数据记录仪 .dat 文件；归属待确认，见第 6 节）；`anyconnect-macos / anyconnect-win`（Cisco AnyConnect VPN 安装包 4.10.05111，非教学内容）；`udoit.json`（仅 `{"courseId":"1616326"}`，Canvas 课程元数据）。
- 深度：**略讲**（参考性阅读）。理由：均不对应任何一章的考点；讲课时只在相关主题处提一句出处。
- 来源：见上。
- 前置：无。后依赖：无。

### 3.11 本批文件中没有的后续单元（缺口，不纳入教学）

按大纲，第 11–14 周的内容（Lecture-11 企业 AI I 平台与 MLOps、Lecture-12 企业 AI II LLM 集成、Lecture-13 企业安全、身份与供应链、Lecture-14 韧性、可观测与监控）对应的讲义**均不在本批文件中**。本批讲义实际只覆盖到第 10 周。这与“34 文件已下完”不矛盾——已下的是截至 2026-10-27 的已有文件，后续单元讲义尚未发布或尚未下载，待补齐后再排课。其中 Lecture-13 的供应链安全与 Lecture-14 的可观测性，已在 Lecture-05（策略即代码、SBOM 预告）与 Lecture-04（SLO）中预告，可先建立概念锚点，但不展开。

---

## 4. CMPE-255 路线图（Data Mining，教师 Vijay Eranti）——暂定版 ⚠️

> **本节全部为 PROVISIONAL（暂定）**。`~/workspace/course-materials/CMPE-255/` 在磁盘上是空的；本节仅依据 Canvas Modules 的 6 个模块、14 个外部链接项的**标题**编排，未读过任何一份 255 的实际课件内容。以下主题名、内容推测均不得当作已核实事实引用。**待 255 文件核实到盘后，本节必须重写**：按实际内容重标深度、补前置与依赖关系。
>
> 已知可迁移的锚点（来自已核实的 256 内容，不是 255 文件本身）：CRISP-DM 六阶段（见 256 主题 2-2）、聚类（见 256 主题 2-10～2-13）、数据准备与清洗（见 272 主题 3-56、3-58）。这些锚点可先讲，讲时明确说明“这是跨课迁移的同名概念，255 的具体讲法待文件核实”。

### 4.1 Module 1：Intro to Data Science - Tools setup（暂定）

**主题 4-1：Lecture 1 slide deck（暂定）**
- 推测方向：数据科学导论与工具环境搭建（与 256 Session 1 的导论部分可能重叠）。
- 深度：**暂定**，待文件核实后重标。
- 来源（标题清单）：Canvas Module 1 外部链接“Lecture 1 slide deck”。
- 前置：无（推测）。后依赖：待核实。

**主题 4-2：Data science demonstration projects repository（暂定）**
- 推测方向：GitHub 仓库 dlmastery/data_science_examples，含多个演示项目文件夹与 PROMPTS.md 等（仓库页面，非单个课程文件）。
- 深度：**暂定**（参考性材料）。
- 来源（标题清单）：Canvas Module 1 外部链接，仓库地址 https://github.com/dlmastery/data_science_examples/tree/main
- 前置：待核实。后依赖：待核实。

**主题 4-3：meeting summary / Meeting Transcript verbatim / Meeting Video lecture 1（暂定）**
- 推测方向：同一堂课的三种记录形式——Zoom 会议纪要（网页应用，无文件下载入口）、会议记录逐字稿（Google Doc）、Panopto 流媒体 lecture 1（非可下载文件）。
- 深度：**暂定**（课堂记录对照，讲课时以逐字稿与视频为准）。
- 来源（标题清单）：Canvas Module 1 外部链接三项；Panopto 地址 https://sjsu.hosted.panopto.com/Panopto/Pages/Viewer.aspx?id=5d4cafd9-d451-498f-b700-b4b1017647ce ；Zoom Doc 地址 https://docs.zoom.us/doc/47h1LoYuRiGPsT3ZOzgUYA?from=doc_share&skipCheck=1
- 前置：待核实。后依赖：待核实。

### 4.2 Module 2：Lecture 2（暂定）

**主题 4-4：Lecture 2 video（暂定）**
- 推测方向：未知（仅知为 Drive 视频，约 410M）。内容待核实，不猜测。
- 深度：**暂定**。
- 来源（标题清单）：Canvas Module 2 外部链接“Lecture 2 video”。
- 前置：待核实。后依赖：待核实。

### 4.3 Module 3：lecture 3（暂定）

**主题 4-5：lecture video + clustering slides（暂定）**
- 推测方向：聚类（clustering）——与 256 Session 3 的聚类大概率同名同主题，可先用 256 主题 2-10～2-13 作迁移讲解，讲时声明来源。
- 深度：**暂定**。
- 来源（标题清单）：Canvas Module 3 外部链接两项。
- 前置：待核实。后依赖：待核实。

### 4.4 Module 4：Lecture 4（暂定）

**主题 4-6：Lecture Video 1 + Lecture video part 0 + advanced clustering slides（暂定）**
- 推测方向：进阶聚类（advanced clustering）——可能是 256 Session 3 未展开的算法（如 DBSCAN、BIRCH、CURE、OPTICS、谱聚类、GMM）在 255 的展开版，也可能只是同一批内容的加深；**在文件核实前不得断言**。
- 深度：**暂定**。
- 来源（标题清单）：Canvas Module 4 外部链接三项。
- 前置：待核实。后依赖：待核实。

### 4.5 Module 5：intro to data mining and modern ML（暂定）

**主题 4-7：Lecture video part 1 + part 2（暂定）**
- 推测方向：数据挖掘导论与现代机器学习——可能与 256 Session 1 的导论与方法论重叠，也可能包含现代 ML 内容；内容待核实，不猜测。
- 深度：**暂定**。
- 来源（标题清单）：Canvas Module 5 外部链接两项。
- 前置：待核实。后依赖：待核实。

### 4.6 Module 6：data preparation lecture（暂定）

**主题 4-8：Data Preparation ops Slides（暂定）**
- 推测方向：数据准备操作——清洗、转换、约简等（与 256 的数据预处理、272 的 ETL / 数据质量主题可能重叠）。
- 深度：**暂定**。
- 来源（标题清单）：Canvas Module 6 外部链接一项。
- 前置：待核实。后依赖：待核实。

### 4.7 与 crisp-dm 作业的关系（跨课迁移，先讲、后核实）

CMPE-255 crisp-dm 作业截止 2026-11-03（日期来自作业要求；提交状态 UNKNOWN）。CRISP-DM 六阶段本身已在 256 主题 2-2 精讲覆盖，可先按该主题讲授方法论（Business Understanding → Data Understanding → Data Preparation → Modeling → Evaluation → Deployment，外圈可循环），作为 crisp-dm 作业的先行基础；待 255 文件核实后，再按 255 的具体要求（作业题面、评价标准）补齐差异。**不得把 256 的 CRISP-DM 讲法直接说成 255 的作业要求**。

---

## 5. 三门课总体教学顺序（Recommended overall order）

**先教 CMPE-256。** 它的“Build Your Personal Agentic AI Coworkers”作业截止 2026-11-01，是三门课中最近的截止日期；且该作业直接依赖 Session 8 的 Agent 笔记本与 Session 9 的 MCP，学完即可动手，链路最短。先教 256 还有一个附带收益：Session 1 的 CRISP-DM 可直接迁移给 255 的 crisp-dm 作业，等于一次备课服务两门课。

**再教 CMPE-255（暂定内容先行，文件核实后补齐）。** crisp-dm 作业截止 2026-11-03，排在 256 之后；但由于 255 文件尚未核实到盘，这一步先讲跨课迁移部分（CRISP-DM 方法论、聚类、数据准备，分别对应 256 主题 2-2、2-10～2-13 与 272 主题 3-56、3-58），同时推进文件核实；文件一到，立即按实际内容重讲 Module 1–6，不拖到 11-03 之后。

**最后教 CMPE-272（长期主线）。** 272 在本计划的考虑范围内没有 11 月初的作业截止日期（其作业日期以 Canvas 为准，本计划不作断言），但它是体量最大的一门（64 个主题）、期末占 25%、大项目占 33%、Final 在 12 月 9 日；因此放在两门截止日期靠前的课之后，按 Lecture-01 → Lecture-10 的顺序系统讲，讲完再补 Lecture-09 与 Lecture-11～14 的缺口，形成“先救急、后系统”的节奏。

---

## 6. 缺口与不确定性（Gaps and uncertainties）

### 6.1 未读文件（Unrecorded as covered）

| 文件 | 原因 | 处理 |
|---|---|---|
| `CMPE-272/Alternate Files/Lectures/Lecture-01_CMPE-272_Bond_FA26_pdf.pdf`（70 页） | 全部页面为图片、无文本层，文本提取失败 | 按页数与标题推断为 Lecture-01 的重复件，但未经逐页核对；复习以 Lectures 版为准 |
| `CMPE-256/Session3/CMPE256_InClass_DataScience_Research.pdf`（1 页） | 无文本层：PDF 元数据标题为 IMG_7022.jpg，全页为白板照片 | 经旋转图片人工辨认，仅能部分确认是一张电影特征打分表（影片含 La La Land、Dune；特征含 Music、Story、Acting、Direction、Cinematography、Cast；多为满分 10 分制），大量笔迹模糊、被擦除痕迹覆盖，无标题与题目说明，无法完整还原；复习以 Session 2 的物品画像为准，不要以此照片为准 |
| `CMPE-272` 两份 AnyConnect 安装包（macOS .dmg、Windows .zip，4.10.05111） | 二进制安装介质，未展开安装 | 非教学内容，不计为教学缺漏 |
| `CMPE-272/Hydroinformatics_Data.zip` | 仅列出包内清单（Readme.docx + CR200_LBR_BurgerKing_Data.dat + CR200_LBR_Mendon_Data.dat，均为 2012 年文件），未深入分析 | 在全部讲义中检索不到 Hydroinformatics / BurgerKing / Mendon 的提及，无法确定归属单元；待确认前不纳入任何一章的复习 |

### 6.2 部分页面无文本（整体文件仍已读）

272 各讲义内个别图片页（多为图表 / 截图 / 标题页），正文主题已由其余可读页覆盖；如需补图表细节须另行 OCR，本次未做：Lecture-02a 9 页、02b 13 页、03 9 页、04 5 页、05 8 页、06 15 页、07 13 页、10 2 页、TECCOL-2982 11 页。256 方面：Session 3 聚类讲义末尾约 20 页为空白 / 模板页；Session 2 推荐讲义后半部分有大段重复页。

### 6.3 重复文件（复习时只读一份）

- 256：`Session2/CMPE256_Recommender Systems_Session_1_20260820.pdf` 与 Session 1 原文件 md5 完全一致（逐字节重复）；`Session5/CMPE256_RecommenderSystems_Session_RecommendationSystems_20260827.pdf` 与 Session 2 推荐讲义仅 12 行差异（标题行 + 两处日期 08/27 → 09/24），内容重复；`Alternate Files/Session1/CMPE256_Recommender Systems_Session_1_20260820_pdf.pdf` 与 Session 1 原文件同为 99 页、同一结尾参考文献页，属同一讲义的不同导出版本（33 MB vs 5.2 MB，排版与 About Me 履历表述版本不同），不必重复复习。
- 256 易误判为重复、实际不是重复的两组：`D_cosineSimilaritywithDocs - Copy.py` ≠ `D_cosineSimilaritywithDocs.py`（前者是 4 句玩具文档的 TF-IDF 简化版，后者是 3 篇 Trump 文档的 CountVectorizer 版）；`Session6/AzureOpenAIService_Overall_Technical_20240314_v7.pptx` ≠ `Session5/AzureOpenAIService_Overall_Technical_20240918_v7.pdf`（前者为 2024 年 3 月 GPT-3 时代版，后者为 2024 年 9 月更新版，含 attention / 向量表示展开，应对照阅读）。
- 272：`Alternate Files/Lectures/Lecture-01` 疑似重复（见 6.1）；`Lecture-02a-SESSION`（37 页）是 02a（160 页）的课堂精简版、`Lecture-02b-SESSION`（33 页）是 02b（181 页）的课堂精简版，两份开篇均注明考试以完整讲义为准——复习以完整版为准，SESSION 版只用于确认课堂实际讲了哪些部分；`In-Class_ERP-Lab_BlueFin.ipynb`（35 cells，P2P / MRP / KPI 为可选）与根目录 `ERP_BlueFin_InClass_Assignment.ipynb`（19 cells，90–120 分钟，P2P 与一层 MRP 均为必做）同题不同版本，不可互相替代，提交以 Canvas 作业要求的版本为准。

### 6.4 内容缺口（真实缺失，不是摘录遗漏）

- **272 Lecture-09 缺失**：大纲第 9 周“Datastores, Databases and Query Languages”有实质新内容，但讲义不在本批文件中；第 9 周课堂练习（Datastore Speed Dating notebook）仍在，期末前须另从 Canvas 补 Lecture-09。
- **272 Lecture-11～14 缺失**：大纲第 11–14 周（企业 AI I 平台与 MLOps、企业 AI II LLM 集成、企业安全身份与供应链、韧性可观测与监控）讲义均不在本批文件中；本批讲义实际只覆盖到第 10 周。
- **272 第 8 周缺讲义属正常**：按大纲第 8 周为“项目摘要展示 + 期中考试”，无新讲授单元。
- **256 路线图话题无文件**：Time Series Modeling 与 TimeGPT（10/22）、音视频信号挖掘与聊天机器人（10/29）、流式架构与边缘设备推荐（11/05）、大数据到边缘设备（11/12）、超参数与 AutoML（11/19）；Session 7（Midterm）文件夹为空。
- **255 全部内容待核实**：磁盘上 0 文件；第 4 节全部为标题推测，文件核实后必须重写。
- **256 Hackathon 任务书信息缺失**：PDF 文本中无评分标准（rubric）、团队人数、提交方式与截止日期；末页页脚“November 01–02, 2025”与正文 2026 年 10 月 17 日矛盾，应视为旧模板残留，**不可当作 deadline 引用**。另注意：任务书实为两道题（多智能体咨询平台 + 结账市场篮子推荐），不是一道题的两个部分。
- **256 与 272 各有厂商长篇仅 skim**：256 的 Azure / Foundry 厂商讲义按标题与关键章节梳理，未逐字转录；272 的 BRKCOL-1101（54 页）与 TECCOL-2982（274 页）按议程 + 前段 + 主题判定 skim，未逐页转录——其“厂商参考、非核心讲义”的判定已有议程与前段内容支撑。

### 6.5 材料内部不一致与需要讲课时点明的点

- **256 Session 2 用户相似度结论不一致**：讲义前后两处结论不一致（一处写 Sriya & John 相似，一处写 Sriya & Shruti 相似）——讲课时以表格原始评分为准自行验算，不直接采信任一处结论。
- **256 余弦代码两处 bug**：`D_cosineSimilaritywithDocs.py` 的 stop_words 设置被覆盖（实际不去停用词）；`D_cosineSimilaritywithDocsFoodItems.py` 末尾调用了未定义的函数（按原文运行报 NameError）。讲代码前先讲透，见主题 2-20。
- **256 apyori 参数不一致**：讲义版参数（min_support=0.002）与交付的 .py 文件（0.009）不同；讲实战时区分两者，见主题 2-24。
- **256 store_data.csv 的 'nan' 陷阱**：空单元格经 `str(...)` 变成字符串 'nan' 参与挖掘；讲实战时先讲透，见主题 2-24。
- **272 SESSION 版专属内容**：NAT、Clos / Leaf-Spine / ACI、CIR / P95、控制 / 数据平面、Wireshark 只在 02b SESSION 精简版中展开，完整版未展开或在后段；复习时以 SESSION 版为准补全，见主题 3-11。
- **272 Lecture-06 企业系统优缺点多页图片**：文本未完全提取；讲 ERP 优缺点时以可读页为准，图片页细节待补。
- **272 大纲权重备注**：大纲附注往届 Canvas 权重曾误设为 0，按原始分折算比例与大纲不一致（提醒性质）；讲成绩构成时以大纲百分比为准，Canvas 显示异常以教师说明为准。
- **272 项目报告模板抬头陈旧**：`Project Report Format v1.doc` 抬头仍写 CMPE-131、Fall 2021，属旧模板沿用；结构可用，抬头信息不要照抄。
- **256 MCP 讲义部分幻灯片标注 MICROSOFT CONFIDENTIAL**：为微软内部安全口径，不宜直接当作公开 MCP 规范原文引用。
- **272 transcripts 不完整**：9-9 记录起于 00:16:40、9-23 记录起于 00:27:50，均非从开课起完整记录；引用时注意起止范围。

### 6.6 教学顺序上的依赖提醒

- 256 的 Session 8 / 9（Agent / MCP）依赖 Session 5（RAG / LLMOps）；不可跳过 RAG 直接讲 Agent。
- 272 的 Lecture-07（消息与组合）依赖 Lecture-04（集成五要素、韧性模式）；不可跳过 Lecture-04 直接讲 saga。
- 272 的 Lecture-10（现代数据栈）依赖 Lecture-09（存储选型，缺失）与 Lecture-06（ERP 数据模型）；讲 Lecture-10 前先用 Datastore notebook 补存储选型概念。
- 255 的 crisp-dm 可先用 256 的 CRISP-DM 迁移讲解，但 255 各 Module 的具体讲法必须等文件核实后重排；本计划第 4 节的顺序（Module 1 → 6）仅为 Modules 原顺序，不代表已验证的教学依赖。

---

*计划编制依据：CMPE-256 精读笔记（`/tmp/course-review/256-notes.md`）与 CMPE-272 精读笔记（`/tmp/course-review/272-notes.md`），以及 CMPE-255 Canvas Modules 标题清单。未修改 `~/workspace/course-materials/` 下的任何原文件；本计划为新增文件。*
