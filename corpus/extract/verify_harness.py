#!/usr/bin/env python3
"""
verify_harness.py -- META12 re-verification harness.

Reads extract/verify_harness_claims.yaml, runs every claim in it against
the current binaries, and writes:

  extract/verify_harness_report.json  (full machine-readable record)
  extract/verify_harness_report.md    (human summary)

Exit codes:
  0  every claim PASS (or non-required-input INDETERMINATE)
  1  at least one claim FAIL (byte/hash/probe mismatch)
  2  harness-internal error (bad yaml, missing script, exception)
  3  only INDETERMINATE/STALE_INPUT claims, zero PASS

The harness is idempotent and stateless: running twice produces the same
verdict unless a binary or script changed on disk. See
META12_VERIFY_HARNESS.md for operator usage.
"""

from __future__ import annotations

import argparse
import collections
import datetime as _dt
import hashlib
import json
import math
import os
import re
import shlex
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError as exc:  # pragma: no cover
    sys.stderr.write(
        "[harness] PyYAML required. Install with 'python -m pip install pyyaml'.\n"
    )
    raise SystemExit(2) from exc


# --------------------------------------------------------------------------
# Layout
# --------------------------------------------------------------------------

HARNESS_PATH = Path(__file__).resolve()
EXTRACT_DIR = HARNESS_PATH.parent
EAC_ROOT = EXTRACT_DIR.parent
DEFAULT_YAML = EXTRACT_DIR / "verify_harness_claims.yaml"
DEFAULT_REPORT_JSON = EXTRACT_DIR / "verify_harness_report.json"
DEFAULT_REPORT_MD = EXTRACT_DIR / "verify_harness_report.md"


# --------------------------------------------------------------------------
# Status vocabulary
# --------------------------------------------------------------------------

PASS = "PASS"
FAIL = "FAIL"
STALE_INPUT = "STALE_INPUT"      # required binary missing or hash drifted
INDETERMINATE = "INDETERMINATE"  # cannot decide without live data
ERROR = "ERROR"                  # harness-internal error on this claim


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------


