# 第 66 题审阅与恢复记录

2026-12-12 UTC。供 Owner 在本仓审阅。此记录和打包脚本不进入独立匿名包。

**交付口径为覆盖修订谱命题的候选证明。** 旧登记是部分结果。三份分段查错都有限定输入，尚无完整人类同行评审或形式证明。未改登记、上游、数学原稿或证明仓。

## 入口

* [独立匿名包](output/small-mass-string-tension.zip) 含四份 PDF、全部可编译 TeX、[双语入口](README.md)、[论证对照](MAP.md)、[使用范围](NOTICE.md)、编译与比对脚本、文件散列清单。只供审阅，未授权公开分发。
* [中文全文](output/pdf/paper-zh.pdf) 与 [英文全文](output/pdf/paper-en.pdf) 的总证明均在第 1 节。[中文说明](output/pdf/significance-zh.pdf) 与 [英文说明](output/pdf/significance-en.pdf) 各两页。
* 数学核阅可分两路。共同起点是引理 2.1、3.1、4.1、4.2 和 5.1。关于扇区的反向界可从引理 11.1 追到 6.1 至 10.1。非零性可从 15.2 逆查 13.1 与 15.1 所用的态是否相同。两路仅在主定理合并，非零性不依赖极点分类，扇区比较容许零响应。

## 固定版本

各路径相对于研究工作根。外部仓版本按核对时的快照记录，不要求匿名读者访问这些仓库。

| 材料 | 精确版本及用途 |
| --- | --- |
| 官方题面 | 上游主分支 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，题面最后变更 `4d6e859aab4cba3611afec312d6fb643a829ba1d`。本地同一树的 `TopicRef/theoretical-physics-research-atlas/research/problems/66-adjoint-qcd2-sine-law.md` 的 blob 为 `0c210b20f2f31c0158c6274034c281d8c22675da`，SHA-256 为 `17bcb4025219cad977b21a37abf0f2ce643cd8fcacd8e8596271d883a109fa2f`。已核对上游当前文件的 blob。 |
| 修订记录 | 同树 `research/records/66-adjoint-qcd2-sine-law-review-2026-10-29.md` 的 blob 为 `7fc685e58e276e01e4ebca6cb94257bfea483201`。第 2 号合并的提交是 `54ed0b5ea7b814d1ed75e6d6a4271c2b9e517ca1`。所查官方版本未见后续本题改动。 |
| 控制面 | `research-task` 的 `04c8d54a0360cb69a1a367f75580c1c4d5343076`，`problem/qcd2-66/status.toml` 仍为 Partial。`review.md` 的 11 月 16 日记录针对 `da16c972a323c810f4ec7a5d05bca2bc4eb58a6c`，不是下列 12 月候选的验收。 |
| 本仓既有研究 | `research/adjoint-qcd2-sine-law-3` 的 `95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2`，查看了 `output/n2-result.md`、`work/batch-handoff.md` 和相应题面输入。先前的第二单元在 `dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81`。旧工作在继承的分析前提下报告双色情形及一般上界。高颜色数的中性非零和匹配下界当时未闭合。 |
| 数学稿 | `research-atlas-cache/problem/0066-adjoint-qcd2-sine-law/attempt/20261211-bulk-mass-selection/`。分项合核基准 `bdbe4564448d9a989accac6939a988b2258df441`，含勘误的数学稿 `408cecba8629e47c6e8e19742842874c9242299d`，所用目录树 `f0fcb0d7c4c350687618c9055e58c2e9183117ad`。 |
| 英文合订稿 | `863676056a426b137569047d9d2a8126d1084689`，同目录树 `383022a12caba702e188fa9f99b9722dad6ee47e`。与数学稿的路径差异仅为入口、排版程序和 110 页 PDF。原 PDF 的 SHA-256 为 `b0b667c09b6b5081fd47dd89bfb4bd23a6fc0f6d34170b3d502198fe955375f2`。复用构成合订稿的固定英文正文，未嵌入其带署名的封面或 PDF。 |

官方题面、本仓第三单元输入和 Comparator 保存的题面在还原固定链接后全文相同。旧缓存的 `problem.md` 不作题面。偶数 $N$ 的差值采用裸 $N/2+k$ 减裸 $N/2$。早期旧参考下双色上极限非正，即使换号也只提供非负方向，不能推出本题要求的极限存在或严格正性。

