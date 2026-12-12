# Fact check: feature-designation-codes

Claims: description, README lede, "What stands out", chart.

```sh
python3 scripts/build.py
cat data/feature-classes.csv
grep -c '^MN' data/feature-codes.csv; grep '^MN' data/feature-codes.csv | cut -d, -f1,4
awk -F, 'NR>1 && $6=="no"' data/feature-codes.csv | cut -d, -f1,4
```

Cross-check against archive/iati-LocationType.json and archive/featureCodes_en.txt read directly.
