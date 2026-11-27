#!/usr/bin/env python3
"""Create/sync GitHub Milestones (Phases 0-4) and Projects v2 for AmazeContinuityProjects/Cashew."""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

OWNER = "AmazeContinuityProjects"
REPO_NAME = "Cashew"
REPO = f"{OWNER}/{REPO_NAME}"
PROJECT_TITLE = "Cashew Clean-Room Roadmap"

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "plan-docs" / "github-issues.md"

PHASES = [
    ("phase-0", "Phase 0", "Phase 0: Unblock Build & Critical Correctness", "Tier 0 correctness fixes, baseline compile recovery, and Windows boot guards."),
    ("phase-1", "Phase 1", "Phase 1: Quick Wins & Desktop Ergonomics", "Low-risk v6.0-v6.7 polish, quick settings, search operators, and Windows runner ergonomics."),
    ("phase-2", "Phase 2", "Phase 2: Medium Features & Schema Migrations", "Drift schema migrations, Balance Transfer, Pin Transactions, Icon Packs, Tags, and v6.7.2 assets."),
    ("phase-3", "Phase 3", "Phase 3: Large Features, Performance & Architecture", "Calendar page, hierarchical budgets, Tier 1/2 memory & UI lag fixes, CSV/sync upgrades."),
    ("phase-4", "Phase 4", "Phase 4: Platform-Scoped & Blocked Items", "Android-only widgets/UI and externally blocked Cashew Intelligence items."),
]