def sha256_of_file(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fp:
        while True:
            buf = fp.read(chunk)
            if not buf:
                break
            h.update(buf)
    return h.hexdigest()


def read_bytes(path: Path, offset: int, length: int) -> bytes:
    with path.open("rb") as fp:
        fp.seek(offset)
        return fp.read(length)


def shannon_entropy(data: bytes) -> float:
    if not data:
        return 0.0
    counts = collections.Counter(data)
    total = len(data)
    acc = 0.0
    for c in counts.values():
        p = c / total
        acc -= p * math.log2(p)
    return acc


def parse_int(v: Any) -> int:
    """Accept yaml ints and '0x..' strings alike."""
    if isinstance(v, int):
        return v
    if isinstance(v, str):
        s = v.strip()
        if s.startswith(("0x", "0X")):
            return int(s, 16)
        return int(s, 10)
    raise ValueError(f"cannot parse int from {v!r}")


def normalize_hex(h: str) -> bytes:
    return bytes.fromhex(h.replace(" ", "").replace("_", ""))


def resolve_output_path(output: str) -> Path:
    """Script `output` is relative to extract/; an absolute Windows path is
    accepted verbatim. 'stdout' is a sentinel, returned unresolved."""
    if output == "stdout":
        return Path("stdout")
    p = Path(output)
    if p.is_absolute():
        return p
    return (EXTRACT_DIR / output).resolve()


# --------------------------------------------------------------------------
# YAML loading
# --------------------------------------------------------------------------


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fp:
        data = yaml.safe_load(fp)
    if not isinstance(data, dict):
        raise ValueError(f"yaml root is not a mapping: {path}")
    if data.get("schema_version") != 1:
        raise ValueError(
            f"schema_version mismatch (got {data.get('schema_version')!r}; "
            "harness understands 1)"
        )
    if "binaries" not in data or "claims" not in data:
        raise ValueError("yaml missing 'binaries' or 'claims'")
    return data


# --------------------------------------------------------------------------
# Binary table verification
# --------------------------------------------------------------------------


def check_binaries(binaries: dict[str, dict]) -> dict[str, dict]:
    """Return {binary_name: {status, path, sha_expected, sha_actual, ...}}."""
    results: dict[str, dict] = {}
    for name, spec in binaries.items():
        path = Path(spec["path"])
        expected = str(spec["sha256"]).lower()
        entry: dict[str, Any] = {
            "path": str(path),
            "sha_expected": expected,
            "size_expected": spec.get("size"),
            "note": spec.get("note", ""),
        }
        if not path.exists():
            entry["status"] = STALE_INPUT
            entry["reason"] = "file not found on disk"
            entry["sha_actual"] = None
            results[name] = entry
            continue
        actual = sha256_of_file(path)
        entry["sha_actual"] = actual
        entry["size_actual"] = path.stat().st_size
        if actual != expected:
            entry["status"] = STALE_INPUT
            entry["reason"] = (
                f"sha256 drift (expected {expected[:16]}…, "
                f"actual {actual[:16]}…)"
            )
        else:
            entry["status"] = PASS
        results[name] = entry
    return results


# --------------------------------------------------------------------------
# Claim engines
# --------------------------------------------------------------------------


def run_hash_claim(claim: dict, bin_state: dict) -> dict:
    binary = claim["binary"]
    b = bin_state[binary]
    if b["status"] == STALE_INPUT and b["sha_actual"] is None:
        return {
            "status": STALE_INPUT,
            "detail": f"binary '{binary}' missing on disk ({b['path']})",
        }
    if b["sha_actual"] == b["sha_expected"]:
        return {
            "status": PASS,
            "detail": f"sha256={b['sha_actual']}",
        }
    return {
        "status": FAIL,
        "detail": (
            f"expected {b['sha_expected']} / actual {b['sha_actual']}"
        ),
    }


def run_byte_claim(claim: dict, bin_state: dict) -> dict:
    binary = claim["binary"]
    b = bin_state[binary]
    path = Path(b["path"])
    if not path.exists():
        return {
            "status": STALE_INPUT,
            "detail": f"binary '{binary}' missing on disk",
        }
    if b["status"] == STALE_INPUT:
        return {
            "status": STALE_INPUT,
            "detail": (
                f"binary '{binary}' sha drifted "
                f"(exp {b['sha_expected'][:16]}… / got {b['sha_actual'][:16]}…); "
                "offset probe deliberately skipped so a rebuilt image does "
                "not falsely fail here"
            ),
        }
    off = parse_int(claim["offset"])
    expected = normalize_hex(str(claim["expected_hex"]))
    actual = read_bytes(path, off, len(expected))
    if actual == expected:
        return {
            "status": PASS,
            "detail": f"foff=0x{off:x} bytes={actual.hex()}",
        }
    return {
        "status": FAIL,
        "detail": (
            f"foff=0x{off:x} expected={expected.hex()} "
            f"actual={actual.hex()}"
        ),
    }


def run_entropy_claim(claim: dict, bin_state: dict) -> dict:
    binary = claim["binary"]
    b = bin_state[binary]
    path = Path(b["path"])
    if not path.exists():
        return {
            "status": STALE_INPUT,
            "detail": f"binary '{binary}' missing on disk",
        }
    if b["status"] == STALE_INPUT:
        return {
            "status": STALE_INPUT,
            "detail": f"binary '{binary}' sha drifted; skipping entropy probe",
        }
    off = parse_int(claim["offset"])
    size = parse_int(claim["size"])
    mn = float(claim["min"])
    mx = float(claim["max"])
    blob = read_bytes(path, off, size)
    if len(blob) != size:
        return {
            "status": FAIL,
            "detail": (
                f"short read at foff=0x{off:x}: wanted {size} got {len(blob)}"
            ),
        }
    H = shannon_entropy(blob)
    inside = mn <= H <= mx
    return {
        "status": PASS if inside else FAIL,
        "detail": (
            f"foff=0x{off:x} size={size} H={H:.4f} "
            f"(window [{mn:.2f},{mx:.2f}])"
        ),
    }


def run_script_claim(
    claim: dict,
    bin_state: dict,
    *,
    execute: bool,
    python_exe: str,
    log_dir: Path,
) -> dict:
    required = claim.get("required_binaries", [])
    for name in required:
        b = bin_state.get(name)
        if b is None:
            return {
                "status": ERROR,
                "detail": f"claim refers to unknown binary '{name}'",
            }
        if b["status"] == STALE_INPUT:
            return {
                "status": STALE_INPUT,
                "detail": (
                    f"required binary '{name}' is STALE_INPUT "
                    f"({b.get('reason', 'unknown reason')}); "
                    "not running script"
                ),
            }

    script_rel = claim["script"]
    script_path = (EXTRACT_DIR / script_rel).resolve()
    if not script_path.exists():
        return {
            "status": ERROR,
            "detail": f"script not found: {script_path}",
        }

    probes = claim.get("probes", [])
    output_spec = claim.get("output", "stdout")
    output_path = resolve_output_path(output_spec)

    if not execute:
        return {
            "status": INDETERMINATE,
            "detail": (
                f"--no-run mode: script {script_rel} not executed; "
                "static-only claim verification skipped"
            ),
        }

    timeout = float(claim.get("timeout_s", 120))
    # Do not use -I: it implies -s and hides user-site packages (pefile).
    cmd = [python_exe, "-B", str(script_path)]
    args_extra = claim.get("args", [])
    if args_extra:
        cmd.extend(str(a) for a in args_extra)

    log_dir.mkdir(parents=True, exist_ok=True)
    stdout_log = log_dir / f"{claim['id']}.stdout.log"
    stderr_log = log_dir / f"{claim['id']}.stderr.log"

    started = time.time()
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(EXTRACT_DIR),
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        stdout_log.write_bytes(exc.stdout or b"")
        stderr_log.write_bytes(exc.stderr or b"")
        return {
            "status": FAIL,
            "detail": (
                f"script timed out after {timeout:.0f}s: "
                f"{shlex.join(cmd)}"
            ),
            "stdout_log": str(stdout_log),
            "stderr_log": str(stderr_log),
        }
    except OSError as exc:
        return {
            "status": ERROR,
            "detail": f"spawn failed: {exc!r}",
        }
    duration = time.time() - started

    stdout_log.write_bytes(proc.stdout)
    stderr_log.write_bytes(proc.stderr)

    if proc.returncode != 0:
        return {
            "status": FAIL,
            "detail": (
                f"script returned rc={proc.returncode} in {duration:.1f}s; "
                f"stderr tail: {proc.stderr[-200:]!r}"
            ),
            "returncode": proc.returncode,
            "duration_s": duration,
            "stdout_log": str(stdout_log),
            "stderr_log": str(stderr_log),
        }

    # Fetch the probe target
    if output_spec == "stdout":
        try:
            blob = proc.stdout.decode("utf-8", errors="replace")
        except Exception as exc:  # pragma: no cover
            return {
                "status": ERROR,
                "detail": f"could not decode stdout: {exc!r}",
            }
        target_desc = "<stdout>"
        output_size = len(proc.stdout)
    else:
        if not output_path.exists():
            return {
                "status": FAIL,
                "detail": (
                    f"script succeeded but declared output {output_path} "
                    "was not produced"
                ),
                "returncode": 0,
                "duration_s": duration,
                "stdout_log": str(stdout_log),
                "stderr_log": str(stderr_log),
            }
        try:
            blob = output_path.read_text(encoding="utf-8", errors="replace")
        except Exception as exc:  # pragma: no cover
            return {
                "status": ERROR,
                "detail": f"could not read output {output_path}: {exc!r}",
            }
        target_desc = str(output_path)
        output_size = output_path.stat().st_size

    # Run probes
    probe_results: list[dict] = []
    all_ok = True
    for pr in probes:
        kind = pr.get("kind")
        ok = True
        why = ""
        if kind == "substring":
            needle = str(pr["needle"])
            ok = needle in blob
            why = f"substring {needle!r}"
        elif kind == "regex":
            pattern = str(pr["pattern"])
            flags = int(pr.get("flags", 0))
            ok = re.search(pattern, blob, flags) is not None
            why = f"regex {pattern!r}"
        elif kind == "sha256_contains":
            prefix = str(pr["prefix"]).lower()
            ok = prefix in blob.lower()
            why = f"sha256 prefix {prefix[:16]}…"
        elif kind == "output_exists":
            ok = output_size > 0
            why = f"output size {output_size} > 0"
        elif kind == "min_size":
            want = int(pr["bytes"])
            ok = output_size >= want
            why = f"output size {output_size} >= {want}"
        else:
            ok = False
            why = f"unknown probe kind {kind!r}"
        probe_results.append({"probe": pr, "pass": ok, "why": why})
        all_ok = all_ok and ok

    return {
        "status": PASS if all_ok else FAIL,
        "detail": (
            f"script {script_rel} rc=0 in {duration:.1f}s -> "
            f"{target_desc} ({output_size} B); "
            f"{sum(1 for p in probe_results if p['pass'])}/"
            f"{len(probe_results)} probes passed"
        ),
        "returncode": proc.returncode,
        "duration_s": duration,
        "output_target": target_desc,
        "output_size": output_size,
        "stdout_log": str(stdout_log),
        "stderr_log": str(stderr_log),
        "probes": probe_results,
    }


def dispatch(claim: dict, bin_state: dict, opts: argparse.Namespace) -> dict:
    kind = claim.get("kind")
    try:
        if kind == "hash":
            r = run_hash_claim(claim, bin_state)
        elif kind == "byte":
            r = run_byte_claim(claim, bin_state)
        elif kind == "entropy":
            r = run_entropy_claim(claim, bin_state)
        elif kind == "script":
            r = run_script_claim(
                claim,
                bin_state,
                execute=opts.run,
                python_exe=opts.python,
                log_dir=opts.log_dir,
            )
        else:
            r = {"status": ERROR, "detail": f"unknown claim kind {kind!r}"}
    except Exception as exc:  # defense in depth; one bad claim != one dead harness
        r = {
            "status": ERROR,
            "detail": f"exception: {exc!r}",
            "traceback": traceback.format_exc(limit=5),
        }
    return r


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------


def exit_code_from_summary(counts: dict[str, int]) -> int:
    if counts.get(FAIL, 0) > 0:
        return 1
    if counts.get(ERROR, 0) > 0:
        return 2
    if counts.get(PASS, 0) == 0 and (
        counts.get(STALE_INPUT, 0) + counts.get(INDETERMINATE, 0)
    ) > 0:
        return 3
    return 0


def write_reports(
    report_json: Path,
    report_md: Path,
    *,
    yaml_path: Path,
    bin_state: dict,
    claim_rows: list[dict],
    counts: dict[str, int],
    started_at: str,
    ended_at: str,
    opts: argparse.Namespace,
) -> None:
    report_json.parent.mkdir(parents=True, exist_ok=True)
    doc = {
        "schema": "META12_verify_harness_report@1",
        "generator": str(HARNESS_PATH),
        "yaml": str(yaml_path),
        "started_at_utc": started_at,
        "ended_at_utc": ended_at,
        "run_mode": "execute" if opts.run else "no-run",
        "python_exe": opts.python,
        "binaries": bin_state,
        "claims": claim_rows,
        "counts": counts,
        "exit_code": exit_code_from_summary(counts),
    }
    with report_json.open("w", encoding="utf-8") as fp:
        json.dump(doc, fp, indent=2, sort_keys=True, default=str)

    # Markdown summary (short)
    lines: list[str] = []
    lines.append("# verify_harness report")
    lines.append("")
    lines.append(f"- Generator: `{HARNESS_PATH}`")
    lines.append(f"- YAML:      `{yaml_path}`")
    lines.append(f"- Started:   {started_at}")
    lines.append(f"- Ended:     {ended_at}")
    lines.append(f"- Run mode:  {'execute' if opts.run else 'no-run'}")
    lines.append(f"- Exit code: {doc['exit_code']}")
    lines.append("")

    lines.append("## Counts")
    lines.append("")
    lines.append("| status | count |")
    lines.append("|---|---:|")
    for k in (PASS, FAIL, STALE_INPUT, INDETERMINATE, ERROR):
        lines.append(f"| {k} | {counts.get(k, 0)} |")
    lines.append("")

    lines.append("## Binaries")
    lines.append("")
    lines.append("| name | status | size | sha256 (actual) |")
    lines.append("|---|---|---:|---|")
    for name, b in bin_state.items():
        sz = b.get("size_actual", "-")
        sha = (b.get("sha_actual") or "-")
        lines.append(f"| {name} | {b.get('status', '?')} | {sz} | `{sha}` |")
    lines.append("")

    lines.append("## Claims")
    lines.append("")
    lines.append("| id | gap | severity | kind | status | detail |")
    lines.append("|---|---|---|---|---|---|")
    for row in claim_rows:
        detail = row["result"].get("detail", "")
        detail = detail.replace("|", r"\|").replace("\n", " ")
        if len(detail) > 220:
            detail = detail[:217] + "..."
        lines.append(
            f"| `{row['id']}` | {row.get('gap', '-')} | "
            f"{row.get('severity', '-')} | {row.get('kind', '-')} | "
            f"{row['result'].get('status', '?')} | {detail} |"
        )

    report_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------


def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description=(
            "META12 re-verification harness. Reads a YAML claim index, "
            "verifies each claim against the current binaries (and "
            "optionally re-runs the producer scripts), writes a JSON + "
            "markdown report."
        )
    )
    p.add_argument(
        "--yaml",
        type=Path,
        default=DEFAULT_YAML,
        help=f"claim index (default: {DEFAULT_YAML})",
    )
    p.add_argument(
        "--report-json",
        type=Path,
        default=DEFAULT_REPORT_JSON,
        help=f"json report path (default: {DEFAULT_REPORT_JSON})",
    )
    p.add_argument(
        "--report-md",
        type=Path,
        default=DEFAULT_REPORT_MD,
        help=f"markdown report path (default: {DEFAULT_REPORT_MD})",
    )
    p.add_argument(
        "--log-dir",
        type=Path,
        default=EXTRACT_DIR / "verify_harness_logs",
        help="where to drop per-script stdout/stderr tails",
    )
    p.add_argument(
        "--python",
        default=sys.executable,
        help="python interpreter used to re-run scripts (default: self)",
    )
    runset = p.add_mutually_exclusive_group()
    runset.add_argument(
        "--run",
        dest="run",
        action="store_true",
        default=True,
        help="execute script claims (default)",
    )
    runset.add_argument(
        "--no-run",
        dest="run",
        action="store_false",
        help="skip script execution; byte/hash/entropy claims still run",
    )
    p.add_argument(
        "--only",
        action="append",
        default=[],
        help="only run claims whose id (or gap, or severity) matches",
    )
    p.add_argument(
        "--lint",
        action="store_true",
        help=(
            "load+validate the yaml, print claim inventory, and exit. "
            "Does not touch any binary or run any script."
        ),
    )
    return p.parse_args(argv)


