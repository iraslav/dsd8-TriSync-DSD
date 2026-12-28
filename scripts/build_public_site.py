#!/usr/bin/env python3
"""Build the allowlisted, static TriSync DSD-8 public engineering site.

The builder uses only the Python standard library. It copies an explicit set of
documentation, evidence, media and source files into build/public-site/,
generates the single-page site plus its browser edition of the engineering
report, and validates every local link before finishing.
"""
from __future__ import annotations

import html
import json
import re
import shutil
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "public-site"
SITE = ROOT / "site"
SITE_EDITION = "28 December 2026"
VIDEO_URL = "https://youtu.be/VkzEDX9iVrg"


def read_text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def load_json(rel: str):
    return json.loads(read_text(rel))


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def copy_file(src_rel: str, dst_rel: str) -> None:
    src = ROOT / src_rel
    if not src.is_file():
        raise SystemExit(f"Allowlist source missing: {src_rel}")
    dst = OUT / dst_rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def copy_tree(src_rel: str, dst_rel: str) -> None:
    src = ROOT / src_rel
    if not src.is_dir():
        raise SystemExit(f"Allowlist directory missing: {src_rel}")
    for path in sorted(src.rglob("*")):
        if path.is_file():
            rel = path.relative_to(src).as_posix()
            copy_file(f"{src_rel}/{rel}", f"{dst_rel}/{rel}")


def copy_matching(src_rel: str, dst_rel: str, patterns: tuple[str, ...]) -> None:
    folder = ROOT / src_rel
    if not folder.is_dir():
        raise SystemExit(f"Allowlist directory missing: {src_rel}")
    for path in sorted(folder.iterdir()):
        if path.is_file() and any(path.match(pattern) for pattern in patterns):
            copy_file(f"{src_rel}/{path.name}", f"{dst_rel}/{path.name}")


def asset_path(path: str) -> str:
    return "assets/" + path.removeprefix("docs/assets/")


def copy_allowlist() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    # Media, evidence and reports are explicit directory/file allowlists.
    copy_tree("docs/assets/engineering", "assets/engineering")
    copy_tree("docs/assets/fsm", "assets/fsm")
    copy_tree("docs/assets/results", "assets/results")
    copy_tree("docs/assets/schematics", "assets/schematics")
    copy_tree("docs/assets/screenshots", "assets/screenshots")
    copy_tree("docs/assets/synthesis", "assets/synthesis")
    copy_tree("docs/assets/presentation", "assets/presentation")
    copy_file("docs/assets/engineering.css", "assets/engineering.css")
    copy_tree("docs/evidence", "evidence")
    copy_matching("docs/reports", "reports", ("*.pdf", "*.json"))

    copy_file("site/favicon.svg", "assets/favicon.svg")
    copy_file("dashboard/assets/replay.json", "data/replay.json")
    copy_matching("dashboard/screenshots", "assets/browser", ("*.png", "*.json"))

    # Human-readable documents and editable report sources.
    copy_matching("docs", "documents", ("*.md",))
    copy_tree("docs/viva", "documents/viva")
    copy_file("README.md", "documents/README.md")
    copy_file("dashboard/README.md", "documents/DASHBOARD_README.md")
    copy_file("final.md", "documents/final.md")
    copy_file("TESTING_REPORT.md", "documents/TESTING_REPORT.md")
    copy_file("DSD8-Processor-Project-Specification.pdf", "documents/DSD8-Processor-Project-Specification.pdf")
    copy_file("DSD-8 Processor Project Kickoff.pdf", "documents/DSD-8 Processor Project Kickoff.pdf")
    copy_matching("doc", "source/doc", ("*.md",))
    copy_tree("fpga/basys3", "fpga/basys3")

    # Source code needed by public source links and local study.
    copy_matching("rtl", "source/rtl", ("*.v",))
    copy_matching("tb", "source/tb", ("*.v", "*.vh", "*.hex", "README.md"))
    copy_matching("sim", "source/sim", ("*.asm", "*.hex", "*.v"))
    copy_matching("tools", "source/tools", ("dsd8asm.py", "dsd8sim.py"))

    (OUT / ".nojekyll").write_text("", encoding="utf-8")


