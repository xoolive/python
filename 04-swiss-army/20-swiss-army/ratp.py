from pathlib import Path

from pdfminer.high_level import extract_pages
from pdfminer.layout import LTChar, LTCurve, LTFigure, LTTextContainer, LTTextLine

texte_extrait: list[str] = list()
fonts: set[str] = set()
curve_colors: set[tuple[float, ...]] = set()


def process(element) -> None:
    if isinstance(element, LTFigure):
        for part in element:
            process(part)  # récursion
    elif isinstance(element, LTTextContainer):
        if isinstance(element, LTTextLine):
            texte_extrait.append(element.get_text().strip())
        for child in element:
            process(child)
    elif isinstance(element, LTChar):
        fonts.add(element.fontname)
    elif isinstance(element, LTCurve):
        curve_colors.add(element.stroking_color)


data_dir = Path(__file__).resolve().parents[2] / "data"
for page_layout in extract_pages(data_dir / "Plan-Metro.1607863858.pdf"):
    for i, element in enumerate(page_layout):
        process(element)

print(fonts)
print(curve_colors)
print(texte_extrait[:80])