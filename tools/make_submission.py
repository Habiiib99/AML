"""Make the anonymous submission notebook from the working final notebook.

Run from the repository root:  .venv/Scripts/python.exe tools/make_submission.py

Only markdown and code comments change. No code logic changes and no cells are re-executed,
so all outputs (including the single test run) are exactly those of the working final notebook.
Run this script again whenever notebooks/AML_group14_final.ipynb changes.
"""
import copy
import json
import re

SOURCE = "notebooks/AML_group14_final.ipynb"
TARGET = "submission/AML_burglary_hotspots_amsterdam.ipynb"

INTRO = """# Predicting residential burglary hotspots in Amsterdam
Exam project, Applied Machine Learning (KAN-CINTO2401U), Copenhagen Business School, autumn 2026. Code notebook that accompanies the report.

**Use case:** on 1 October, predict which of Amsterdam's neighbourhoods (*buurten*) become residential burglary hotspots in the
coming dark season (October-March), so the municipality's prevention team can target prevention. The resource is measured in
**dwellings** (prevention costs per household).

This notebook contains only what the report uses and runs from top to bottom (Run All, about 5 minutes).

| Part | Content |
|---|---|
| A | Data: burglaries and dwellings, season table, target, features, time-based split |
| B | Models: baseline, 4 tuned models, comparison on the validation seasons |
| C | Final model on validation: selection by dwellings, fairness quotas (fitted on validation only) |
| D | The single test run (2023-2025): main and supporting metrics, expected value, error analysis, fairness, feature importance |
| Appendix | Supporting facts cited in the report (training and validation seasons only) |

**Data** (CBS revises its tables, so the code reads saved copies of the extracts):
- Registered residential burglaries per neighbourhood per month: Politie / CBS table **47022NED**
  ([OData feed](https://dataderden.cbs.nl/ODataFeed/OData/47022NED)), filter `SoortMisdrijf eq '1.1.1 '` and Amsterdam (`BU0363`), downloaded 6 November 2026.
- Dwellings, origin and income per neighbourhood: CBS *Kerncijfers wijken en buurten 2023*, table **85618NED**
  ([OData feed](https://opendata.cbs.nl/ODataFeed/odata/85618NED), [StatLine](https://opendata.cbs.nl/statline/#/CBS/nl/dataset/85618NED/table)).
- Appendix 2 also uses *Kerncijfers wijken en buurten 2025*, table **86165NED** ([OData feed](https://opendata.cbs.nl/ODataFeed/odata/86165NED)).

**Files the code expects** (paths relative to this notebook):
- reads `../data/raw/47022NED_burglary_monthly_amsterdam.csv.gz`, `../data/raw/85618NED_kwb2023_amsterdam.csv`, `../data/raw/86165NED_kwb2025_amsterdam.csv`
- reads `../data/processed/model_table.csv` once, in A7, only to check that the rebuilt table is identical to the saved copy
- writes `../data/processed/fairness_quotas_origin.csv` (part C, read again in part D) and `../figures/gain_curve_dwellings_test.png`

**Environment:** Python 3.14.7, pandas 3.1.1, numpy 2.5.5, scikit-learn 1.9.1, matplotlib 3.11.2, fairlearn 0.15.0.

**Reading guide:** labels in brackets such as (B03) mark where one of the project's modelling decisions B01-B12 is implemented;
the report explains each decision. L1-L10 refer to the course lectures."""

HOW_TO = """## How to run, data sources and outputs

**How to run.** The notebook uses relative paths. Put it in a subfolder next to a `data` folder:

```
project/
├── notebook/        <- this notebook
├── data/
│   ├── raw/         <- the three saved CBS extracts (below)
│   └── processed/   <- model_table.csv (used for one check in A7); the notebook also writes fairness_quotas_origin.csv here
└── figures/         <- created by the notebook (gain curve for the report)
```

Files that must be in `data/raw/`:
- `47022NED_burglary_monthly_amsterdam.csv.gz`: registered residential burglaries per neighbourhood per month, Amsterdam
- `85618NED_kwb2023_amsterdam.csv`: KWB 2023 (dwellings, origin, income, KWB features)
- `86165NED_kwb2025_amsterdam.csv`: KWB 2025 (only for the robustness check in Appendix 2)

Then choose Run All (about 5 minutes).

**Data sources.**
- Burglaries: Politie / CBS table 47022NED, [OData feed](https://dataderden.cbs.nl/ODataFeed/OData/47022NED), category `1.1.1` (residential burglary including attempts), Amsterdam (`BU0363`). The saved copy was downloaded on 6 November 2026.
- Neighbourhood figures: CBS *Kerncijfers wijken en buurten 2023*, table 85618NED, [OData feed](https://opendata.cbs.nl/ODataFeed/odata/85618NED). The saved copies of KWB 2023 and KWB 2025 (86165NED) were downloaded on 27 November 2026.

CBS revises its tables, so a new download can give slightly different numbers. The saved copies make the results repeatable.

**Outputs.** The notebook was run once from top to bottom with these files. The outputs shown below are from that run and are the results reported. It has not been re-run since."""

TEST_NOTE = ("The test results in this part come from the project's single, pre-approved test run (27 November 2026). "
             "No choice was changed after seeing them.")

