"""Hitung ulang data publik C-L01 dan contoh sintetis. Tidak mengumpulkan data."""
from fractions import Fraction
from pathlib import Path
from statistics import mean
import sys

source = Path(sys.argv[1]) if len(sys.argv) > 1 else (
    Path(__file__).resolve().parents[4] / "kipp-triune-academic-commons"
    / "topics/01-ai-learning/04-case-studies/01-04-01-c-l01.qmd"
)
rows = {}
for line in source.read_text(encoding="utf-8").splitlines():
    if not line.startswith("| U0"):
        continue
    code, _, order, before, total1, after, total2, gain, *_ = (
        cell.strip() for cell in line.strip("|").split("|")
    )
    pre, post = [list(map(int, scores.split("-"))) for scores in (before, after)]
    if code in rows or len(pre) != 5 or len(post) != 5 or not set(pre + post) <= {0, 1, 2}:
        raise ValueError(code)
    if (sum(pre), sum(post)) != (int(total1), int(total2)):
        raise ValueError(f"Total berbeda pada {code}")
    g = (sum(post) - sum(pre)) / (10 - sum(pre))
    if round(g, 2) != float(gain.replace(",", ".")):
        raise ValueError(f"Gain berbeda pada {code}")
    rows[code] = (sum(pre), sum(post), g, pre[3], post[3], post[4])
    print(code, order, rows[code])

if set(rows) != {"U01", "U02", "U03", "U04"}:
    raise ValueError("Periksa versi tabel C-L01")
averages = [round(mean(column), 2) for column in zip(*rows.values())]
passed = [code for code, (_, end, g, _, _, transfer) in rows.items()
          if end >= 8 and g >= 0.5 and transfer == 2]
print("Rerata awal, akhir, gain, S4 awal, S4 akhir, S5 akhir", averages)
print("Memenuhi tiga syarat", passed)
if averages != [3, 7.5, 0.64, 0.25, 0.75, 1.5] or set(passed) != {"U02", "U04"}:
    raise ValueError("Ringkasan berbeda dari portofolio")

# Populasi, target, persen tanda benar dan keliru, pembilang dan penyebut acuan.
cases = {
    "K-L02": (100, 10, 80, 20, 8, 26),
    "K-L02 tanpa tanda": (100, 10, 20, 80, 2, 74),
    "K-L02 proporsi baru": (100, 20, 80, 20, 16, 32),
    "A": (100, 20, 75, 25, 15, 35),
    "A transfer": (100, 40, 75, 25, 30, 45),
    "B": (100, 40, 50, 25, 20, 35),
    "B transfer": (100, 20, 50, 25, 10, 30),
    "Demo": (1000, 30, 90, 10, 27, 124),
    "Kiriman": (200, 40, 75, 10, 30, 46),
}
for label, (n, target, hit, false, num, den) in cases.items():
    correct = Fraction(target * hit, 100)
    wrong = Fraction((n - target) * false, 100)
    if (correct, correct + wrong) != (num, den):
        raise ValueError(label)
    print(label, f"{num}/{den}", f"{num/den:.2%}")
