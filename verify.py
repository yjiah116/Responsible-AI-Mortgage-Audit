"""Offline portfolio verification using Python 3.10+ and its standard library."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
EXPECTED = set("""
.gitattributes Dashboard.html Executive-Brief.pdf Model-Risk-Audit.pdf
Presentation.pdf Presentation.pptx README.md Research-Paper.pdf
docs/Architecture.svg docs/Evidence.md docs/Methods.md docs/Reproducibility.md
docs/gaps.svg docs/lenders.svg docs/ranking.svg docs/stress.svg
evidence/results.json verify.py
""".split())


def require(test, problem):
    if not test:
        raise ValueError(problem)


def verify():
    names = set()
    for root, dirs, files in os.walk(ROOT):
        if Path(root) == ROOT and ".git" in dirs:
            dirs.remove(".git")
        for subdir in dirs:
            path = Path(root, subdir)
            require(path.resolve() == path and path in (ROOT/"docs", ROOT/"evidence"),
                    "Unexpected directory or redirected path")
        names.update((Path(root, f).relative_to(ROOT)).as_posix() for f in files)
    require(names == EXPECTED | {"SHA256SUMS.txt"}, "Inventory mismatch. Check a clean copy.")
    for name in names:
        p = ROOT / name
        require(p.is_file() and p.resolve() == p and not p.is_symlink(), "Nonregular file")
    lines = (ROOT/"SHA256SUMS.txt").read_text(encoding="ascii").splitlines()
    expected = [hashlib.sha256((ROOT/n).read_bytes()).hexdigest()+"  "+n for n in sorted(EXPECTED)]
    require(lines == expected, "Digest mismatch. Check provenance and line endings.")
    d = json.loads((ROOT/"evidence/results.json").read_text(encoding="utf8"))
    html = (ROOT/"Dashboard.html").read_text(encoding="utf8")
    script, = re.findall(r"<script>(.*?)</script>", html, re.S)
    digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    require("script-src 'sha256-"+digest+"'" in html, "Dashboard policy mismatch")
    obj = re.search(r"^const d=(.*);$", script, re.M)
    require(obj and json.loads(obj.group(1)) == d, "Dashboard payload changed")
    require(d["training_n"] == 120122 and d["validation_n"] == d["positive"]+d["denied"] == 25740,
            "Study count mismatch")
    require(d["fit_attempts"] == 5*53+3+51+19+1 == 339 and d["H5"] == "untested",
            "Study boundary changed")
    rows, arms = d["performance"], d["mitigations"]
    require(len(rows) == 18 and len(arms) == 5, "Study entries missing")
    for row in rows + arms:
        n = row["n"]
        neg = round(n*row["denial_share"])
        pos = n-neg
        require(0 <= row["fp"] <= neg and 0 <= row["fn"] <= pos, "Error counts")
        ba = 1 - (row["fp"]/neg + row["fn"]/pos)/2
        require(abs(row["balanced"]-ba) < 1e-7, "Balanced accuracy mismatch")
    rule = d["majority"]
    require(abs(rule["accuracy"] - d["positive"]/d["validation_n"]) < 1e-8
            and rule["denial_recall"] == 0 and rule["balanced"] == .5
            and abs(rule["denial_ap"] - d["denied"]/d["validation_n"]) < 1e-8, "Majority rule")
    for r in d["grouped_selection"]:
        ranked = [r[f] for f in ("logistic", "forest", "boosted")]
        require(abs(max(ranked) - r["leader_se"] - r["floor"]) < 2e-8, "One-SE floor")
        expected = next(f for f, val in zip(["logistic_regression", "random_forest", "xgboost"], ranked)
                        if val >= r["floor"])
        require(expected == r["preference"], "Selection order")
    for r in d["calibration_A"]:
        require(abs(r["Black"] - r["White"] - r["gap"]) < .00011
                and r["lo"] < r["gap"] < r["hi"], "Calibration contrast")
    require(all(x["main_max_pp"] > 1 or x["joint_max_pp"] > 2 for x in arms),
            "Shared S03 decision")
    require(d["home"]["effective_by_volume"] == 4.14 and d["home"]["lenders"] == 123,
            "Concentration summary")
    a, b = rows[0], rows[4]
    require(round(b["ap"]-a["ap"], 4) == .3399, "Primary difference")
    require(round(rows[13]["ap"]-d["common_action13_B_forest_ap"], 5) == .00013, "E4 comparison")
    require(d["home"]["positive_decisions_A"] == d["home"]["positive_decisions_B"] == 0
            and d["home"]["historical_positive"] == 460, "Segment result")
    require(len(d["contrasts"]) == 18, "Contrast count")
    for group in {x["group"] for x in d["contrasts"]}:
        items = {x["measure"]: x for x in d["contrasts"] if x["group"] == group}
        for key in ("group_base", "ref_base"):
            require(items["selection"][key] == items["fnr"][key]+items["fpr"][key], "Group totals")
            require(min(x[key] for x in items.values()) >= 30, "Denominator floor")
    for x in d["synthetic"]:
        require(abs(x["share"]-x["changed"]/x["n"]) < 1e-7, "Stress rate")
    require(all(x["decision"] == "Rejected" for x in arms) and
            sum(x["benefit"] == "pass" for x in arms) == 4, "Disposition mismatch")
    require(arms[0]["fn"]-b["fn"] == 348-165 and
            (arms[4]["fp"]-b["fp"], b["fn"]-arms[4]["fn"]) == (25, 189), "Error trade-offs")
    with ZipFile(ROOT/"Presentation.pptx") as slides:
        require(sum(bool(re.fullmatch(r"ppt/slides/slide\d+\.xml", p)) for p in slides.namelist()) == 11,
                "Slide count")
    print("PASS. 18 checksums, dashboard, selected aggregate identities and 11 slides.")
    print("Development evidence only. 339 attempts. Five rejections. H5 untested.")


if __name__ == "__main__":
    verify()