def rewrite_report() -> None:
    text = read_text("docs/engineering.html")
    text = text.replace('<a class="brand" href="engineering.html">', '<a class="brand" href="index.html">')
    text = text.replace('href="engineering.html"', 'href="report.html"')
    text = text.replace('href="review.html"', 'href="index.html#verification"')
    text = text.replace('href="modules.html"', 'href="index.html#architecture"')
    text = re.sub(r'href="\.\./dashboard/analysis\.html(?:#[^"]*)?"', 'href="index.html#verification"', text)
    text = re.sub(r'href="\.\./dashboard/guide\.html(?:#[^"]*)?"', 'href="index.html#architecture"', text)
    text = re.sub(r'href="\.\./dashboard/index\.html(?:#[^"]*)?"', 'href="index.html#replay"', text)
    text = text.replace('href="../dashboard/README.md"', 'href="documents/DASHBOARD_README.md"')
    text = re.sub(r'(href|src)="\.\./dashboard/screenshots/', r'\1="assets/browser/', text)
    text = text.replace('href="../doc/', 'href="source/doc/')
    text = text.replace('href="../rtl/', 'href="source/rtl/')
    text = text.replace('href="../tb/', 'href="source/tb/')
    text = text.replace('href="../sim/', 'href="source/sim/')
    text = text.replace('href="../README.md"', 'href="documents/README.md"')
    text = text.replace(
        'href="../DSD8-Processor-Project-Specification.pdf"',
        'href="documents/DSD8-Processor-Project-Specification.pdf"',
    )
    text = text.replace(
        'href="../DSD-8%20Processor%20Project%20Kickoff.pdf"',
        'href="documents/DSD-8%20Processor%20Project%20Kickoff.pdf"',
    )
    text = text.replace('href="viva/', 'href="documents/viva/')
    text = re.sub(
        r'href="([A-Za-z0-9_.\-]+\.md)(#[^"]*)?"',
        lambda m: f'href="documents/{m.group(1)}{m.group(2) or ""}"',
        text,
    )
    if 'rel="icon"' not in text:
        text = text.replace(
            "</head>",
            '  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n</head>',
            1,
        )
    (OUT / "report.html").write_text(text, encoding="utf-8")


def build_gallery() -> str:
    manifest = load_json("docs/assets/screenshots/manifest.json")
    cards = []
    for feature, entry in manifest["waveforms"].items():
        view = entry.get("view", {})
        shot = entry.get("screenshot", {})
        full = asset_path(shot.get("file", ""))
        detail = asset_path(shot.get("detail_file") or shot.get("file", ""))
        svg = asset_path(entry.get("svg", ""))
        title = view.get("title") or feature
        capture = view.get("capture", "")
        cards.append(
            f'''<figure class="shot-card">
<a href="{esc(full)}" aria-label="Open full-size GTKWave view: {esc(title)}"><img loading="lazy" decoding="async" src="{esc(detail)}" alt="{esc(title)} — GTKWave RTL capture"></a>
<figcaption><span class="shot-tag">{esc(feature)}</span><strong>{esc(title)}</strong>
<span class="small">capture <code>{esc(capture)}</code> · <a href="{esc(svg)}">VCD-derived SVG</a> · <a href="{esc(full)}">full PNG</a></span></figcaption>
</figure>'''
        )
    return "\n".join(cards)


def build_fsm_gallery() -> str:
    titles = {
        "cpu-controller.svg": "CPU controller — FETCH → EXECUTE → WRITEBACK",
        "event-timers.svg": "Event timers — count, compare and W1C",
        "moore-mealy.svg": "Moore / Mealy timing distinction",
        "pwm-deadtime.svg": "PWM dead-time interlock — pending → blank → active",
        "pwm-phase.svg": "PWM phase — period and duty comparison",
        "slow-echo.svg": "Delayed I/O handshake — pre-acknowledge wait",
        "uart-rx.svg": "UART receiver — start, sample, stop",
        "uart-tx.svg": "UART transmitter — load, shift, done",
    }
    cards = []
    for name, title in titles.items():
        cards.append(
            f'''<figure class="fsm-card">
<a href="assets/fsm/{esc(name)}"><img loading="lazy" decoding="async" src="assets/fsm/{esc(name)}" alt="{esc(title)}"></a>
<figcaption>{esc(title)}</figcaption>
</figure>'''
        )
    return "\n".join(cards)


