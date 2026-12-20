#!/usr/bin/env python3
"""Build the project dashboard from the Markdown source files.

The Markdown files are the single source of truth. This script only reads them
and writes docs/planning/dashboard/index.html, served by GitHub Pages at /planning/dashboard/. Run it after any update:

    python3 tools/build_dashboard.py
"""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "tools" / "dashboard_template.html"
OUTPUT = ROOT / "docs" / "planning" / "dashboard" / "index.html"  # GitHub Pages: /planning/dashboard/

MODULES = [
    "00-project", "01-evidence", "02-student-readiness", "03-faculty-readiness",
    "04-assessment", "05-governance", "06-infrastructure", "07-ai-resources",
    "08-partnerships", "09-automation", "10-roadmap", "11-deliverables",
]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def strip_md(cell: str) -> str:
    cell = re.sub(r"\*\*(.+?)\*\*", r"\1", cell)
    cell = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cell)
    cell = cell.replace("`", "")
    return cell.strip()


def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [strip_md(c) for c in line.split("|")]


def tables(text: str) -> list[dict]:
    """Return every Markdown table with its anchor (if any) and header."""
    lines = text.splitlines()
    out, i, anchor = [], 0, None
    while i < len(lines):
        line = lines[i]
        m = re.match(r"\s*<!--\s*dashboard:([\w-]+)\s*-->", line)
        if m:
            anchor = m.group(1)
            i += 1
            continue
        if line.strip().startswith("|") and i + 1 < len(lines) and re.match(r"\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = split_row(line)
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = split_row(lines[i])
                cells += [""] * (len(header) - len(cells))
                rows.append(dict(zip(header, cells)))
                i += 1
            out.append({"anchor": anchor, "header": header, "rows": rows})
            anchor = None
            continue
        if line.strip():
            anchor = anchor if line.strip().startswith("<!--") else None
        i += 1
    return out


def anchored(rel: str, name: str) -> list[dict]:
    for t in tables(read(rel)):
        if t["anchor"] == name:
            return t["rows"]
    raise SystemExit(f"Missing table <!-- dashboard:{name} --> in {rel}")


def by_header(rel: str, first: str, contains: str | None = None) -> list[dict]:
    for t in tables(read(rel)):
        if t["header"] and t["header"][0] == first and (contains is None or contains in t["header"]):
            return t["rows"]
    raise SystemExit(f"Missing table starting '{first}' in {rel}")


def num(s: str) -> float:
    m = re.search(r"-?[\d,]*\.?\d+", s.replace("$", ""))
    return float(m.group(0).replace(",", "")) if m else 0.0


def module_status(mod: str) -> dict:
    text = read(f"{mod}/README.md")
    title = text.splitlines()[0].lstrip("# ").strip()
    m = re.search(r"\*\*Status:\*\*\s*(.+)", text)
    status = m.group(1).strip() if m else "—"
    low = status.lower()
    if low.startswith("evidence gathered"):
        stage = "Evidence gathered"
    elif "complete" in low or "approved" in low:
        stage = "Research done"
    elif low.startswith("not started"):
        stage = "Not started"
    else:
        stage = "In progress"
    return {"module": mod, "title": title, "status": status, "stage": stage}


def lit_verification() -> dict:
    text = read("01-evidence/literature/ai-learning-and-assessment.md")
    start = text.find("## 8. Reference list")
    end = text.find("## 9.", start)
    refs = text[start:end] if start >= 0 else ""
    counts = {}
    for key, pat in [("Full text", r"full text"), ("Abstract only", r"abstract only"), ("Landing page", r"landing page")]:
        counts[key] = len(re.findall(pat, refs, flags=re.I))
    return counts


def build() -> dict:
    plan = read("MASTER_PLAN.md")
    phases = by_header("MASTER_PLAN.md", "Phase")
    objectives = by_header("MASTER_PLAN.md", "ID", "Objective")
    stakeholders = by_header("MASTER_PLAN.md", "Stakeholder")
    decisions = by_header("DECISIONS.md", "ID", "Decision")
    assumptions = by_header("00-project/assumptions-register.md", "ID", "Assumption")
    for a in assumptions:
        st = a.get("Status", "")
        a["state"] = "Resolved" if st.lower().startswith("resolved") else "Open"
    register = by_header("01-evidence/research-register.md", "ID", "Source")

    pipeline_file = "07-ai-resources/application-pipeline.md"
    data = {
        "generated": date.today().isoformat(),
        "updated": (re.search(r"Last updated: ([\d-]+)", plan) or [None, ""])[1],
        "phases": phases,
        "objectives": objectives,
        "stakeholders": stakeholders,
        "modules": [module_status(m) for m in MODULES],
        "decisions": decisions,
        "assumptions": assumptions,
        "register": register,
        "builds": [
            {"label": r["Build"], "us": [num(r["US low (USD)"]), num(r["US high (USD)"])],
             "landed": [num(r["Landed low (USD)"]), num(r["Landed high (USD)"])]}
            for r in anchored("06-infrastructure/compute-recommendation.md", "builds")
        ],
        "recurring": [
            {"label": r["Item"], "low": num(r["Low (USD)"]), "high": num(r["High (USD)"])}
            for r in anchored("06-infrastructure/compute-recommendation.md", "recurring")
        ],
        "gpuPrices": [
            {"provider": r["Provider"], "gpu": r["GPU class"], "value": num(r["USD per hour"])}
            for r in anchored("06-infrastructure/compute-recommendation.md", "gpu-prices")
        ],
        "breakeven": [
            {"label": r["Scenario"], "value": num(r["GPU-hours per year to break even"])}
            for r in anchored("06-infrastructure/compute-recommendation.md", "breakeven")
        ],
        "vram": [
            {"label": r["Workload"], "min": num(r["Minimum GB"]), "comfortable": num(r["Comfortable GB"])}
            for r in anchored("06-infrastructure/compute-recommendation.md", "vram")
        ],
        "gpuCapacity": [
            {"label": r["GPU"], "value": num(r["VRAM GB"])}
            for r in anchored("06-infrastructure/compute-recommendation.md", "gpu-capacity")
        ],
        "apiCost": [
            {"tier": r["Tier"], "model": r["Model (price in / out)"],
             "light": num(r["5M"]), "typical": num(r["12M"]), "heavy": num(r["20M"])}
            for r in anchored("07-ai-resources/llm-api-options.md", "api-cost")
        ],
        "litFigures": [
            {"study": r["Study"], "measure": r["Measure"], "group": r["Group"],
             "value": num(r["Value"]), "unit": r["Unit"]}
            for r in anchored("01-evidence/literature/ai-learning-and-assessment.md", "lit-figures")
        ],
        "litVerification": lit_verification(),
        "practices": by_header("01-evidence/literature/ai-learning-and-assessment.md", "Institution"),
        "prerequisites": by_header(pipeline_file, "#", "Prerequisite"),
        "applications": by_header(pipeline_file, "Priority", "Program"),
        "ruledOut": by_header(pipeline_file, "Program", "Reason"),
        "programs": by_header("07-ai-resources/academic-programs.md", "Program", "Nepal eligible?"),
        "partners": by_header("08-partnerships/partner-candidates.md", "Partner", "Category"),
    }
    return data


def main() -> None:
    data = build()
    html = TEMPLATE.read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = html.replace("/*__DATA__*/null", payload)
    OUTPUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)} "
          f"({len(data['decisions'])} decisions, {len(data['assumptions'])} assumptions, "
          f"{len(data['register'])} sources, {len(data['programs'])} programs, {len(data['partners'])} partners)")


if __name__ == "__main__":
    main()
