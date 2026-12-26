#!/usr/bin/env python3
"""Writes src/tables.sn from the Unicode Character Database.

    python3 scripts/unicode.py DIRECTORY

DIRECTORY holds the files of https://www.unicode.org/Public/18.0.0/ucd/ under their own names.
"""
import re
import sys
from pathlib import Path

VERSION = "18.0.0"
UCD = Path(sys.argv[1])
PACKAGE = Path(__file__).resolve().parents[1]


def read(name):
    text = (UCD / name).read_text(encoding="utf-8")
    header = re.match(r"# \S+-(\d+\.\d+\.\d+)\.txt", text)
    if header and header[1] != VERSION:
        sys.exit(f"{name} is of Unicode {header[1]}, not {VERSION}")
    return text


def rows(name, missing=False):
    """(first, last, fields) of every line; with `missing`, those of the @missing lines, which give the defaults."""
    for line in read(name).splitlines():
        if missing:
            if not line.startswith("# @missing:"):
                continue
            line = line[len("# @missing:"):]
        fields = [field.strip() for field in line.partition("#")[0].split(";")]
        if fields[0]:
            first, _, last = fields[0].partition("..")
            yield int(first, 16), int(last or first, 16), fields[1:]


def ranges(values):
    """The sorted (first, last, value) triples of a {code point: value} map, without the zeros."""
    found = []
    for code, value in sorted(values.items()):
        if not value:
            continue
        if found and found[-1][1] == code - 1 and found[-1][2] == value:
            found[-1][1] = code
        else:
            found.append([code, code, value])
    return [number for triple in found for number in triple]


def table(name, numbers, comment=""):
    lines = ["    " + "، ".join(map(str, numbers[i:i + 15])) for i in range(0, len(numbers), 15)]
    return f"{comment}عام ليكن {name}: متجه ط32 = [\n" + "،\n".join(lines) + "\n];\n"


def write(path, *parts):
    header = f"// Written by scripts/unicode.py from the Unicode {VERSION} character database; do not edit by hand.\n"
    (PACKAGE / path).write_text(header + "\n".join(parts), encoding="utf-8")


LOOKUP = """// The value of a code point in a sorted table of (first, last, value), or `otherwise` outside its ranges.
عام عرف قيمة_النطاق(النطاقات: &متجه ط32، المحرف: ط32، البديل: ط32): ط32 {
    ليكن البداية: متغير عدد = 0;
    ليكن النهاية: متغير عدد = الطول(*النطاقات) / 3;
    طالما (البداية < النهاية) {
        ليكن الوسط: عدد = (البداية + النهاية) / 2;
        إذا (المحرف < (*النطاقات)[الوسط * 3]) {
            النهاية := الوسط;
        } وإلا إذا (المحرف > (*النطاقات)[الوسط * 3 + 1]) {
            البداية := الوسط + 1;
        } وإلا {
            أرجع (*النطاقات)[الوسط * 3 + 2];
        };
    }
    أرجع البديل;
}
"""


data = {}
for line in read("UnicodeData.txt").splitlines():
    fields = line.split(";")
    data[int(fields[0], 16)] = fields

classes = {code: int(fields[3]) for code, fields in data.items()}
canonical, compatible = {}, {}
for code, fields in data.items():
    if fields[5].startswith("<"):
        compatible[code] = [int(one, 16) for one in fields[5].split()[1:]]
    elif fields[5]:
        canonical[code] = [int(one, 16) for one in fields[5].split()]

excluded = set()
for first, last, (name, *_) in rows("DerivedNormalizationProps.txt"):
    if name == "Full_Composition_Exclusion":
        excluded.update(range(first, last + 1))
pairs = sorted((*sequence, code) for code, sequence in canonical.items() if code not in excluded)


def decompositions(name, mappings):
    keys, starts, lengths, characters = [], [], [], []
    for code, sequence in sorted(mappings.items()):
        keys.append(code)
        starts.append(len(characters))
        lengths.append(len(sequence))
        characters += sequence
    return [table(f"{name}_مفاتيح", keys), table(f"{name}_بدايات", starts),
            table(f"{name}_أطوال", lengths), table(f"{name}_محارف", characters)]


write(
    "src/tables.sn", LOOKUP,
    table("نطاقات_درجة_الدمج", ranges(classes), "// Canonical_Combining_Class; 0 outside every range.\n"),
    "// Decomposition_Mapping, one step: a sorted code point, and where its characters start and how many they are.",
    *decompositions("تفكيك_قانوني", canonical), *decompositions("تفكيك_توافقي", compatible),
    table("أزواج_التركيب", [one for pair in pairs for one in pair],
          "// The primary composites: the first character, the second one, the composite.\n"),
)