def build_schematics_gallery() -> str:
    titles = {
        "dsd8_cpu.svg": "dsd8_cpu — actual generic netlist hierarchy",
        "dsd8_interrupt_top.svg": "dsd8_interrupt_top — extended wrapper",
        "dsd8_uart_top.svg": "dsd8_uart_top — serial wrapper",
        "pwm_controller.svg": "pwm_controller — two PWM channels",
        "pwm_channel.svg": "pwm_channel — phase and dead-time channel",
        "interrupt_controller.svg": "interrupt_controller — polled event timers",
        "io_bus.svg": "io_bus — port decode and ready",
        "uart.svg": "uart — 8N1 transmitter/receiver",
        "register_file.svg": "register_file — eight writable bytes",
        "alu.svg": "alu — arithmetic and logic unit",
    }
    cards = []
    for name, title in titles.items():
        src = f"assets/schematics/{name}"
        if not (OUT / src).is_file():
            continue
        cards.append(
            f'''<figure class="schematic-card">
<a href="{esc(src)}"><img loading="lazy" decoding="async" src="{esc(src)}" alt="{esc(title)}"></a>
<figcaption>{esc(title)}</figcaption>
</figure>'''
        )
    return "\n".join(cards)


def build_tables() -> dict[str, str]:
    measurements = load_json("docs/evidence/final-session/measurements.json")
    verification = load_json("docs/evidence/final-session/verification.json")
    synthesis = load_json("docs/evidence/synthesis/summary.json")

    perf_order = ["interrupt_smoke", "walkthrough", "multiply", "popcount", "bubblesort", "tests/T34"]
    perf_rows = []
    for key in perf_order:
        row = measurements["performance"][key]
        perf_rows.append(
            "<tr>"
            f"<td><code>{esc(key)}</code></td>"
            f'<td class="num">{row["retired"]}</td>'
            f'<td class="num">{row["execution"]}</td>'
            f'<td class="num">{row["stalls"]}</td>'
            f'<td class="num">{row["cpi"]:.3f}</td>'
            f'<td class="num">0x{str(row["leds"]).upper().zfill(2)}</td>'
            "</tr>"
        )

    sweep_rows = []
    for case in measurements["pwm_sweep"]["cases"]:
        sweep_rows.append(
            "<tr>"
            f'<td class="num">{case["duty"]}</td>'
            f'<td class="num">{case["high"]}</td>'
            f'<td class="num">{case["low"]}</td>'
            f'<td class="num">{case["both_off"]}</td>'
            f'<td class="num">{case["duty_percent"]:.2f}%</td>'
            "</tr>"
        )

    synth_order = [
        "dsd8_cpu",
        "dsd8_interrupt_top",
        "dsd8_uart_top",
        "interrupt_controller",
        "io_bus",
        "pwm_controller",
        "uart",
    ]
    synth_rows = []
    for key in synth_order:
        counts = synthesis["tops"][key]["counts"]
        synth_rows.append(
            "<tr>"
            f"<td><code>{esc(key)}</code></td>"
            f'<td class="num">{counts["total_cells"]:,}</td>'
            f'<td class="num">{counts["flip_flop_bits"]:,}</td>'
            f'<td class="num">{counts["latch_cells"]}</td>'
            "</tr>"
        )

    command_rows = []
    for command in verification["commands"]:
        status = "PASS" if command["returncode"] == 0 else "FAIL"
        log = command["log"].removeprefix("docs/")
        command_rows.append(
            "<tr>"
            f"<td><code>{esc(command['command'])}</code></td>"
            f'<td><span class="status-pill {"ok" if status == "PASS" else "bad"}">{status}</span></td>'
            f'<td><a href="{esc(log)}">log</a></td>'
            "</tr>"
        )

    return {
        "PERF_ROWS": "\n".join(perf_rows),
        "SWEEP_ROWS": "\n".join(sweep_rows),
        "SYNTH_ROWS": "\n".join(synth_rows),
        "COMMAND_ROWS": "\n".join(command_rows),
        "SYNTH_TOOL": synthesis["tool"],
        "SYNTH_FLOW": synthesis["flow"],
        "VERIFY_CAPTURED": verification["captured_utc"],
        "VERIFY_CAPTURED_DATE": verification["captured_utc"][:10],
        "VERIFY_REVISION_SHORT": verification["revision"][:7],
        "GATE_COUNT": str(len(synthesis["gate_tests"])),
    }


