# Small-mass string tensions and the sine law in two-dimensional adjoint QCD

**二维伴随 QCD 的小质量弦张力与正弦律**

**Anonymous review copy · 匿名审阅稿**

These are two language editions of one proposed proof. Neither the two editions nor the checks of individual steps constitute independent confirmations. The full argument has not undergone human peer review or formal verification.

两种语言版本陈述同一个候选证明。两个版本和分段查错都不能算作相互独立的确认。完整推导未经人类同行评审或形式验证。

| Document 文稿 | English | 中文 |
| --- | --- | --- |
| Full paper 全文 | [PDF](output/pdf/paper-en.pdf) · [TeX](paper-en.tex) | [PDF](output/pdf/paper-zh.pdf) · [TeX](paper-zh.tex) |
| Significance 重要性说明 | [PDF](output/pdf/significance-en.pdf) · [TeX](significance-en.tex) | [PDF](output/pdf/significance-zh.pdf) · [TeX](significance-zh.tex) |

Theorem 1.1 uses the reference sector of the 29 October 2026 revision of *Theoretical Physics Research Atlas*, Problem 66. Section 1 includes the full model and the argument combining the later sections. The numbered sections, results and equation tags agree across editions. Equation tags start afresh in each section.

定理 1.1 采用《理论物理研究图谱》第 66 题 2026 年 10 月 29 日修订版的参考扇区。第 1 节完整陈述模型并组合各节的证明。两版的章节、定理、引理和公式编号对应。每节独立编排公式号。

* [Argument and evidence map · 论证与证据对照](MAP.md)
* [Attribution and reuse · 归属与使用范围](NOTICE.md)

## Reproduction · 重现

Use LuaLaTeX and latexmk with TeX Live 2025 or a compatible installation. The Chinese edition uses ctex with Fandol. Both use TeX Gyre Pagella and Heros, newpxmath, amsmath and amsthm. Bibliographies are included as TeX. No separate reference database, private input, network service or theorem prover is needed.

使用 TeX Live 2025 或兼容发行版中的 LuaLaTeX 与 latexmk。中文版使用 ctex 和 Fandol。两版均使用 TeX Gyre Pagella、Heros、newpxmath、amsmath 及 amsthm。参考文献已写入 TeX。编译不依赖单独的文献数据库、私有输入文件、在线服务或定理证明器。

From this directory, build any one document or run these commands in order. 在本目录中任选一份编译，或按下列顺序逐份生成。

```sh
sh build.sh paper-en
sh build.sh paper-zh
sh build.sh significance-en
sh build.sh significance-zh
```

The PDFs are written under `output/pdf/`. Final logs and auxiliary files are in `.aux/`. The optional source comparison uses Python 3.10 or newer and the standard library only. Run `uv run --no-project check.py` or `python3 check.py`. It checks bilingual structure, formulas and citations. It cannot establish the mathematical claims.

PDF 输出至 `output/pdf/`，末轮日志与辅助文件在 `.aux/`。可选的源码对比只需 Python 3.10 或更新版本及标准库，可运行 `uv run --no-project check.py` 或 `python3 check.py`。它核对双语结构、公式与引文，不能判定数学命题是否成立。

The archive includes a `SHA256SUMS` file. To check the distributed copies before rebuilding, run `shasum -a 256 -c SHA256SUMS` in the extracted directory. A different TeX distribution or font revision may change pagination or binary hashes.

压缩包附有 `SHA256SUMS` 文件。重编前可在解压目录运行 `shasum -a 256 -c SHA256SUMS` 核对所收文件。TeX 发行版或字体版本不同可能改变分页或文件散列。
