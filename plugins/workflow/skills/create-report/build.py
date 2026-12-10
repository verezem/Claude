r"""Turn a report written as plain HTML into a single self-contained page.

Usage: python build.py body.html report.html

The body holds the content of <main> only (header, boxes, sections). This script adds the title, the fonts of my
slides (Source Sans 3 and Source Serif 4, embedded from fonts/, SIL Open Font License 1.1), the shared style and,
for a bilingual report only, the English / Russian toggle; it embeds every image referenced as src="figure.png"
(path relative to the body) as base64, and inlines every local script referenced as <script src="diagram.js"></script>.

Adapted from build.py of Victor Mangeleer's create-report skill (VikVador/Claude), shared with his agreement.
"""

import base64
import re
import sys

from pathlib import Path

HERE = Path(__file__).parent

# The fonts of my slides (verezem/Talks, theme/fonts), embedded so that the page loads no font from the web
FONT_FILES = {
    "Source Sans 3": ["SourceSans3-latin.woff2", "SourceSans3-latin-ext.woff2"],
    "Source Serif 4": ["SourceSerif4-latin.woff2", "SourceSerif4-latin-ext.woff2"],
}
LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF"


# Mathematics in LaTeX everywhere, rendered by MathJax as SVG (no font to load): \( … \) inline, \[ … \] apart
MATHJAX = (
    '<script>window.MathJax = { tex: { inlineMath: [["\\\\(", "\\\\)"]], displayMath: [["\\\\[", "\\\\]"]],'
    ' packages: { "[+]": ["boldsymbol"] } },'
    ' svg: { fontCache: "local" }, loader: { load: ["[tex]/boldsymbol"] } };</script>\n'
    '<script async src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.js"></script>'
)


# Only for a bilingual report (a .langs toggle in the header): English by default, the choice of a reader is
# remembered in their own browser only. A report without the toggle is left untouched.
SCRIPT = """<script>
(() => {
  const buttons = document.querySelectorAll(".langs button");
  if (!buttons.length) return;
  const set = (lang) => {
    document.body.classList.toggle("ru", lang === "ru");
    document.documentElement.lang = lang;
    buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
    try { localStorage.setItem("report-lang", lang); } catch (e) {}
  };
  buttons.forEach((b) => b.addEventListener("click", () => set(b.dataset.lang)));
  let saved = "en";
  try { saved = localStorage.getItem("report-lang") || "en"; } catch (e) {}
  set(saved);
})();
</script>"""


def font_faces() -> str:
    faces = []
    for family, files in FONT_FILES.items():
        for name, ranges in zip(files, (LATIN, LATIN_EXT)):
            data = base64.b64encode((HERE / "fonts" / name).read_bytes()).decode()
            faces.append(
                f"@font-face {{ font-family: '{family}'; font-weight: 200 900; font-style: normal; font-display: swap;"
                f" src: url(data:font/woff2;base64,{data}) format('woff2'); unicode-range: {ranges}; }}"
            )
    return "\n".join(faces)


def embed(match: re.Match, folder: Path) -> str:
    path = folder / match.group(2)
    kind = "svg+xml" if path.suffix == ".svg" else path.suffix.lstrip(".")
    return f'src="data:image/{kind};base64,{base64.b64encode(path.read_bytes()).decode()}"'


def inline_script(match: re.Match, folder: Path) -> str:
    return f"<script>\n{(folder / match.group(1)).read_text()}\n</script>"


def build(body: Path, output: Path) -> None:
    content = body.read_text()
    # Local scripts (e.g. diagram.js of the create-diagram skill) are inlined, as the page must be self-contained
    content = re.sub(r'<script src="(?!https?:)([^"]+)"></script>', lambda m: inline_script(m, body.parent), content)
    # The first title is the English one
    title = re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", content, re.S).group(1)).strip()
    content = re.sub(r'(<img\b[^>]*?\s)src="(?!data:|https?:)([^"]+)"', lambda m: m.group(1) + embed(m, body.parent), content)
    css = (HERE / "style.css").read_text()
    page = (
        f'<meta charset="utf-8">\n<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n{MATHJAX}\n'
        f"<style>\n{font_faces()}\n{css}</style>\n<main>\n{content}\n</main>\n{SCRIPT}\n"
    )
    output.write_text(page)
    print(f"{output} ({len(page) / 1e6:.2f} MB)")


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))