def write_site() -> None:
    replay = load_json("dashboard/assets/replay.json")
    verification = load_json("docs/evidence/final-session/verification.json")
    template = (SITE / "index.html").read_text(encoding="utf-8")
    replacements = build_tables()
    replacements.update(
        {
            "EDITION": SITE_EDITION,
            "REPORT_PAGES": load_json("docs/reports/engineering-validation.json")["pages"],
            "EVIDENCE_REVISION_SHORT": verification["revision"][:7],
            "REPLAY_REVISION_SHORT": replay["revision"][:7],
            "REPLAY_CAPTURED": replay["captured_utc"],
            "REPLAY_CAPTURED_DATE": replay["captured_utc"][:10],
            "GTKWAVE_GALLERY": build_gallery(),
            "FSM_GALLERY": build_fsm_gallery(),
            "SCHEMATIC_GALLERY": build_schematics_gallery(),
            "VIDEO_URL": VIDEO_URL,
            "REPLAY_JSON": json.dumps(replay, ensure_ascii=False).replace("</", "<\\/"),
        }
    )
    for key, value in replacements.items():
        template = template.replace(f"%%{key}%%", str(value))
    if "%%" in template:
        leftovers = sorted(set(re.findall(r"%%[A-Z0-9_]+%%", template)))
        raise SystemExit(f"Unresolved template tokens: {leftovers}")
    (OUT / "index.html").write_text(template, encoding="utf-8")
    for name in ("site.css", "site.js"):
        shutil.copy2(SITE / name, OUT / "assets" / name)


def validate_local_links() -> int:
    checked = 0
    missing = []
    for page_name in ("index.html", "report.html"):
        page = OUT / page_name
        text = page.read_text(encoding="utf-8")
        for attr, link in re.findall(r'(href|src)="([^"]+)"', text):
            link = html.unescape(link)
            if not link or link.startswith(("#", "mailto:", "data:", "javascript:")):
                continue
            if "://" in link or link.startswith("//"):
                continue
            path_part = urllib.parse.unquote(link.split("#", 1)[0].split("?", 1)[0])
            if not path_part:
                continue
            target = (OUT / path_part).resolve()
            try:
                target.relative_to(OUT.resolve())
            except ValueError:
                missing.append(f"{page_name}: {link} (escapes site root)")
                continue
            checked += 1
            if not target.is_file():
                missing.append(f"{page_name}: {link}")
    if missing:
        raise SystemExit("Broken local links:\n" + "\n".join(sorted(set(missing))))
    return checked


def main() -> None:
    if not SITE.is_dir():
        raise SystemExit(f"Site source directory missing: {SITE}")
    copy_allowlist()
    rewrite_report()
    write_site()
    checked = validate_local_links()
    files = sum(1 for path in OUT.rglob("*") if path.is_file())
    total = sum(path.stat().st_size for path in OUT.rglob("*") if path.is_file())
    print(f"Built {OUT}")
    print(f"Files: {files}; bytes: {total:,}; local links checked: {checked}")
    print("Entry point: build/public-site/index.html")
    print("Report page: build/public-site/report.html")


if __name__ == "__main__":
    main()