# (cell start, old text, new text): exact replacements, each must be found exactly once
REPLACEMENTS = [
    ("burglary_monthly = pd.read_csv", "   # same name as in notebooks 01-02", "   # short name used below"),
    ("# Saved copy of KWB 2023", "# Saved copy of KWB 2023 (downloaded in notebook 01, step 5)", "# Saved copy of KWB 2023 (table 85618NED, Amsterdam)"),
    ("# Mean rate over the last 3 seasons", "# data was re-sorted and merged in step 5, so we group again", "# data was re-sorted and merged above, so we group again"),
    ("def season_split(season):", '"""Time-based split from CLAUDE.md section 3.1 (never random)."""', '"""Time-based split: train 2013-2020, validation 2021-2022, test 2023-2025 (never random)."""'),
    ("# Check: the rebuilt table is identical", "the saved model table used in notebooks 03-04", "the saved copy of the model table"),
    ("final_model_2013_2020 = Pipeline", "should be 0.273, as in notebook 03", "should be 0.273, as in part B4"),
    ("# Part D: The single test run (B12)", "This part repeats the approved test run from notebook 04 (commit `fd18727`) with exactly the same locked choices.",
     "This part is the project's single, pre-approved test run (27 November 2026), with exactly the same locked choices."),
    ("### 9.2 Main metric", " (read from the curve, as in notebook 03)", " (read from the curve, as in part B4)"),
    ("## Appendix 2. B01", 'Source: `notebooks/01_explore_data.ipynb`, step 4, "Facts for B01" (KWB tables 82339NED-85318NED).',
     "Calculated during the data exploration (KWB tables 82339NED-85318NED)."),
    ("## Appendix 2. B01", "the robustness check from notebook 01 step 5:", "a robustness check:"),
    ("kwb_2025 = pd.read_csv", "# saved copy (notebook 01)", "# saved copy (table 86165NED, Amsterdam)"),
]

APPENDIX_6 = """## Appendix 6. The national dataset (not used any more)
The first download (6 November 2026) covered **all of the Netherlands: 14,730 neighbourhoods x 177 months (January 2012 -
September 2026) = 2,607,210 rows**, with 0 missing values. Source: Politie / CBS table **47022NED**
([OData feed](https://dataderden.cbs.nl/ODataFeed/OData/47022NED)), filter `SoortMisdrijf eq '1.1.1 '` and `substringof('BU', WijkenEnBuurten)`.
After a conversation with the course instructor, the project was limited to Amsterdam. The Amsterdam file in
`data/raw/` is the Amsterdam part of that extract (517 neighbourhoods, 91,509 rows). The national file is not used."""

# Placeholder cells for the group's own notes (Danish), not part of the submission
DROP_STARTS = ["**Hvorfor sæson (oktober-marts)", "**Observationer (fakta):**"]

# Words that must not appear anywhere in the submission (names, internal files, Danish working notes)
FORBIDDEN = ["Habib", "Kenneth", "Lemar", "Blicher", "group 14", "group14", "CLAUDE", "Claude", "Coen", "notebook 0",
             "notebooks 0", "docs/", "PROJEKTLOG", "fd18727", "skriv med egne ord", "Udkast", "Rana", "Bibi", "Users",
             "æ", "ø", "å"]


def text(cell):
    return "".join(cell["source"])


def set_text(cell, new):
    cell["source"] = new.splitlines(keepends=True)


nb = json.load(open(SOURCE, encoding="utf-8"))
sub = copy.deepcopy(nb)
cells = sub["cells"]

# 1. New anonymous introduction
assert text(cells[0]).startswith("# AML group 14")
set_text(cells[0], INTRO)

cells.insert(0, {"cell_type": "markdown", "metadata": {}, "source": HOW_TO.splitlines(keepends=True)})

# 2. Exact replacements in markdown and code comments
for start, old, new in REPLACEMENTS:
    hits = [c for c in cells if text(c).startswith(start)]
    assert len(hits) == 1, (start, len(hits))
    assert text(hits[0]).count(old) == 1, (start, old)
    set_text(hits[0], text(hits[0]).replace(old, new))

hits = [c for c in cells if text(c).startswith("## Appendix 6. The national dataset")]
assert len(hits) == 1
set_text(hits[0], APPENDIX_6)

# 3. Part D headings 9.1-9.8 -> D1-D8
for c in cells:
    if c["cell_type"] == "markdown":
        set_text(c, re.sub(r"^### 9\.(\d) ", r"### D\1. ", text(c), flags=re.M))

# 4. Drop the Danish placeholder cells; keep the English note about the test run
kept = []
for c in cells:
    s = text(c)
    if c["cell_type"] == "markdown" and any(s.startswith(d) for d in DROP_STARTS):
        if "single test run" in s:
            kept.append({"cell_type": "markdown", "metadata": {}, "source": TEST_NOTE.splitlines(keepends=True)})
        continue
    kept.append(c)
sub["cells"] = kept

# 5. Remove run-time metadata (timestamps) from code cells; outputs stay as they are.
#    Every cell gets a simple unique id (required from nbformat 4.5)
for number, c in enumerate(sub["cells"], start=1):
    c["metadata"] = {}
    c["id"] = f"cell-{number:03d}"

# 6. Checks: no forbidden words, same code logic, same outputs
dump = json.dumps(sub, ensure_ascii=False)
found = [w for w in FORBIDDEN if w in dump]
assert not found, found


def strip_comments(source):
    return [re.sub(r"\s*#.*$|\"\"\".*\"\"\"", "", line).rstrip() for line in source.splitlines()]


old_code = [(strip_comments(text(c)), c.get("outputs")) for c in nb["cells"] if c["cell_type"] == "code"]
new_code = [(strip_comments(text(c)), c.get("outputs")) for c in sub["cells"] if c["cell_type"] == "code"]
assert old_code == new_code, "code or outputs changed"

json.dump(sub, open(TARGET, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(TARGET, "a", encoding="utf-8").write("\n")
print(f"{TARGET}: {len(sub['cells'])} cells ({len(nb['cells'])} in the working notebook), "
      f"{len(new_code)} code cells with identical code and outputs")
