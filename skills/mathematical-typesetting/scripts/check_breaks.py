"""List likely short last lines of paragraphs and widows in a PDF.

Needs pdftotext from Poppler. This is a heuristic on extracted text. It also reports
text inside figures and displays, and misses some breaks. Confirm each candidate on
the rendered page.
"""
import argparse
import re
import subprocess


def indent(line):
    return len(line) - len(line.lstrip())


def candidates(page, ignore=()):
    lines = page.split("\n")
    prose = [i for i, line in enumerate(lines)
             if line.strip() and not re.fullmatch(r"[\d\s.]+", line.strip())
             and not any(text in line for text in ignore)]
    if len(prose) < 2:
        return
    widths = sorted(len(lines[i].rstrip()) for i in prose)
    full = widths[int(len(widths) * 0.8)]
    first, second = prose[:2]
    if len(lines[first].strip()) < 0.6 * full and second > first + 1:
        yield "widow", lines[first].strip()
    for before, i in zip(prose, prose[1:]):
        text = lines[i].strip()
        after = lines[i + 1] if i + 1 < len(lines) else ""
        ends = not after.strip() or indent(after) > indent(lines[i]) + 1
        follows = before == i - 1 and len(lines[before].rstrip()) >= 0.85 * full
        short = len(text.split()) <= 2 or len(text) < 0.2 * full
        if ends and follows and short and not text.endswith(":"):
            yield "short last line", text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf")
    parser.add_argument("--last-page", type=int, help="stop after this page")
    parser.add_argument("--ignore", action="append", default=[], metavar="TEXT",
                        help="skip lines containing TEXT, such as a running title (repeatable)")
    args = parser.parse_args()
    text = subprocess.run(["pdftotext", "-layout", args.pdf, "-"], check=True,
                          capture_output=True, text=True).stdout
    for number, page in enumerate(text.split("\f")[:args.last_page], 1):
        for kind, line in candidates(page, args.ignore):
            print(f"p. {number}: {kind}: {line[:60]}")


if __name__ == "__main__":
    main()
