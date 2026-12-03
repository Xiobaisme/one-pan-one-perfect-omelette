"""One Pan, One Perfect Omelette -- entry program.

Prints the complete omelette recipe and writes the same text to
/output/entry.txt, where the grader reads it. Pure standard library.

The recipe lives in a mapping from heading to lines, rendered in a
fixed order. Ordered sections get their lines numbered by a counter
that walks the lines one by one; the rendered paragraphs are joined
with blank lines, then checked against the competition's 1-1000
character gate before anything is written.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 1000

ORDER = [
    "THE GOLDEN 3-EGG OMELETTE (1 serving, 6 min)",
    "INGREDIENTS",
    "METHOD",
    "VARIATIONS",
    "TIPS",
]

SECTIONS = {
    "INGREDIENTS": [
        "3 large eggs, 1 tbsp cold water, 1/4 tsp salt, pinch pepper, "
        "1 tbsp butter, 30g grated Gruyere, 1 tbsp chives, 1 tsp olive oil.",
    ],
    "METHOD": [
        "Whisk eggs, water, salt, pepper 20 sec until uniform and frothy.",
        "Heat a 20cm non-stick pan on medium-low 1 min. Add butter and oil; "
        "swirl 30 sec until butter foams, never browns.",
        "Pour in eggs; stir gently 20 sec, scraping the base, until soft "
        "curds form.",
        "Stop stirring; set 30 sec until top is just glossy. Scatter Gruyere "
        "and chives on one half.",
        "Fold, slide onto a warm plate, rest 30 sec. Serve at once.",
    ],
    "VARIATIONS": [
        "- Smoky chorizo & manchego: use 30g manchego, add 25g crisped chorizo.",
        "- Green garden: add 30g wilted spinach, 1 tbsp feta, lemon zest.",
    ],
    "TIPS": [
        "Medium-low heat only: high heat squeezes out moisture and turns "
        "eggs rubbery.",
        "Take the pan off the heat while the top is still glossy; residual "
        "heat finishes it.",
        "Salt before whisking, never after, so curds stay tender.",
    ],
}

NUMBERED = frozenset({"METHOD", "TIPS"})


def number_lines(lines):
    """Prefix each line with its 1-based position, walking by index."""
    numbered = []
    index = 0
    while index < len(lines):
        numbered.append(f"{index + 1}. {lines[index]}")
        index += 1
    return numbered


def paragraph(heading):
    """Render one section: the title alone, or heading plus its lines."""
    if heading not in SECTIONS:
        return heading
    lines = SECTIONS[heading]
    if heading in NUMBERED:
        lines = number_lines(lines)
    return heading + "\n" + "\n".join(lines)


def render():
    """Render every section in order, separated by blank lines."""
    return "\n\n".join(paragraph(heading) for heading in ORDER)


def gate(text):
    """Refuse to emit text outside the competition's character gate."""
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise SystemExit(
            f"entry is {len(text)} characters, outside the 1-{CHAR_LIMIT} gate"
        )
    return text


def publish(text):
    """Write the entry where the grader reads it, and print it."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(text)


def main():
    publish(gate(render()))


if __name__ == "__main__":
    main()