def run_gh(args: list[str], retries: int = 6, allow_fail: bool = False) -> tuple[int, str, str]:
    """Run gh CLI with exponential backoff on rate limits or transient 5xx errors."""
    delay = 2.0
    for attempt in range(retries):
        proc = subprocess.run(
            ["gh", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        out = proc.stdout.strip()
        err = proc.stderr.strip()
        if proc.returncode == 0:
            return 0, out, err
        combined = f"{err}\n{out}".lower()
        if any(k in combined for k in ("rate limit", "403", "429", "502", "503", "timeout")):
            if attempt < retries - 1:
                time.sleep(delay)
                delay *= 2
                continue
        if allow_fail:
            return proc.returncode, out, err
        raise RuntimeError(f"gh {' '.join(args)} failed (code {proc.returncode}): {err or out}")
    raise RuntimeError("Unreachable")


def ensure_milestones() -> dict[str, dict]:
    _, raw, _ = run_gh(["api", f"repos/{REPO}/milestones?state=all&per_page=100"])
    existing = {m["title"]: m for m in (json.loads(raw) if raw else [])}
    result: dict[str, dict] = {}
    for label, phase_short, title, desc in PHASES:
        if title in existing:
            m = existing[title]
            print(f"[MILESTONE SKIP] #{m['number']}: {title}", flush=True)
        else:
            _, created_raw, _ = run_gh([
                "api", "-X", "POST", f"repos/{REPO}/milestones",
                "-f", f"title={title}",
                "-f", "state=open",
                "-f", f"description={desc}",
            ])
            m = json.loads(created_raw)
            print(f"[MILESTONE CREATE] #{m['number']}: {title}", flush=True)
            time.sleep(0.3)
        result[label] = {
            "number": m["number"],
            "title": m["title"],
            "url": m["html_url"],
            "state": m["state"],
            "phase_short": phase_short,
        }
    return result


def fetch_all_issues() -> list[dict]:
    _, raw, _ = run_gh([
        "issue", "list", "-R", REPO,
        "--state", "all", "--limit", "500",
        "--json", "number,title,url,state,labels,milestone",
    ])
    return sorted(json.loads(raw) if raw else [], key=lambda x: x["number"])


def issue_phase_label(issue: dict) -> str:
    label_names = {lbl["name"] for lbl in issue.get("labels", [])}
    for label, *_ in PHASES:
        if label in label_names:
            return label
    return "phase-1"


def sync_issue_milestones(issues: list[dict], milestones: dict[str, dict]) -> int:
    updated = 0
    for iss in issues:
        plabel = issue_phase_label(iss)
        target = milestones[plabel]
        cur_ms = iss.get("milestone")
        if cur_ms and cur_ms.get("title") == target["title"]:
            continue
        run_gh([
            "api", "-X", "PATCH", f"repos/{REPO}/issues/{iss['number']}",
            "-F", f"milestone={target['number']}",
        ])
        updated += 1
        print(f"[MILESTONE ASSIGN] #{iss['number']} -> {target['phase_short']}", flush=True)
        time.sleep(0.2)
    return updated


def ensure_project() -> dict:
    _, raw, _ = run_gh(["project", "list", "--owner", OWNER, "--limit", "50", "--format", "json"])
    data = json.loads(raw) if raw else {}
    for p in data.get("projects", []):
        if p.get("title") == PROJECT_TITLE:
            print(f"[PROJECT FOUND] #{p['number']}: {p['url']}", flush=True)
            proj = p
            break
    else:
        _, created_raw, _ = run_gh([
            "project", "create", "--owner", OWNER, "--title", PROJECT_TITLE, "--format", "json"
        ])
        proj = json.loads(created_raw)
        print(f"[PROJECT CREATE] #{proj['number']}: {proj['url']}", flush=True)
        time.sleep(0.5)

    # Link repo (idempotent; ignore error if already linked)
    rc, _, err = run_gh([
        "project", "link", str(proj["number"]), "--owner", OWNER, "--repo", REPO
    ], allow_fail=True)
    if rc == 0:
        print(f"[PROJECT LINK] Linked {REPO} to project #{proj['number']}", flush=True)
    else:
        print(f"[PROJECT LINK] Note: {err or 'already linked'}", flush=True)
    return proj


def ensure_project_fields(proj_num: int) -> tuple[dict, dict]:
    def get_fields() -> list[dict]:
        _, raw, _ = run_gh([
            "project", "field-list", str(proj_num), "--owner", OWNER, "--limit", "50", "--format", "json"
        ])
        return json.loads(raw).get("fields", []) if raw else []

    fields = get_fields()
    phase_field = next((f for f in fields if f.get("name") == "Phase"), None)
    if phase_field is None:
        options_csv = ",".join(p[1] for p in PHASES)
        run_gh([
            "project", "field-create", str(proj_num), "--owner", OWNER,
            "--name", "Phase", "--data-type", "SINGLE_SELECT",
            "--single-select-options", options_csv,
            "--format", "json",
        ])
        print("[FIELD CREATE] Created 'Phase' single-select field", flush=True)
        time.sleep(0.5)
        fields = get_fields()
        phase_field = next((f for f in fields if f.get("name") == "Phase"), None)

    status_field = next((f for f in fields if f.get("name") == "Status"), None)
    if not phase_field or not status_field:
        raise RuntimeError("Missing required Phase or Status field on project")
    return phase_field, status_field


def fetch_project_items(proj_num: int) -> dict[str, dict]:
    _, raw, _ = run_gh([
        "project", "item-list", str(proj_num), "--owner", OWNER, "--limit", "500", "--format", "json"
    ])
    items = json.loads(raw).get("items", []) if raw else []
    by_url: dict[str, dict] = {}
    for it in items:
        url = (it.get("content") or {}).get("url")
        if url:
            by_url[url] = it
    return by_url


def sync_project_items(
    proj: dict,
    issues: list[dict],
    milestones: dict[str, dict],
    phase_field: dict,
    status_field: dict,
) -> tuple[int, int]:
    proj_id = proj["id"]
    proj_num = proj["number"]
    existing_items = fetch_project_items(proj_num)

    phase_opts = {o["name"]: o["id"] for o in phase_field.get("options", [])}
    status_opts = {o["name"]: o["id"] for o in status_field.get("options", [])}
    todo_opt_id = status_opts.get("Todo")
    done_opt_id = status_opts.get("Done")

    added = 0
    edited = 0

    for iss in issues:
        url = iss["url"]
        plabel = issue_phase_label(iss)
        target_phase = milestones[plabel]["phase_short"]
        target_status = "Done" if iss["state"] == "CLOSED" else "Todo"

        item = existing_items.get(url)
        if item is None:
            _, add_raw, _ = run_gh([
                "project", "item-add", str(proj_num), "--owner", OWNER,
                "--url", url, "--format", "json",
            ])
            item = json.loads(add_raw)
            added += 1
            print(f"[PROJECT ADD] #{iss['number']} -> item {item['id']}", flush=True)
            time.sleep(0.2)

        item_id = item["id"]
        cur_phase = item.get("phase")
        if cur_phase != target_phase and target_phase in phase_opts:
            run_gh([
                "project", "item-edit",
                "--project-id", proj_id,
                "--id", item_id,
                "--field-id", phase_field["id"],
                "--single-select-option-id", phase_opts[target_phase],
            ])
            edited += 1
            time.sleep(0.15)

        target_status_id = done_opt_id if target_status == "Done" else todo_opt_id
        cur_status = item.get("status")
        if cur_status != target_status and target_status_id:
            run_gh([
                "project", "item-edit",
                "--project-id", proj_id,
                "--id", item_id,
                "--field-id", status_field["id"],
                "--single-select-option-id", target_status_id,
            ])
            edited += 1
            time.sleep(0.15)

    return added, edited


def write_index(issues: list[dict], milestones: dict[str, dict], proj: dict) -> None:
    open_count = sum(1 for x in issues if x["state"] == "OPEN")
    closed_count = sum(1 for x in issues if x["state"] == "CLOSED")

    # Compute per-milestone counts
    ms_counts: dict[str, list[int]] = {m["title"]: [0, 0] for m in milestones.values()}
    for iss in issues:
        ms = (iss.get("milestone") or {}).get("title")
        if ms in ms_counts:
            if iss["state"] == "OPEN":
                ms_counts[ms][0] += 1
            else:
                ms_counts[ms][1] += 1

    lines = [
        "# Cashew GitHub Issues Tracking Index",
        "",
        f"**Repository:** `{REPO}`  ",
        f"**GitHub Project:** [{proj['title']}]({proj['url']})  ",
        f"**Total Issues:** {len(issues)} (**Open:** {open_count}, **Closed:** {closed_count})",
        "",
        "## Milestones (Phases 0–4)",
        "",
        "| Milestone | Open | Closed | Total | URL |",
        "|---|---:|---:|---:|---|",
    ]
    for label, *_ in PHASES:
        m = milestones[label]
        o, c = ms_counts[m["title"]]
        lines.append(f"| {m['title']} | {o} | {c} | {o + c} | [{m['url']}]({m['url']}) |")

    lines.extend([
        "",
        "## All Issues",
        "",
        "| # | State | Milestone | Title | Labels | URL |",
        "|---:|:---:|---|---|---|---|",
    ])
    for item in issues:
        num = item["number"]
        state = item["state"]
        ms_title = (item.get("milestone") or {}).get("title", "—")
        ms_short = ms_title.split(":")[0] if ":" in ms_title else ms_title
        title = item["title"].replace("|", "\\|")
        labels = ", ".join(f"`{lbl['name']}`" for lbl in item.get("labels", []))
        url = item["url"]
        lines.append(f"| #{num} | {state} | {ms_short} | {title} | {labels} | [{url}]({url}) |")
    lines.append("")
    INDEX_PATH.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    milestones = ensure_milestones()
    issues = fetch_all_issues()
    ms_updated = sync_issue_milestones(issues, milestones)

    # Refresh issues after milestone assignment
    if ms_updated > 0:
        issues = fetch_all_issues()

    proj = ensure_project()
    phase_field, status_field = ensure_project_fields(proj["number"])
    added, edited = sync_project_items(proj, issues, milestones, phase_field, status_field)

    write_index(issues, milestones, proj)
    print(
        f"DONE: milestones_updated={ms_updated}, project_added={added}, "
        f"project_fields_edited={edited}, total_issues={len(issues)}, project_url={proj['url']}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
