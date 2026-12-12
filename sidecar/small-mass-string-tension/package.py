"""Assemble the standalone review copy from the local TeX sources and four PDFs."""

from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
BASENAME = "small-mass-string-tension"
OUTPUT = ROOT / "output" / (BASENAME + ".zip")
JOBS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
FIXED = ("README.md", "NOTICE.md", "MAP.md", "build.sh", "check.py", "article.tex",
         "theorem.tex", "bibliography.tex", "short-reference.tex", "layout.tex")


def members():
    parts = re.findall(r"\\paperpart\{([\w-]+)\}", (ROOT / "article.tex").read_text(encoding="utf-8"))
    paths = list(FIXED)
    for job in JOBS:
        paths.extend((f"{job}.tex", f"output/pdf/{job}.pdf"))
    for lang in ("en", "zh"):
        for stem in (*parts, "convention", "opening", "significance"):
            paths.append(f"{lang}/{stem}.tex")
    for name in sorted(paths):
        data = (ROOT / name).read_bytes()
        if name == "layout.tex":
            local = rb"\IfFileExists{yurie-thm.sty}{\usepackage{yurie-thm}}{\input{theorem.tex}}"
            if data.count(local) != 1:
                raise ValueError("Check the local theorem package selection")
            data = data.replace(local, rb"\input{theorem.tex}")
        yield name, data


def main():
    subprocess.run([sys.executable, "check.py"], cwd=ROOT, check=True)
    contents = dict(members())
    checksums = "".join(f"{sha256(data).hexdigest()}  {name}\n" for name, data in contents.items())
    contents["SHA256SUMS"] = checksums.encode("ascii")
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in contents.items():
            info = ZipInfo(f"{BASENAME}/{name}", (2026, 12, 12, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (0o100755 if name.endswith(".sh") else 0o100644) << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(OUTPUT, "r") as archive:
        if archive.testzip() is not None or len(archive.namelist()) != len(contents):
            raise ValueError("Damaged package")
    print(OUTPUT.name, len(contents), sha256(OUTPUT.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
