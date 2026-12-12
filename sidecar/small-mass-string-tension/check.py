"""Compare the two editions at source level. This does not check a proof."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
LANG = ("en", "zh")
CHAPTERS = re.findall(r"\\paperpart\{([^}]+)\}", (ROOT / "article.tex").read_text(encoding="utf-8"))
PAPER = ["opening", "convention", *CHAPTERS]
DISPLAY = re.compile(r"\\begin\{equation\*\}(.*?)\\end\{equation\*\}", re.DOTALL)
INLINE = re.compile(r"\$[^$\n]+\$")
CITATION = re.compile(r"\\cite(?:\[[^]]+\])?\{([^}]+)\}")
LABEL = re.compile(r"\\label\{([^}]+)\}")
TAG = re.compile(r"\\tag\{([^}]+)\}\\label\{eq:([^}]+)\}")
REF = re.compile(r"\\(?:eqref|ref|partref)\{([^}]+)\}")
TRANSLATION = {
    r"M\ \text{为偶数}": r"M\ {\mathrm{even}}",
    r"\text{限制到 }": r"\text{on }",
    r"\text{作用空间为 }": r"\text{on }",
    r"\text{Cartan 常量}": r"\text{constant Cartan}",
    r"\text{其他情形}": r"\text{otherwise}",
    r"\text{对 }I\text{ 中一切实测试波包}": r"\text{for all real test packets in }I",
    r"\text{取平移后时刻的式 (4)}": r"\text{expression (4) at the shifted times}",
    r"\text{其中 }": r"\text{for }",
    r"\text{依测度收敛}": r"\text{in measure}",
    r"\text{固定 }g>0": r"g>0\ \text{fixed}",
}


def require(test, message):
    if not test:
        raise SystemExit(message)


def source(lang, stem):
    return (ROOT / lang / (stem + ".tex")).read_text(encoding="utf-8")


def normalized_display(text):
    for original, replacement in TRANSLATION.items():
        text = text.replace(original, replacement)
    return DISPLAY.findall(text)


def references(text):
    return [("sec:" + ref if ":" not in ref else ref) for ref in REF.findall(text)]


def compare(stem):
    en, zh = (source(lang, stem) for lang in LANG)
    checks = {
        "inline math": INLINE.findall,
        "display math": normalized_display,
        "labels": LABEL.findall,
        "section references": lambda t: [r for r in references(t) if r.startswith("sec:")],
        "equation references": lambda t: [r for r in references(t) if r.startswith("eq:")],
        "other references": lambda t: [r for r in references(t) if not r.startswith(("sec:", "eq:"))],
        "citations": CITATION.findall,
        "environments": lambda t: re.findall(r"\\(?:begin|end)\{[^}]+\}", t),
        "headings": lambda t: re.findall(r"\\(?:sub)*section\*?\{", t),
    }
    for kind, extract in checks.items():
        require(extract(en) == extract(zh), f"Mismatch in {stem} ({kind})")
    for text in (en, zh):
        require(text.count("$") == 2 * len(INLINE.findall(text)), f"Unpaired inline math in {stem}")
        require(text.count(r"\tag{") == len(TAG.findall(text)), f"Unlabelled formula in {stem}")
        for tag, key in TAG.findall(text):
            require(key == f"{stem}:{tag}", f"Wrong formula label in {stem} ({tag})")


def verify_edition(name, stems, bibliography):
    for stem in stems:
        compare(stem)
    text = "\n".join(source("en", stem) for stem in stems)
    labels = LABEL.findall(text)
    require(len(labels) == len(set(labels)), f"Duplicate label in {name}")
    missing = set(references(text)) - set(labels)
    require(not missing, f"Unknown reference in {name} {missing}")
    bib = (ROOT / bibliography).read_text(encoding="utf-8")
    keys = re.findall(r"\\bibitem\{([^}]+)\}", bib)
    cited = {key for group in CITATION.findall(text) for key in group.split(",")}
    require(len(keys) == len(set(keys)), f"Duplicate bibliography key in {name}")
    require(set(keys) == cited, f"Citation set differs in {name} {set(keys) ^ cited}")
    print(f"{name}  {len(INLINE.findall(text))} inline expressions, "
          f"{len(DISPLAY.findall(text))} displays, {len(TAG.findall(text))} tags, "
          f"{len(keys)} references")


if __name__ == "__main__":
    require(len(CHAPTERS) == 15 and len(set(CHAPTERS)) == 15, "Unexpected section list")
    verify_edition("Paper", PAPER, "bibliography.tex")
    verify_edition("Significance", ["significance"], "short-reference.tex")
