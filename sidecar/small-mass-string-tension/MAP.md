# Argument and evidence map · 论证与证据对照

The scope is the revised spectral problem for one periodic adjoint Majorana fermion. The fixed convention, external mathematical inputs and deductions of the manuscript have different evidential status. All numbered results below are parts of a proposed proof. Checks of portions of the argument do not certify the whole.

对象是单个周期伴随 Majorana 费米子的修订谱命题。固定约定、引用的外部数学结果与本文推导的证据地位不同。下列编号结论均属于候选证明。对部分论证的查错不能认证全链。

## Statement · 陈述

* **Fixed model.** Section 1.1 specifies the Hilbert space, electric generators, Gauss law, hopping sign and center action. Both parities and the full link space enter the infimum. For even $N$ subtract bare $N/2$ from bare $N/2+k$, modulo $N$.
* **固定模型。** 第 1.1 节给出 Hilbert 空间、电场生成元、Gauss 定律、跃迁符号和中心作用。下确界包含两种宇称和完整链路空间。偶数 $N$ 时，取裸 $N/2+k$ 减裸 $N/2$，标号按模 $N$ 计算。
* **Prediction.** The sine profile is due to [Komargodski et al., §6.4](https://arxiv.org/html/2008.07567v2#S6.SS4). The periodic staggered Hamiltonian is that of [Dempsey et al., §2.1](https://arxiv.org/html/2409.19164v2#S2.SS1). These fix the context. The ordered limits and the nonzero response remain proof obligations in this manuscript.
* **物理预言。** 正弦形状与周期交错哈密顿量分别来自上引两篇工作。在此调节器上建立有序极限和非零响应是本文承担的论证，不能从背景文献直接读出。

## Implication · 推导

Equation numbers in each row refer to the indicated section. 各行的公式号属于该行指明的节。

| Step 论证 | Location 位置 | Conclusion and dependence 结论与依赖 |
| --- | --- | --- |
| Fixed circumference 固定周长 | Lemma 2.1, (3), (8), (10) | Dimer calibration fixes the label. Compact form convergence on all even site counts gives the first difference limit. Equal massless bottoms do not imply equal multiplicities. 二聚体校准标号。沿全偶数列的二次型紧收敛给出第一重极限。无质量谱底相等不推出重数相同。 |
| Local dynamics 局域动力学 | Lemma 3.1, (4), (6), (7) | The common graph domain supports the weak commutators. Cell squares and transport give the speed bound and agreement on a common arc. 共同图域承载弱对易关系。单元平方和输运给出速度界及公共弧上的相容性。 |
| Real length 实周长 | Lemmas 4.1, 4.2, (13), (16)–(19) | Closing intervals preserves the specified character. The cost per join is bounded. The shifted subadditive bound applies to real lengths. The aligned block retains the interior algebra. 区间闭合保持指定特征标，接缝代价有界。带偏移的次可加界适用于实周长。对齐块保留内部代数。 |
| Right derivative 右导数 | Lemma 5.1, (7)–(13) | Compare mass forms at fixed physical bandwidth, take the length limit, then remove the bandwidth. Polar comparison gives a neutral trial. 在固定物理带宽比较质量型，先取周长极限，再移去带宽。极分解给出中性试探态。 |
| Physical return 回到物理圆周 | Lemma 6.1, (5), (9), (11)–(16) | The inverse-square current measure permits finite transport. Realizability forces equality and eliminates the residual zero-frequency field. 逆平方流测度条件允许有限输运。物理可实现性迫使各界取等，排除残余零频电场。 |
| Bounded currents 有界流代数 | Lemmas 7.1, 8.1, 8.2, §8 (13) | Mixture slopes imply support reduction. A fixed symmetric vector then gives a fixed bounded current algebra. 混合斜率推出支撑约化，据此才从对称向量固定得到有界流代数固定。 |
| Sharp flux bound 通量最优界 | Lemmas 9.1, 10.1, 11.1 | Exhaustion of interval operations and localization give the converse to the trial bound. The two-color case uses an odd winding. 穷尽区间操作并作局域化，得到试探界的反向不等式。双色情形使用奇绕行。 |
| Stress channel 应力通道 | Lemmas 12.1, 13.1, §13 (17), (21), (31), (32) | The corrected graph identity and norm saturation give a lower bound on invariant mass squared for the stress measure. 修正的图恒等式和范数饱和给出应力谱测度的不变质量平方下界，不给出全谱隙。 |
| Ordinary trace 普通热迹 | Lemmas 14.1, 15.1, §15 (1)–(8) | One and two copies use the same gauge history. The lower bound is for a bounded packet averaged over displacements and smoothed at positive Euclidean time. 单副本与双副本共用规范历史。下界只适用于在正欧氏时间平滑并对位移平均的有界波包。 |
| Strict sign 严格符号 | Lemma 15.2, §1 (6)–(7) | If the neutral response vanished, the polar test on perturbed blocks and the translation identity would force rapid decay of the same correlation. 若中性响应为零，扰动块上的极分解检验与平移恒等式将迫使同一相关函数快速衰减。 |
| All sectors 全部扇区 | Theorem 1.1, §1 (1)–(5), Step 6 | Positive slopes at unit coupling yield one interval by a finite minimum over nonzero sectors. Exact scaling extends it to every coupling. 单位耦合下逐扇区的正斜率给出有限个区间，取共同区间后由精确缩放覆盖全部耦合。 |

## State and order of limits · 态与极限次序

* The charged comparison averages parity and spatial translations in a fixed sector before taking a common local subsequence. Averaging an ensemble does not discard either physical parity.
* 带电比较在固定扇区内先作宇称平均和空间平移平均，再取局域共同子列。平均的是系综，物理空间中的两种宇称都保留。
* The sign argument uses the full massless ground projector normalized by its trace. Remove the auxiliary current cutoff at fixed circumference and inverse temperature, then send the inverse temperature to infinity at that circumference. For each fixed separation index, take the same subsequence of circumferences used for the stress measure. Only afterwards increase the separation. The charged trials need not approach that particular state.
* 严格符号论证使用按迹归一化的无质量全基态投影。在周长和逆温固定时去掉辅助流截断，再于该周长令逆温趋于无穷。对每个固定位移指标，沿构造应力测度的同一周长子列取极限，最后才增大位移。带电试探态不必趋于这个特定的态。

## Verification boundary · 核验边界

A typeset document, agreement of formulas between languages, and a formal statement of a problem are distinct from a machine-checked proof. No theorem in this edition is claimed to have a verified Lean proof. No human peer-review verdict is reported.

文稿编译、双语公式一致和问题的形式陈述都不等于机器核验的证明。本版不宣称任何定理已有核验通过的 Lean 证明，也没有人类同行评审结论。