## 原稿与本版的对应

* 英文合订稿第 1 至 15 节按原顺序对应两种语言目录下同名 TeX 文件。第 1 节改写为自足模型与总证明，保留六步推理，补出光滑型芯、有限扇区非空、同一子列传递热迹下界、共同质量区间的选取。二聚体只固定中心相位并给出有限格试探截面，不把大质量的真空选择延拓到小质量。
* 由第 2 至 15 节原文提取的 275 个陈列公式均已逐一对照。第 13 节把原来未编号的动量平台记作式 (1)，原式 (37)、(38) 改为 (33)、(34)。式 (17)、(21)、(31)、(32) 不变。原第 16 节的角平均与带附加假设的点场方案未使用，不收入独立稿。原第 17 节改作两版共用的学术参考文献，删去私有链接并将用到的推导留在正文。
* 旧版 `33c1dc426833477b01e337c72983c9fe4e50d1bd` 的非偶多弧输入主张不成立。自 `140694e7eaf8778df107670c34987da0fb3a7cb2` 起要求偶态。引理 4.1 用偶态的分级乘积。第 5、6、11 节及总证明明确在固定角色内先作宇称与空间平移平均，再选取局域及固定带宽的共同子列。保留两种物理宇称。
* 规范历史从 `140694e7` 的平滑有限实对称窗、`0a7db0383b721c8e041cf08d85c46fb3d2c6b59f` 的时间缝与正性、`e8e307912b3b187d4b965d78129b29bd3a482d11` 的转子和双向形式估计继续到最终数学稿。引理 15.1 只断言普通全迹下固定波包经正欧氏时间平滑及位移平均的下界。两副本共享同一个径向桥、噪声和一次剩余 Haar 投影，电项为总流平方。
* 引理 15.2 只使用无倾斜时按迹归一化的完整基态投影。先移去空间流窗，再固定周长取零温，之后按引理 12.1 选择共同周长子列。任意固定 $r$ 的全周长下极限可传给此子列，最后令 $r$ 增大。第 13 节只给应力两点谱支撑的隙。有限圆周的极分解对所有切线序列适用，故也适用于对齐块的两种扰动态。
* 以单位耦合的 $A_N=-\beta_0$ 记系数。第 11 节单独允许 $A_N=0$。在非零性论证成立时，对 $N\ge3$ 得 $c_N=2A_N\tan(\pi/(2N))$。对 $N=2$ 只能得 $c_2=\beta_1-\beta_0\in[A_2,2A_2]$。有限个非零扇区各自的正右极限给出同一 $\delta_N$，再由精确缩放恢复所有 $g>0$。未推断有限周长的扇区排序、单个真空的唯一性或全理论质量隙。

## 分段查错

以下均为 `research-task/task/research-swarm/lean/review/` 下的审读材料。本次读取的 SHA-256 与固定数学稿 `review.md` 所列一致。审读材料没有对本版排版与每行改写重新签署。

| 材料 | 可追踪部分 | 适用限制 | SHA-256 |
| --- | --- | --- | --- |
| `qcd-history.md` | §2、§4–6、§14–15 的调节器、实周长变分、热迹和波包下界 | 本身不给带电下界，也不证明应力隙 | `fcbf5f05ffe4a9f7712f3e175a093030de7df60275f87138b7a8161e087edfa2` |
| `qcd-spectrum.md` | §3、§7–8、§12–13 及 §15 的不变投影论证 | 依赖物理重接、普通热迹、包下界及其正则性输入 | `e5128a50ab1d4d50c8ab137eeb832dad6aa226ef7dcfebb0d0bd4c740db3c3ee` |
| `qcd-algebra.md` | §6–11 的支撑、局域操作穷尽、绕行相位、带电下界与双色特例 | 以可实现的物理切线、能量取等、带宽移除为前提，不给中性响应的严格符号 | `51f16e50c4887088f73fca1378ec5f8016e3b32778c9331b4de01d4a69422a4a` |

## 形式陈述与核验状态

