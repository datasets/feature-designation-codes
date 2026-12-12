"""Build data/ from the archived IATI and GeoNames copies of the NGA feature designation codes.

Run: python3 scripts/build.py
"""
import csv
import json
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")
A = os.path.join(ROOT, "archive")

classes = {c["code"]: c["name"] for c in json.load(open(os.path.join(A, "iati-LocationType-category.json")))["data"]}
iati = {(r["category"], r["code"]): r for r in json.load(open(os.path.join(A, "iati-LocationType.json")))["data"]}

geo = {}
for line in open(os.path.join(A, "featureCodes_en.txt"), encoding="utf-8"):
    key, name, desc = (line.rstrip("\n").split("\t") + ["", ""])[:3]
    if key == "null":  # GeoNames' placeholder for features with no code
        continue
    cls, code = key.split(".", 1)
    geo[(cls, code)] = (name.strip(), desc.strip())

rows = []
for key in sorted(set(iati) | set(geo), key=lambda k: (k[0], k[1])):
    cls, code = key
    assert cls in classes, key
    i, g = iati.get(key), geo.get(key)
    rows.append([
        code, cls, classes[cls],
        (i["name"] if i else g[0]).strip(),
        (i["description"] if i else g[1]).strip(),
        "yes" if i else "no",
        g[0] if g else "", g[1] if g else "",
    ])

with open(os.path.join(ROOT, "data", "feature-codes.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["code", "feature_class", "feature_class_name", "name", "description", "in_iati_list", "geonames_name", "geonames_description"])
    w.writerows(rows)

with open(os.path.join(ROOT, "data", "feature-classes.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["feature_class", "feature_class_name", "codes"])
    for cls, name in classes.items():
        w.writerow([cls, name, sum(1 for r in rows if r[1] == cls)])

print(len(rows), "codes;", sum(r[5] == "yes" for r in rows), "in IATI;", sum(bool(r[6]) for r in rows), "in GeoNames")