def claim_matches(claim: dict, only: list[str]) -> bool:
    if not only:
        return True
    needles = {s.strip() for s in only}
    haystack = {
        str(claim.get("id", "")).strip(),
        str(claim.get("gap", "")).strip(),
        str(claim.get("severity", "")).strip(),
        str(claim.get("kind", "")).strip(),
    }
    return bool(haystack & needles)


def lint_only(data: dict) -> int:
    bins = data["binaries"]
    claims = data["claims"]
    print(f"[lint] binaries: {len(bins)}")
    for name, spec in bins.items():
        print(f"  - {name:10s} sha256={spec['sha256'][:16]}… path={spec['path']}")
    print(f"[lint] claims: {len(claims)}")
    seen_ids = set()
    bad = 0
    for i, c in enumerate(claims):
        cid = c.get("id") or f"<idx={i}>"
        if cid in seen_ids:
            print(f"  ! duplicate id: {cid}")
            bad += 1
        seen_ids.add(cid)
        kind = c.get("kind")
        if kind not in ("hash", "byte", "entropy", "script"):
            print(f"  ! {cid}: unknown kind {kind!r}")
            bad += 1
        if kind in ("hash", "byte", "entropy"):
            if c.get("binary") not in bins:
                print(f"  ! {cid}: unknown binary {c.get('binary')!r}")
                bad += 1
        if kind == "byte":
            for k in ("offset", "expected_hex"):
                if k not in c:
                    print(f"  ! {cid}: byte claim missing {k}")
                    bad += 1
        if kind == "entropy":
            for k in ("offset", "size", "min", "max"):
                if k not in c:
                    print(f"  ! {cid}: entropy claim missing {k}")
                    bad += 1
        if kind == "script":
            if "script" not in c:
                print(f"  ! {cid}: script claim missing 'script'")
                bad += 1
            else:
                sp = EXTRACT_DIR / c["script"]
                if not sp.exists():
                    print(f"  ! {cid}: script not on disk: {sp}")
                    bad += 1
        print(
            f"  - {cid:40s} kind={kind:7s} gap={c.get('gap', '-'):5s} "
            f"sev={c.get('severity', '-')}"
        )
    print(f"[lint] problems: {bad}")
    return 2 if bad else 0