`research-atlas-comparator` 核对版本为 `7ef5dba19eafb45ca622c236980032d7e76ab6a7`。本题陈述最近变更为 `734bec80a6549cd948819f07436cf4fadd117616`。下表中的名称均在 `lean/ResearchAtlas/Atlas0066AdjointQcd2SineLaw/` 下。只读了源码及登记，未启动 Lean 编译或重核验。

| 论文范围 | 陈述对应 | 实际证据 |
| --- | --- | --- |
| §1.1 模型、物理态、参考与谱底 | `Definition.lean` 的 `Regulator`、`reference`、`InSector`、`hopping`、`formEnergy`、`SectorBottom` | 有定义。归一化光滑波函数上的下确界与闭型谱底的联系在正文解释。 |
| §1 式 (1) | `ContinuumDifference`、`BulkTensions` | 是待满足的极限谓词，包含 $M=2q+2$ 及每个 $L>0$。 |
| 定理 1.1 的完整量词 | `Challenge.lean` 的 `small_mass_sine_law`，其中 $N=n+2$ | 证明体仍为 `sorry`。两项 AI pass 仅针对陈述。登记为 Drafted，Lean proof 为 None。 |
| §2–15 的候选推导 | 未找到与本推导对应的完成证明 | 未形式化。未把可能存在的陈述编译、定义文件或其它课题的构建记录记作本题证明编译。无 Comparator 接受证据。 |

本次成功编译的对象是四份 TeX 文稿。这里不对陈述仓本身是否已编译作新的断言。

## 公开工作及查重范围

核对日为 2026-12-12 UTC。下表记录检索到的相邻工作和可见目录。未在所列范围定位到同时覆盖本题调节器、参考标号、两重谱极限、严格符号及一般 $N$ 首阶系数的公开证明或反例。不对未收录或非公开成果作断言，也不据此主张优先权。

