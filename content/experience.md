---
title: 科研简历
date: 2023-10-24
layout: cv
summary: 朱旭东的科研简历，涵盖凝聚态物理、人工智能计算材料学、代表成果、项目与论文。
---

## 教育与工作经历 {#cv-experience}

| 时间 | 单位与任职 |
| --- | --- |
| 2025.05–至今 | **特任副研究员**，合肥综合性国家科学中心人工智能研究院。与[何力新教授](https://scholar.google.com/citations?user=_IbBsXUAAAAJ)合作，负责省科技创新攻坚计划和国家自然科学基金原创探索计划的合作单位课题，主导高介电材料的第一性原理计算与机器学习研究。 |
| 2023.03–2025.05 | **博士后**，中国科学技术大学与合肥综合性国家科学中心人工智能研究院，导师为[何力新教授](https://scholar.google.com/citations?user=_IbBsXUAAAAJ)。获中国博士后科学基金面上资助及安徽省博士后科研资助，出站考核获评优秀。 |
| 2016.09–2022.12 | **凝聚态物理博士**，中国科学技术大学，导师为[乔振华教授](http://staff.ustc.edu.cn/~qiao/publications.html)。研究方向包括低维体系、拓扑物相、第一性原理计算和分子动力学。 |
| 2012.09–2016.06 | **数理基础科学学士**，电子科技大学。 |

## 主要科研成果 {#cv-research}

### 机器学习原子势模拟 HfO₂ 相界与相变

用 ABACUS 计算数据训练 Deep Potential 原子势，建立局域晶相识别方法，对 HfO₂ 混合晶相界面开展万原子、纳秒尺度的模拟。研究揭示了界面取向和晶格匹配如何影响晶相选择、界面钉扎和相变路径，为用界面工程调控 HfO₂ 亚稳相提供了依据。成果发表于 *npj Computational Materials*，本人为第一作者及共同通讯作者。[期刊论文](https://doi.org/10.1038/s41524-026-02353-x)

### ZStar：极化、电响应与振动光谱软件

自主开发 ZStar，联合求解 Born 有效电荷与声子，支持介电、压电、红外和拉曼响应计算。软件可接入 ABACUS、VASP、CP2K 等第一性原理软件，也可配合 DeepH 等机器学习哈密顿量模型。相关工作流可用于构建电响应与光谱数据集，软件及计算平台已部署于国内某半导体龙头企业，用于 DRAM 电容材料研发。[软件文档](https://github.com/xdzhu/zstar/blob/main/docs/README.md) · [代码仓库](https://github.com/xdzhu/zstar)

### NextCrystal：对称性约束的晶体结构生成

构建结合化学计量、Wyckoff 位点约束和扩散模型的晶体结构生成流程。在论文的基准比较中，稳定性、唯一性和新颖性表现优于 DiffCSP++，并在无结构先验的条件下再发现低能反极性 HfO₂ oV-Pnma 结构。成果发表于 *Chinese Physics Letters*，本人为共同通讯作者。[期刊论文](https://doi.org/10.1088/0256-307X/43/10/100802)

## 科研项目与资助 {#cv-projects}

### 地球风与太阳风对月表矿物的差异太空风化机制及多同位素示踪

**2026.01–至今 · 合作单位课题负责人**

国家自然科学基金委员会原创探索计划。负责基于第一性原理计算的月壤离子注入机器学习模型，用于研究空间风化过程。

### 基于 CAE 与数字化技术的下一代高密度 DRAM 材料设计与制造优化

**2025.12–至今 · 合作单位课题负责人**

安徽省科学技术厅省级科技创新攻坚计划。负责高介电材料数据集计算、定向设计模型开发、候选材料筛选与性质验证。

### 博士后研究项目

- **基于能谷材料异质结的电子输运特性与拓扑相变研究**，中国博士后科学基金面上资助（2023），主持，已结题。
- **新型能谷材料的拓扑物相与电子输运特性研究**，安徽省博士后科研资助（2023），主持，已结题。

## 科研方法与合作 {#cv-methods}

- **第一性原理与材料模拟**：电子结构、拓扑性质、极化与介电响应、声子和分子动力学。常用 ABACUS、VASP、PYATB、Phonopy、Wannier90、WannierTools 和 ASE。
- **材料机器学习**：训练机器学习原子势，生成晶体结构，预测材料性质和电子结构哈密顿量。工作包括数据集构建、候选结构筛选及第一性原理验证。使用 DeepMD、MACE、DP-GEN、DeepTB 和 HAMGNN 等工具。
- **AI 辅助科研**：使用 Codex、Gemini 等工具辅助编程、数据分析和科研工作流开发。
- **软件与团队协作**：开发 PyKappa 和 ZStar，建设可复现的计算工作流。负责合作课题的申请撰写、协调与项目管理，指导博士生和本科生开展研究。

## 已发表论文 {#cv-published}

已发表 15 篇，其中本人为第一作者、共同第一作者或通讯作者的论文共 8 篇。**粗体**标出本人。# 表示共同第一作者，* 表示通讯作者。

1. **Xudong Zhu**<sup>\*</sup>, Junhong Li, Lixin He<sup>\*</sup>. [Interface-controlled phase stability in polymorphic HfO₂ revealed by machine-learning atomistic simulations](https://doi.org/10.1038/s41524-026-02353-x). *npj Computational Materials* (2026).
2. Jinming Mu, Lixin He<sup>\*</sup>, **Xudong Zhu**<sup>\*</sup>, Shi Yin<sup>\*</sup>. [NextCrystal: A Symmetry-Driven Generative Framework for Crystal Structure Prediction](https://doi.org/10.1088/0256-307X/43/10/100802). *Chinese Physics Letters* **43**, 100802 (2026).
3. Gan Jin, **Xudong Zhu**, Lixin He<sup>\*</sup>. [Enhanced shift current in GeTe/SnSe heterostructures for bulk photovoltaic effect](https://doi.org/10.1038/s41524-026-02122-w). *npj Computational Materials* **12**, 245 (2026).
4. Xiao Chen, **Xudong Zhu**, Xinyi Tang, Songming Miao, Guangwei Xu, Hanwen Zhang, Yuanbiao Li, Lixin He, Di Lu, Shibing Long. [Improving C–V Symmetry in High-k Capacitors via Nonuniform Nitrogen Doping: An Explanation Based on Built-in Electric Field Modulation Using the Landau Model](https://doi.org/10.1109/TED.2026.3747717). *IEEE Transactions on Electron Devices*, 1–6 (2026).
5. Hongwei Wang<sup>#</sup><sup>\*</sup>, Gan Jin<sup>#</sup>, Mingyang Du<sup>\*</sup>, Yuxin Li, Xu Li, **Xudong Zhu**, Yurong Yang, Baomin Wang, Xiaohui Liu, Chengwang Niu, Lixin He, Tian Cui, Karin M. Rabe<sup>\*</sup>, Feng Liu<sup>\*</sup>. [Strain-Induced Giant Topological Rashba Splitting](https://doi.org/10.1021/acsnano.5c16503). *ACS Nano* **20**(6), 4828–4834 (2026).
6. Zujian Dai, **Xudong Zhu**, Lixin He. [Intrinsic High Chern Numbers in Two-Dimensional M₂X₂ Materials](https://doi.org/10.1103/ktgw-2wx2). *Physical Review Letters* **135**, 256401 (2025).
7. Jiangbo Luo<sup>#</sup>, **Xudong Zhu**<sup>#</sup>, Xu Lian, Yuntian Zheng, Reshmi Thottathil, Wei Chen, Song Liu<sup>\*</sup>, A Ariando<sup>\*</sup>, Junxiong Hu<sup>\*</sup>. [Tuning oxygen vacancies in complex oxides using 2D layered materials](https://doi.org/10.1088/2053-1583/ada041). *2D Materials* **12**(1), 015022 (2025).
8. Dongdong Sun<sup>#</sup>, **Xudong Zhu**<sup>#</sup>, Shaochuan Chen<sup>\*</sup>, Haotian Fang, Guixu Zhu, Gongpeng Lan, Lixin He<sup>\*</sup>, Yuanyuan Shi<sup>\*</sup>. [Uniformity, Linearity, and Symmetry Enhancement in TiOₓ/MoS₂₋ₓOₓ Based Analog RRAM via S-Vacancy Confined Nanofilament](https://doi.org/10.1021/acs.nanolett.4c04434). *Nano Letters* **24**, 16283–16292 (2024).
9. Shi Yin<sup>\*</sup>, Xinyang Pan, **Xudong Zhu**, Tianyu Gao, Haochong Zhang, Feng Wu, Lixin He<sup>\*</sup>. [Towards Harmonization of SO(3)-Equivariance and Expressiveness: a Hybrid Deep Learning Framework for Electronic-Structure Hamiltonian Prediction](https://doi.org/10.1088/2632-2153/ad8d30). *Machine Learning: Science and Technology* **5**(4), 045038 (2024).
10. Hangsheng Gong<sup>#</sup>, Yihan Zhang<sup>#</sup>, Yuan Xue, Bowen Fang, Yuting Li, **Xudong Zhu**<sup>\*</sup>, Yi Du<sup>\*</sup>, Pai Peng<sup>\*</sup>. [NETosis-Inspired Cell Surface-Constrained Framework Nucleic Acids Traps (FNATs) for Cascaded Extracellular Recognition and Cellular Behavior Modulation](https://doi.org/10.1002/anie.202319908). *Angewandte Chemie International Edition* **63**(28), e202319908 (2024).
11. Huizhi Gao, Zhuoya Lu, Xingxing Zhao, Ke Zhang, **Xudong Zhu**, Rixin Cheng, Shi-Li Li, Zhikai Qi<sup>\*</sup>, Xian-Ming Zhang<sup>\*</sup>. [Singlet exciton and singlet/triplet self-trapped excitons for ultra-broadband white-light emission in a zero-dimensional cadmium bromide hybrid](https://doi.org/10.1039/D3TC01436C). *Journal of Materials Chemistry C* **11**(26), 9023–9029 (2023).
12. **Xudong Zhu**<sup>#</sup>, Yuqian Chen<sup>#</sup>, Zheng Liu<sup>\*</sup>, Yulei Han<sup>\*</sup>, Zhenhua Qiao<sup>\*</sup>. [Valley-polarized quantum anomalous Hall effect in van der Waals heterostructures based on monolayer jacutingaite family materials](https://doi.org/10.1007/s11467-022-1228-4). *Frontiers of Physics* **18**(2), 23302 (2023).
13. Zhikai Qi<sup>#</sup><sup>\*</sup>, Huizhi Gao<sup>#</sup>, **Xudong Zhu**, Zhuoya Lu, Xian-Ming Zhang<sup>\*</sup>. [Blue Light-Excitable Broadband Yellow Emission in a Zero-Dimensional Hybrid Bismuth Halide with Type-II Band Alignment](https://doi.org/10.1021/acs.inorgchem.2c03409). *Inorganic Chemistry* **61**(48), 19483–19491 (2022).
14. Fanghang Yu<sup>#</sup>, **Xudong Zhu**<sup>#</sup>, Xikai Wen, Zhigang Gui, Zeyu Li, Yulei Han, Tao Wu, Zhenyu Wang, Ziji Xiang, Zhenhua Qiao, Jianjun Ying, Xianhui Chen. [Pressure-Induced Dimensional Crossover in a Kagome Superconductor](https://doi.org/10.1103/PhysRevLett.128.077001). *Physical Review Letters* **128**, 077001 (2022).
15. Zhikai Qi<sup>#</sup>, **Xudong Zhu**<sup>#</sup>, Hongchang Jin, Tiezhu Zhang, Xianghua Kong, Rodney S. Ruoff, Zhenhua Qiao<sup>\*</sup>, Hengxing Ji<sup>\*</sup>. [Rapid Identification of the Layer Number of Large-Area Graphene on Copper](https://doi.org/10.1021/acs.chemmater.7b05377). *Chemistry of Materials* **30**(6), 2067–2073 (2018).

## 知识产权 {#cv-ip}

- **发明专利申请**：介电函数模拟计算方法、设备、存储介质及程序产品（CN202410957752.0）。
- **软件著作权**：第一性原理极化与介电性质分析软件（2024SR1413674）。
