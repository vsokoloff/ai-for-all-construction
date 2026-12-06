"""Compile the editable LaTeX report and its BibTeX references."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile


def main():
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as build:
        subprocess.run(
            ["latexmk", "-pdf", "-halt-on-error", "-interaction=nonstopmode",
             f"-outdir={build}", "report.tex"],
            cwd=here, check=True,
        )
        shutil.copyfile(Path(build) / "report.pdf", here / "report.pdf")

    with zipfile.ZipFile(here / "preconstruction-overleaf.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for name in ("report.tex", "references.bib", "math_commands.tex",
                     "iclr2027_conference.sty", "iclr2027_conference.bst"):
            archive.write(here / name, name)
        for name in ("claim-comparison.pdf", "quantity-agreement.pdf", "claim-support.pdf"):
            archive.write(here.parent / "published-case" / "figures" / name, f"figures/{name}")


if __name__ == "__main__":
    main()