def main(argv: list[str]) -> int:
    opts = parse_args(argv)
    try:
        data = load_yaml(opts.yaml)
    except Exception as exc:
        sys.stderr.write(f"[harness] yaml load failed: {exc!r}\n")
        return 2

    if opts.lint:
        return lint_only(data)

    started_at = _dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    started_wall = time.time()

    # 1) Binary identity
    bin_state = check_binaries(data["binaries"])
    stale_bins = [n for n, b in bin_state.items() if b["status"] != PASS]
    if stale_bins:
        sys.stderr.write(
            f"[harness] WARN: {len(stale_bins)} binary(s) drifted or missing: "
            f"{', '.join(stale_bins)}\n"
        )

    # 2) Claim iteration
    claim_rows: list[dict] = []
    counts: dict[str, int] = collections.Counter()
    for claim in data["claims"]:
        if not claim_matches(claim, opts.only):
            continue
        cid = claim.get("id", "<unnamed>")
        result = dispatch(claim, bin_state, opts)
        counts[result.get("status", ERROR)] += 1
        claim_rows.append(
            {
                "id": cid,
                "kind": claim.get("kind"),
                "gap": claim.get("gap"),
                "severity": claim.get("severity"),
                "summary": claim.get("summary"),
                "result": result,
            }
        )
        sys.stdout.write(
            f"[{result.get('status', '?'):14s}] "
            f"{cid:40s} ({claim.get('kind', '-')}): "
            f"{result.get('detail', '')[:120]}\n"
        )
        sys.stdout.flush()

    ended_at = _dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    ended_wall = time.time()

    write_reports(
        opts.report_json,
        opts.report_md,
        yaml_path=opts.yaml,
        bin_state=bin_state,
        claim_rows=claim_rows,
        counts=dict(counts),
        started_at=started_at,
        ended_at=ended_at,
        opts=opts,
    )

    rc = exit_code_from_summary(counts)
    sys.stderr.write(
        f"[harness] done in {ended_wall - started_wall:.1f}s "
        f"PASS={counts.get(PASS, 0)} FAIL={counts.get(FAIL, 0)} "
        f"STALE={counts.get(STALE_INPUT, 0)} "
        f"INDET={counts.get(INDETERMINATE, 0)} "
        f"ERR={counts.get(ERROR, 0)} rc={rc} "
        f"report={opts.report_md}\n"
    )
    return rc


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
