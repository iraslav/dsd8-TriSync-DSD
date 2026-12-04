#!/usr/bin/env python3
"""Generate the current compliance landing page from authentic recorded results."""
from html import escape
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent


def page():
    current=json.loads((ROOT/'docs/evidence/spec/current.json').read_text())
    synthesis=json.loads((ROOT/'docs/evidence/synthesis/summary.json').read_text())
    perf=''.join(f'<tr><td>{escape(r["program"])}</td><td>{r["retired"]}</td><td>{r["execution"]}</td><td>{r["stalls"]}</td><td>{r["cpi"]:.6f}</td><td>{r["leds"]:02X}</td></tr>' for r in current['performance'])
    counts=''.join(f'<tr><td>{escape(name)}</td><td>{r["counts"]["total_cells"]}</td><td>{r["counts"]["flip_flop_bits"]}</td><td>{r["counts"]["latch_cells"]}</td></tr>' for name,r in synthesis['tops'].items())
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Current specification compliance | TrySync DSD-8</title><link rel="stylesheet" href="assets/report.css"></head>
<body><nav aria-label="Report"><a class="brand" href="index.html">TrySync / DSD-8</a><div><a href="FINAL_SPEC_COMPLIANCE_MATRIX.md">Clause matrix</a><a href="STANDARD_IO.md">Standard I/O</a><a href="CONFORMANCE_REPORT.md">Conformance</a></div></nav>
<main class="wrap" id="main"><header class="pagehead"><p class="eyebrow">4 December 2026 / current engineering evidence</p><h1>Original specification compliance</h1><p class="lead">Working standard I/O, actual serial receive/echo, stronger public contracts and the required academic reports. Instructor PRs #2 and #3 were merged before this branch.</p></header>
<div class="strip"><div><strong>{current['unique_baseline']}</strong>local baseline PASS</div><div><strong>40</strong>public contract runs, overlapping baseline</div><div><strong>7</strong>generic synthesis targets</div><div><strong>46</strong>netlist executions</div></div>
<p><a href="FINAL_SPEC_COMPLIANCE_MATRIX.md">R1–R25, every section, M1–M6, six deliverables and retained 18-item checklist</a>. Private grading, signed ownership, reciprocal review, original audio/announcement, human recording and oral defence remain outstanding. RAM reset interface, serial pins and taken-self-loop escape require instructor interpretation; this is not a 100% completion claim.</p>
<section id="reports"><h2>Required editable reports and PDFs</h2><p><a href="reports/TrySync_Design_Report.pdf">Design Report · 8 pages</a> · <a href="../doc/DESIGN_REPORT.md">Editable source</a><br><a href="reports/TrySync_Verification_Report.pdf">Verification Report · 5 pages</a> · <a href="../doc/VERIFICATION_REPORT.md">Editable source</a><br><a href="reports/validation.json">Page/text/render audit</a> · <a href="../doc/BUG_LOG.md">Graded bug log</a> · <a href="DEMONSTRATIONS.md">Two verified T6 demonstrations</a></p></section>
<section id="io"><h2>Actual standard I/O</h2><p>Ports 00/01/02/10/11/20/21/22/30/31/40 are implemented in synthesizable hardware. UART is an 8N1 transmitter/receiver with real input stimulus; display values are hexadecimal, digit enables are checked, and the byte counter is independent of optional 16-bit event timers. Echo delays occur before acknowledgment and do not block unrelated ports. The frozen original top lacks serial pins, so a separate serial-capable wrapper demonstrates actual reception.</p>
<figure><a href="evidence/spec/uart-echo.svg"><img src="evidence/spec/uart-echo.svg" alt="Real serial receive, UART status polling, read-to-clear and TX echo"></a><figcaption><a href="evidence/spec/tb_uart_echo.vcd.gz">Actual UART VCD</a> · <a href="evidence/spec/tb_uart_echo.log">Console: independently decoded Hi!</a> · <a href="STANDARD_IO.md">Full port contract and limitations</a>.</figcaption></figure>
<p><a href="evidence/spec/standard-io.svg">All standard ports</a> · <a href="evidence/spec/current-transfer.svg">Current delayed CPU transfer</a> · <a href="evidence/spec/coexistence.svg">Standard/optional coexistence</a>. Standard bench: 1085 accesses; all 16 glyphs, 16 enable masks and all eight delay bins. UART unit: all 256 bytes and independent serial decoding. The core ISA is preserved.</p></section>
<section id="performance"><h2>Six fresh VCD-derived profiles</h2><div class="scroll"><table><tr><th>Program</th><th>Retired</th><th>Active clocks</th><th>Stalls</th><th>CPI</th><th>LED</th></tr>{perf}</table></div><p>Reset/drain excluded; stalls and retiring HLT included. Original 3-Dec echo captures remain dated history; they are not the corrected bus timing. <a href="evidence/spec/current.json">Current source hashes, edge records and measurements</a>.</p></section>
<section id="synthesis"><h2>Fresh generic synthesis and post-synthesis checks</h2><div class="scroll"><table><tr><th>Top</th><th>Generic cells</th><th>FF bits</th><th>Latches</th></tr>{counts}</table></div><p>40 CPU trace matches + six netlist benches, including Hi! decoded from public serial-system pins. <a href="SYNTHESIS.md">Exact flow and retained ROM failure/fix</a>. These are generic bit cells and zero-delay functional checks, not FPGA utilization, routed timing or physical measurements.</p></section>
<section id="human"><h2>Defence and human completion</h2><p><a href="viva/MUHAMMAD_ZUHAIB.md">Muhammad Zuhaib</a> · <a href="viva/FAROOQ_AHMED.md">Farooq Ahmed</a> · <a href="viva/ABDUL_WASIA.md">Abdul Wasia</a>: separate 10-minute no-notes rehearsal packets. <a href="FINAL_HANDOFF.md">Contribution confirmations</a> · <a href="VIDEO.md">7:30 recording script</a> · <a href="PARTNER_REVIEW_PACKET.md">Authentic reciprocal-review packet</a>. None substitutes for actual attendance, signatures or a recording.</p></section></main><footer>TrySync · Sukkur IBA University · <a href="PUBLICATION.md">Actual publication status</a></footer></body></html>
'''

if __name__=='__main__':
    (ROOT/'docs/compliance.html').write_text(page(),encoding='utf-8')