| 范围 | 固定入口与区分 |
| --- | --- |
| OpenAI | 核对 [math 文稿目录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)、[形式化清单](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)、[ten-proofs](https://github.com/openai/ten-proofs/blob/94bc0feb6a9ff12c7d31d6de640a725c9d43d2b6/formalization.yaml)。[质量 QCD 项目核对稿](https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/docs/assessment-1.tex) 讨论四维 SU(3)、六味基本表示 Dirac 场及 Wilson 费米子，与本文二维伴随 Majorana 模型不同。 |
| Anthropic | 核对[研究发布页](https://www.anthropic.com/research)和 [formal-math](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md)。所列数论格问题与格点规范场的能谱极限不同。 |
| Google DeepMind | 核对[研究发布页](https://deepmind.google/research/)、[Aletheia](https://github.com/google-deepmind/superhuman/blob/40c1a885f5c9a8fee7fd857fce1d661ceb8210d9/aletheia/README.md)、[Cogentic](https://github.com/google-research/google-research/blob/4f8b1d34ffe4f6440b4ed5a14af16b22699e8546/cogentic_research_papers/README.md)、[Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/README.md)、[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/README.md) 与 [PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md)。[Jordan–Wigner 模块](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/JordanWignerExt.lean) 实现有限 Majorana 代数，不含本文极限论证。 |
| Hexagon | [2612.00919v1](https://hexagonmath.org/2612.00919v1) 的逐体积一致转移矩阵隙对应三维 SU(2) Wilson 纯规范场及给定耦合区间。[2612.01028v1](https://hexagonmath.org/pdf/2612.01028v1) 讨论同一类三维模型的有限物理盒与数值比较。其谱隙与本文的应力两点谱隙不是同一对象。 |
| 物理文献 | [Komargodski 等](https://arxiv.org/html/2008.07567v2#S6.SS4) 式 (6.50) 明确提出正弦律并解释一般 $N$ 计算对离散规范化的依赖。[最初的哈密顿量研究](https://arxiv.org/abs/2311.09334v2)和[后续论文](https://arxiv.org/abs/2409.19164v2)给出交错模型和强耦合、数值结果。[Wilson 离散化](https://arxiv.org/abs/2404.03801v1)、[无限格上的凝聚量](https://arxiv.org/abs/2601.16262v1)、[激发谱参数依赖](https://arxiv.org/abs/2610.25567v1)和 [12 月的探针能流模拟](https://arxiv.org/abs/2612.06855v1)各有不同的可观测量、调节器或颜色数限制。后者的伴随 SU(2) 是最直接的近期张力比较，已纳入引言。 |

主要数学文献的定位按正文版本。[Edie-Michell–Snyder](https://arxiv.org/abs/2503.13641v2) 与 [Edie-Michell–Wenzl](https://arxiv.org/abs/2504.07201v1) 提供嵌入、分支和图资料。[Gui](https://arxiv.org/html/2505.03235v3#S6)、[Bischoff](https://arxiv.org/html/1608.00253v1#S5) 与 [Bischoff–Del Vecchio–Giorgetti](https://arxiv.org/html/2204.14105v2#S6) 支撑局域包含、诱导和操作单纯形的使用。固定绕行下的极值及其在物理切线态上的反向界是本稿需论证的部分。[Chevyrev–Klose–Mohamed](https://arxiv.org/abs/2607.22236v1) 的定理 2.24 和 6.1 给连续性与小区域规范选择，不给本稿的正则热迹同一性或熵界。例如可取矩阶 $640$、$\alpha'=0.472$、$\alpha=0.47$、$\beta=0.78$ 和波包指数 $2/3$，有 $\alpha'<1/2-16/640$、$3/4<\beta<6\alpha-2$。外部定理的边界不等于整条应用已获外部确认。

## 重现与审阅状态

* [本地源码](README.md) 在本机优先使用已安装的定理环境。独立包的排版文件直接加载随附的标准 amsthm 定义，不分发本机样式、字体安装文件、上游私有题档和研究稿。编译只依赖公开 TeX 组件。没有把第三方代码另授许可。使用范围见 [NOTICE.md](NOTICE.md)。
* 本机由当前目录执行下列命令。每次只编译一个文件，每份由同一把共享锁独立保护。已实测 TeX Live 2025、LuaHBTeX 1.22.0 与 latexmk 4.87。依审阅要求，长稿未逐页目检。
* 已在新目录中从匿名包分别重编四份。末轮日志未报缺字、溢出、欠满、未决引用或其它警告。新目录与工作目录四对 PDF 逐字节相同。该相同性限于本次工具链。匿名包校验清单覆盖除清单自身外的 54 个文件。PDF 作者栏均空，未检出个人资料、本机路径或私有链接。每篇论文的 277 个内部链接均可定位，25 处总证明公式链接与目标页一致，20 个不同外链只指向 arXiv 或 DOI。
* 每篇全文有 15 节、1 个主定理、17 个引理、177 个公式编号和 23 条文献。两版 2,906 个行内式按序相同，295 个陈列公式在翻译明确的公式内文字后相同。重要性说明各有 33 个行内式、3 个陈列公式及 5 条文献。以上是文档核验结果。

```sh
root=$(cd ../../../.. && pwd -P)
for job in paper-en paper-zh significance-en significance-zh
do
    sh build.sh "$job" /usr/bin/lockf -k "$root/research-task/.state/lock/tex.lock" /usr/bin/nice -n 12 || exit 1
done
uv run --no-project check.py
uv run --no-project package.py
```

| 固定交付 | 页数 | SHA-256 |
| --- | ---: | --- |
| [英文全文](output/pdf/paper-en.pdf) | 101 | `d12a47defbf816b15be28ca60ecd7934df92240315de2c424d5a26f9ed630d70` |
| [中文全文](output/pdf/paper-zh.pdf) | 89 | `dfb78d1d9d73eee64cf495dd64825a6ad5def0e73071a4caf743ff32a8818071` |
| [英文重要性说明](output/pdf/significance-en.pdf) | 2 | `4a06d953f37bc5b1940475baac45ce26ca0494a24cdbfa18c7e989be40ee9b10` |
| [中文重要性说明](output/pdf/significance-zh.pdf) | 2 | `26dd207bec6c7fe64875019342d76d5ad19c17fc356780ca1727a0724f07d73d` |
| [独立匿名包](output/small-mass-string-tension.zip) |  | `2770d5ee7d437e32e5f65f065d50d29a0327460f830e650ed6b82727899c0236` |

本版停在私下审阅阶段。若有新的数学勘误，从上述研究稿固定提交到新版本只比较本题目录，先核改动的命题、依赖和量词，再同步更新两种语言、两份说明及证据记录。没有安排对外发布、主动推送或修改远端配置。
