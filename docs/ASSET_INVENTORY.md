# Repository asset inventory

Generated from the actual checkout by `python scripts/build_documentation_assets.py --inventory`. SHA-256, sizes, VCD signal counts, image dimensions, PDF page counts and PowerPoint slide/note counts are in the [JSON inventory](evidence/documentation/asset-inventory.json).

Complete project tree except Git internals, caches and bundled third-party tool distribution. Local build/sim assets are listed but are not assumed published.

## Artifact counts

| Type | Files |
| --- | ---: |
| `.asm` | 51 |
| `.css` | 3 |
| `.gtkw` | 100 |
| `.hex` | 93 |
| `.html` | 11 |
| `.json` | 47 |
| `.json.gz` | 7 |
| `.log` | 120 |
| `.log.gz` | 7 |
| `.md` | 60 |
| `.mjs` | 2 |
| `.pdf` | 5 |
| `.png` | 95 |
| `.pptx` | 4 |
| `.py` | 34 |
| `.sh` | 2 |
| `.svg` | 61 |
| `.tcl` | 13 |
| `.trace` | 213 |
| `.tsv` | 1 |
| `.txt` | 15 |
| `.v` | 58 |
| `.v.gz` | 7 |
| `.vcd` | 133 |
| `.vcd.gz` | 58 |
| `.ys` | 7 |
| `.zip` | 4 |

## Usability and provenance

Use `evidence/spec/` for current standard-I/O/echo timing, `evidence/synthesis/` for generic netlists, and `assets/waveforms/` for dated original captures. A log figure is a verbatim rendering, not a terminal screenshot. Architecture/register diagrams explain actual source; they are not measurement evidence. Local build outputs may be absent in a clone. See the [gap assessment](DOCUMENTATION_PLAN.md) and [figure manifest](assets/engineering/manifest.json).

## Complete artifact list

| Artifact | Bytes | Publication state |
| --- | ---: | --- |
| [.vscode/settings.json](../.vscode/settings.json) | 42 | tracked |
| [build/browser/cycles-1440.png](../build/browser/cycles-1440.png) | 77677 | local or newly generated |
| [build/browser/cycles-390.png](../build/browser/cycles-390.png) | 45527 | local or newly generated |
| [build/browser/report-1440.png](../build/browser/report-1440.png) | 81708 | local or newly generated |
| [build/browser/report-390.png](../build/browser/report-390.png) | 41859 | local or newly generated |
| [build/browser/results.json](../build/browser/results.json) | 1835 | local or newly generated |
| [build/compare_loop.reference.trace](../build/compare_loop.reference.trace) | 560 | local or newly generated |
| [build/compare_loop.state.json](../build/compare_loop.state.json) | 340 | local or newly generated |
| [build/conformance/results.json](../build/conformance/results.json) | 3666 | local or newly generated |
| [build/conformance/sample01_multiply/sample01_multiply.dut.trace](../build/conformance/sample01_multiply/sample01_multiply.dut.trace) | 1785 | local or newly generated |
| [build/conformance/sample01_multiply/sample01_multiply.gold.trace](../build/conformance/sample01_multiply/sample01_multiply.gold.trace) | 1785 | local or newly generated |
| [build/conformance/sample01_multiply/sample01_multiply.hex](../build/conformance/sample01_multiply/sample01_multiply.hex) | 72 | local or newly generated |
| [build/conformance/sample02_popcount/sample02_popcount.dut.trace](../build/conformance/sample02_popcount/sample02_popcount.dut.trace) | 1540 | local or newly generated |
| [build/conformance/sample02_popcount/sample02_popcount.gold.trace](../build/conformance/sample02_popcount/sample02_popcount.gold.trace) | 1540 | local or newly generated |
| [build/conformance/sample02_popcount/sample02_popcount.hex](../build/conformance/sample02_popcount/sample02_popcount.hex) | 66 | local or newly generated |
| [build/conformance/T01/T01.dut.trace](../build/conformance/T01/T01.dut.trace) | 315 | local or newly generated |
| [build/conformance/T02/T02.dut.trace](../build/conformance/T02/T02.dut.trace) | 210 | local or newly generated |
| [build/conformance/T03/T03.dut.trace](../build/conformance/T03/T03.dut.trace) | 315 | local or newly generated |
| [build/conformance/T04/T04.dut.trace](../build/conformance/T04/T04.dut.trace) | 245 | local or newly generated |
| [build/conformance/T05/T05.dut.trace](../build/conformance/T05/T05.dut.trace) | 175 | local or newly generated |
| [build/conformance/T06/T06.dut.trace](../build/conformance/T06/T06.dut.trace) | 175 | local or newly generated |
| [build/conformance/T07/T07.dut.trace](../build/conformance/T07/T07.dut.trace) | 105 | local or newly generated |
| [build/conformance/T08/T08.dut.trace](../build/conformance/T08/T08.dut.trace) | 105 | local or newly generated |
| [build/conformance/T09/T09.dut.trace](../build/conformance/T09/T09.dut.trace) | 245 | local or newly generated |
| [build/conformance/T10/T10.dut.trace](../build/conformance/T10/T10.dut.trace) | 315 | local or newly generated |
| [build/conformance/T11/T11.dut.trace](../build/conformance/T11/T11.dut.trace) | 210 | local or newly generated |
| [build/conformance/T12/T12.dut.trace](../build/conformance/T12/T12.dut.trace) | 140 | local or newly generated |
| [build/conformance/T13/T13.dut.trace](../build/conformance/T13/T13.dut.trace) | 735 | local or newly generated |
| [build/conformance/T14/T14.dut.trace](../build/conformance/T14/T14.dut.trace) | 280 | local or newly generated |
| [build/conformance/T15/T15.dut.trace](../build/conformance/T15/T15.dut.trace) | 350 | local or newly generated |
| [build/conformance/T16/T16.dut.trace](../build/conformance/T16/T16.dut.trace) | 245 | local or newly generated |
| [build/conformance/T17/T17.dut.trace](../build/conformance/T17/T17.dut.trace) | 245 | local or newly generated |
| [build/conformance/T18/T18.dut.trace](../build/conformance/T18/T18.dut.trace) | 350 | local or newly generated |
| [build/conformance/T19/T19.dut.trace](../build/conformance/T19/T19.dut.trace) | 175 | local or newly generated |
| [build/conformance/T20/T20.dut.trace](../build/conformance/T20/T20.dut.trace) | 105 | local or newly generated |
| [build/conformance/T21/T21.dut.trace](../build/conformance/T21/T21.dut.trace) | 245 | local or newly generated |
| [build/conformance/T22/T22.dut.trace](../build/conformance/T22/T22.dut.trace) | 175 | local or newly generated |
| [build/conformance/T23/T23.dut.trace](../build/conformance/T23/T23.dut.trace) | 175 | local or newly generated |
| [build/conformance/T24/T24.dut.trace](../build/conformance/T24/T24.dut.trace) | 385 | local or newly generated |
| [build/conformance/T25/T25.dut.trace](../build/conformance/T25/T25.dut.trace) | 245 | local or newly generated |
| [build/conformance/T26/T26.dut.trace](../build/conformance/T26/T26.dut.trace) | 350 | local or newly generated |
| [build/conformance/T27/T27.dut.trace](../build/conformance/T27/T27.dut.trace) | 245 | local or newly generated |
| [build/conformance/T28/T28.dut.trace](../build/conformance/T28/T28.dut.trace) | 210 | local or newly generated |
| [build/conformance/T29/T29.dut.trace](../build/conformance/T29/T29.dut.trace) | 210 | local or newly generated |
| [build/conformance/T30/T30.dut.trace](../build/conformance/T30/T30.dut.trace) | 27020 | local or newly generated |
| [build/conformance/T31/T31.dut.trace](../build/conformance/T31/T31.dut.trace) | 140 | local or newly generated |
| [build/conformance/T32/T32.dut.trace](../build/conformance/T32/T32.dut.trace) | 140 | local or newly generated |
| [build/conformance/T33/T33.dut.trace](../build/conformance/T33/T33.dut.trace) | 210 | local or newly generated |
| [build/conformance/T34/T34.dut.trace](../build/conformance/T34/T34.dut.trace) | 140 | local or newly generated |
| [build/conformance/T35/T35.dut.trace](../build/conformance/T35/T35.dut.trace) | 280 | local or newly generated |
| [build/conformance/T36/T36.dut.trace](../build/conformance/T36/T36.dut.trace) | 1785 | local or newly generated |
| [build/conformance/T37/T37.dut.trace](../build/conformance/T37/T37.dut.trace) | 1540 | local or newly generated |
| [build/conformance/T38/T38.dut.trace](../build/conformance/T38/T38.dut.trace) | 16730 | local or newly generated |
| [build/conformance/T39/T39.dut.trace](../build/conformance/T39/T39.dut.trace) | 735 | local or newly generated |
| [build/conformance/T40/T40.dut.trace](../build/conformance/T40/T40.dut.trace) | 175 | local or newly generated |
| [build/documentation-browser/engineering-1440.png](../build/documentation-browser/engineering-1440.png) | 123086 | local or newly generated |
| [build/documentation-browser/engineering-390.png](../build/documentation-browser/engineering-390.png) | 38999 | local or newly generated |
| [build/documentation-browser/results.json](../build/documentation-browser/results.json) | 837 | local or newly generated |
| [build/documentation-browser/review-1440.png](../build/documentation-browser/review-1440.png) | 96607 | local or newly generated |
| [build/documentation-browser/review-390.png](../build/documentation-browser/review-390.png) | 43538 | local or newly generated |
| [build/documentation-browser/waveforms-1440.png](../build/documentation-browser/waveforms-1440.png) | 158231 | local or newly generated |
| [build/documentation-browser/waveforms-390.png](../build/documentation-browser/waveforms-390.png) | 58674 | local or newly generated |
| [build/documentation-viewer/add.gtkw](../build/documentation-viewer/add.gtkw) | 456 | local or newly generated |
| [build/documentation-viewer/add.tcl](../build/documentation-viewer/add.tcl) | 41 | local or newly generated |
| [build/documentation-viewer/add.vcd](../build/documentation-viewer/add.vcd) | 15307 | local or newly generated |
| [build/documentation-viewer/branch.gtkw](../build/documentation-viewer/branch.gtkw) | 416 | local or newly generated |
| [build/documentation-viewer/branch.tcl](../build/documentation-viewer/branch.tcl) | 42 | local or newly generated |
| [build/documentation-viewer/branch.vcd](../build/documentation-viewer/branch.vcd) | 26024 | local or newly generated |
| [build/documentation-viewer/handshake.gtkw](../build/documentation-viewer/handshake.gtkw) | 468 | local or newly generated |
| [build/documentation-viewer/handshake.tcl](../build/documentation-viewer/handshake.tcl) | 42 | local or newly generated |
| [build/documentation-viewer/handshake.vcd](../build/documentation-viewer/handshake.vcd) | 24670 | local or newly generated |
| [build/documentation-viewer/ldi.gtkw](../build/documentation-viewer/ldi.gtkw) | 384 | local or newly generated |
| [build/documentation-viewer/ldi.tcl](../build/documentation-viewer/ldi.tcl) | 40 | local or newly generated |
| [build/documentation-viewer/ldi.vcd](../build/documentation-viewer/ldi.vcd) | 15307 | local or newly generated |
| [build/documentation-viewer/pwm.gtkw](../build/documentation-viewer/pwm.gtkw) | 432 | local or newly generated |
| [build/documentation-viewer/pwm.tcl](../build/documentation-viewer/pwm.tcl) | 42 | local or newly generated |
| [build/documentation-viewer/pwm.vcd](../build/documentation-viewer/pwm.vcd) | 8627 | local or newly generated |
| [build/documentation-viewer/ram.gtkw](../build/documentation-viewer/ram.gtkw) | 508 | local or newly generated |
| [build/documentation-viewer/ram.tcl](../build/documentation-viewer/ram.tcl) | 42 | local or newly generated |
| [build/documentation-viewer/ram.vcd](../build/documentation-viewer/ram.vcd) | 24670 | local or newly generated |
| [build/documentation-viewer/timer.gtkw](../build/documentation-viewer/timer.gtkw) | 308 | local or newly generated |
| [build/documentation-viewer/timer.tcl](../build/documentation-viewer/timer.tcl) | 44 | local or newly generated |
| [build/documentation-viewer/timer.vcd](../build/documentation-viewer/timer.vcd) | 551166 | local or newly generated |
| [build/documentation-viewer/uart.gtkw](../build/documentation-viewer/uart.gtkw) | 400 | local or newly generated |
| [build/documentation-viewer/uart.tcl](../build/documentation-viewer/uart.tcl) | 43 | local or newly generated |
| [build/documentation-viewer/uart.vcd](../build/documentation-viewer/uart.vcd) | 212482 | local or newly generated |
| [build/engineering-preview/contact-1.png](../build/engineering-preview/contact-1.png) | 562011 | local or newly generated |
| [build/engineering-preview/contact-2.png](../build/engineering-preview/contact-2.png) | 576633 | local or newly generated |
| [build/engineering-preview/contact-3.png](../build/engineering-preview/contact-3.png) | 573393 | local or newly generated |
| [build/engineering-preview/contact-4.png](../build/engineering-preview/contact-4.png) | 124231 | local or newly generated |
| [build/engineering-preview/page-01.png](../build/engineering-preview/page-01.png) | 99107 | local or newly generated |
| [build/engineering-preview/page-02.png](../build/engineering-preview/page-02.png) | 70246 | local or newly generated |
| [build/engineering-preview/page-03.png](../build/engineering-preview/page-03.png) | 105553 | local or newly generated |
| [build/engineering-preview/page-04.png](../build/engineering-preview/page-04.png) | 98202 | local or newly generated |
| [build/engineering-preview/page-05.png](../build/engineering-preview/page-05.png) | 91382 | local or newly generated |
| [build/engineering-preview/page-06.png](../build/engineering-preview/page-06.png) | 92787 | local or newly generated |
| [build/engineering-preview/page-07.png](../build/engineering-preview/page-07.png) | 91517 | local or newly generated |
| [build/engineering-preview/page-08.png](../build/engineering-preview/page-08.png) | 87520 | local or newly generated |
| [build/engineering-preview/page-09.png](../build/engineering-preview/page-09.png) | 106366 | local or newly generated |
| [build/engineering-preview/page-10.png](../build/engineering-preview/page-10.png) | 106824 | local or newly generated |
| [build/engineering-preview/page-11.png](../build/engineering-preview/page-11.png) | 122888 | local or newly generated |
| [build/engineering-preview/page-12.png](../build/engineering-preview/page-12.png) | 74298 | local or newly generated |
| [build/engineering-preview/page-13.png](../build/engineering-preview/page-13.png) | 100724 | local or newly generated |
| [build/engineering-preview/page-14.png](../build/engineering-preview/page-14.png) | 97807 | local or newly generated |
| [build/engineering-preview/page-15.png](../build/engineering-preview/page-15.png) | 93745 | local or newly generated |
| [build/engineering-preview/page-16.png](../build/engineering-preview/page-16.png) | 96080 | local or newly generated |
| [build/engineering-preview/page-17.png](../build/engineering-preview/page-17.png) | 86728 | local or newly generated |
| [build/engineering-preview/page-18.png](../build/engineering-preview/page-18.png) | 91301 | local or newly generated |
| [build/engineering-preview/page-19.png](../build/engineering-preview/page-19.png) | 100187 | local or newly generated |
| [build/engineering-preview/page-20.png](../build/engineering-preview/page-20.png) | 110537 | local or newly generated |
| [build/engineering-preview/page-21.png](../build/engineering-preview/page-21.png) | 86888 | local or newly generated |
| [build/engineering-preview/page-22.png](../build/engineering-preview/page-22.png) | 101199 | local or newly generated |
| [build/engineering-preview/page-23.png](../build/engineering-preview/page-23.png) | 93682 | local or newly generated |
| [build/engineering-preview/page-24.png](../build/engineering-preview/page-24.png) | 91146 | local or newly generated |
| [build/engineering-preview/page-25.png](../build/engineering-preview/page-25.png) | 86799 | local or newly generated |
| [build/engineering-preview/page-26.png](../build/engineering-preview/page-26.png) | 99118 | local or newly generated |
| [build/engineering-preview/page-27.png](../build/engineering-preview/page-27.png) | 101249 | local or newly generated |
| [build/engineering-preview/page-28.png](../build/engineering-preview/page-28.png) | 109184 | local or newly generated |
| [build/engineering-preview/page-29.png](../build/engineering-preview/page-29.png) | 99291 | local or newly generated |
| [build/engineering-preview/page-30.png](../build/engineering-preview/page-30.png) | 99783 | local or newly generated |
| [build/engineering-preview/page-31.png](../build/engineering-preview/page-31.png) | 99380 | local or newly generated |
| [build/engineering-preview/page-32.png](../build/engineering-preview/page-32.png) | 80974 | local or newly generated |
| [build/engineering-preview/page-33.png](../build/engineering-preview/page-33.png) | 93227 | local or newly generated |
| [build/engineering-preview/page-34.png](../build/engineering-preview/page-34.png) | 101219 | local or newly generated |
| [build/engineering-preview/page-35.png](../build/engineering-preview/page-35.png) | 91542 | local or newly generated |
| [build/engineering-preview/page-36.png](../build/engineering-preview/page-36.png) | 91353 | local or newly generated |
| [build/engineering-preview/page-37.png](../build/engineering-preview/page-37.png) | 67158 | local or newly generated |
| [build/engineering-preview/page-38.png](../build/engineering-preview/page-38.png) | 84056 | local or newly generated |
| [build/engineering-preview/page-39.png](../build/engineering-preview/page-39.png) | 83413 | local or newly generated |
| [build/interrupt_smoke.hex](../build/interrupt_smoke.hex) | 3072 | local or newly generated |
| [build/interrupt_smoke_reassembled.hex](../build/interrupt_smoke_reassembled.hex) | 3072 | local or newly generated |
| [build/negative-controls/dsd8_cpu.v](../build/negative-controls/dsd8_cpu.v) | 8641 | local or newly generated |
| [build/negative-controls/io_bus.v](../build/negative-controls/io_bus.v) | 3303 | local or newly generated |
| [build/negative-controls/tb_alu_example.v](../build/negative-controls/tb_alu_example.v) | 5785 | local or newly generated |
| [build/negative-controls/tb_alu_random.v](../build/negative-controls/tb_alu_random.v) | 8269 | local or newly generated |
| [build/negative-controls/tb_cpu_handshake.v](../build/negative-controls/tb_cpu_handshake.v) | 2151 | local or newly generated |
| [build/negative-controls/tb_io_bus.v](../build/negative-controls/tb_io_bus.v) | 2997 | local or newly generated |
| [build/partner/imported.v](../build/partner/imported.v) | 2158 | local or newly generated |
| [build/partner/result.json](../build/partner/result.json) | 280 | local or newly generated |
| [build/presentation_assets/add.png](../build/presentation_assets/add.png) | 42053 | local or newly generated |
| [build/presentation_assets/branch_loop.png](../build/presentation_assets/branch_loop.png) | 53446 | local or newly generated |
| [build/presentation_assets/concurrent.png](../build/presentation_assets/concurrent.png) | 51240 | local or newly generated |
| [build/presentation_assets/ldi.png](../build/presentation_assets/ldi.png) | 32002 | local or newly generated |
| [build/presentation_assets/pwm-duty-sweep.png](../build/presentation_assets/pwm-duty-sweep.png) | 45007 | local or newly generated |
| [build/presentation_assets/uart-current.png](../build/presentation_assets/uart-current.png) | 32661 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-1.png](../build/report-preview/TrySync_Design_Report-1.png) | 83612 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-2.png](../build/report-preview/TrySync_Design_Report-2.png) | 94643 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-3.png](../build/report-preview/TrySync_Design_Report-3.png) | 82139 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-4.png](../build/report-preview/TrySync_Design_Report-4.png) | 68152 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-5.png](../build/report-preview/TrySync_Design_Report-5.png) | 81359 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-6.png](../build/report-preview/TrySync_Design_Report-6.png) | 91942 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-7.png](../build/report-preview/TrySync_Design_Report-7.png) | 78137 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-8.png](../build/report-preview/TrySync_Design_Report-8.png) | 94403 | local or newly generated |
| [build/report-preview/TrySync_Design_Report-contact.png](../build/report-preview/TrySync_Design_Report-contact.png) | 735111 | local or newly generated |
| [build/report-preview/TrySync_Verification_Report-1.png](../build/report-preview/TrySync_Verification_Report-1.png) | 85331 | local or newly generated |
| [build/report-preview/TrySync_Verification_Report-2.png](../build/report-preview/TrySync_Verification_Report-2.png) | 89252 | local or newly generated |
| [build/report-preview/TrySync_Verification_Report-3.png](../build/report-preview/TrySync_Verification_Report-3.png) | 77920 | local or newly generated |
| [build/report-preview/TrySync_Verification_Report-4.png](../build/report-preview/TrySync_Verification_Report-4.png) | 82303 | local or newly generated |
| [build/report-preview/TrySync_Verification_Report-5.png](../build/report-preview/TrySync_Verification_Report-5.png) | 109256 | local or newly generated |
| [build/report-preview/TrySync_Verification_Report-contact.png](../build/report-preview/TrySync_Verification_Report-contact.png) | 503036 | local or newly generated |
| [build/spec/C01.dut.trace](../build/spec/C01.dut.trace) | 315 | local or newly generated |
| [build/spec/C01.hex](../build/spec/C01.hex) | 3072 | local or newly generated |
| [build/spec/C01.vcd](../build/spec/C01.vcd) | 20163 | local or newly generated |
| [build/spec/C02.dut.trace](../build/spec/C02.dut.trace) | 210 | local or newly generated |
| [build/spec/C02.hex](../build/spec/C02.hex) | 3072 | local or newly generated |
| [build/spec/C02.vcd](../build/spec/C02.vcd) | 16790 | local or newly generated |
| [build/spec/C03.dut.trace](../build/spec/C03.dut.trace) | 4515 | local or newly generated |
| [build/spec/C03.hex](../build/spec/C03.hex) | 3072 | local or newly generated |
| [build/spec/C03.vcd](../build/spec/C03.vcd) | 135635 | local or newly generated |
| [build/spec/C04.dut.trace](../build/spec/C04.dut.trace) | 245 | local or newly generated |
| [build/spec/C04.hex](../build/spec/C04.hex) | 3072 | local or newly generated |
| [build/spec/C04.vcd](../build/spec/C04.vcd) | 18017 | local or newly generated |
| [build/spec/C05.dut.trace](../build/spec/C05.dut.trace) | 175 | local or newly generated |
| [build/spec/C05.hex](../build/spec/C05.hex) | 3072 | local or newly generated |
| [build/spec/C05.vcd](../build/spec/C05.vcd) | 13884 | local or newly generated |
| [build/spec/C06.dut.trace](../build/spec/C06.dut.trace) | 175 | local or newly generated |
| [build/spec/C06.hex](../build/spec/C06.hex) | 3072 | local or newly generated |
| [build/spec/C06.vcd](../build/spec/C06.vcd) | 16708 | local or newly generated |
| [build/spec/C07.dut.trace](../build/spec/C07.dut.trace) | 105 | local or newly generated |
| [build/spec/C07.hex](../build/spec/C07.hex) | 3072 | local or newly generated |
| [build/spec/C07.vcd](../build/spec/C07.vcd) | 14924 | local or newly generated |
| [build/spec/C08.dut.trace](../build/spec/C08.dut.trace) | 105 | local or newly generated |
| [build/spec/C08.hex](../build/spec/C08.hex) | 3072 | local or newly generated |
| [build/spec/C08.vcd](../build/spec/C08.vcd) | 15054 | local or newly generated |
| [build/spec/C09.dut.trace](../build/spec/C09.dut.trace) | 26985 | local or newly generated |
| [build/spec/C09.hex](../build/spec/C09.hex) | 3072 | local or newly generated |
| [build/spec/C09.vcd](../build/spec/C09.vcd) | 692735 | local or newly generated |
| [build/spec/C10.dut.trace](../build/spec/C10.dut.trace) | 315 | local or newly generated |
| [build/spec/C10.hex](../build/spec/C10.hex) | 3072 | local or newly generated |
| [build/spec/C10.vcd](../build/spec/C10.vcd) | 19635 | local or newly generated |
| [build/spec/C11.dut.trace](../build/spec/C11.dut.trace) | 210 | local or newly generated |
| [build/spec/C11.hex](../build/spec/C11.hex) | 3072 | local or newly generated |
| [build/spec/C11.vcd](../build/spec/C11.vcd) | 17224 | local or newly generated |
| [build/spec/C12.dut.trace](../build/spec/C12.dut.trace) | 140 | local or newly generated |
| [build/spec/C12.hex](../build/spec/C12.hex) | 3072 | local or newly generated |
| [build/spec/C12.vcd](../build/spec/C12.vcd) | 15222 | local or newly generated |
| [build/spec/C13.dut.trace](../build/spec/C13.dut.trace) | 72940 | local or newly generated |
| [build/spec/C13.hex](../build/spec/C13.hex) | 3072 | local or newly generated |
| [build/spec/C13.vcd](../build/spec/C13.vcd) | 2036261 | local or newly generated |
| [build/spec/C14.dut.trace](../build/spec/C14.dut.trace) | 280 | local or newly generated |
| [build/spec/C14.hex](../build/spec/C14.hex) | 3072 | local or newly generated |
| [build/spec/C14.vcd](../build/spec/C14.vcd) | 17950 | local or newly generated |
| [build/spec/C15.dut.trace](../build/spec/C15.dut.trace) | 350 | local or newly generated |
| [build/spec/C15.hex](../build/spec/C15.hex) | 3072 | local or newly generated |
| [build/spec/C15.vcd](../build/spec/C15.vcd) | 21181 | local or newly generated |
| [build/spec/C16.dut.trace](../build/spec/C16.dut.trace) | 245 | local or newly generated |
| [build/spec/C16.hex](../build/spec/C16.hex) | 3072 | local or newly generated |
| [build/spec/C16.vcd](../build/spec/C16.vcd) | 18318 | local or newly generated |
| [build/spec/C17.dut.trace](../build/spec/C17.dut.trace) | 245 | local or newly generated |
| [build/spec/C17.hex](../build/spec/C17.hex) | 3072 | local or newly generated |
| [build/spec/C17.vcd](../build/spec/C17.vcd) | 18483 | local or newly generated |
| [build/spec/C18.dut.trace](../build/spec/C18.dut.trace) | 350 | local or newly generated |
| [build/spec/C18.hex](../build/spec/C18.hex) | 3072 | local or newly generated |
| [build/spec/C18.vcd](../build/spec/C18.vcd) | 21071 | local or newly generated |
| [build/spec/C19.dut.trace](../build/spec/C19.dut.trace) | 175 | local or newly generated |
| [build/spec/C19.hex](../build/spec/C19.hex) | 3072 | local or newly generated |
| [build/spec/C19.vcd](../build/spec/C19.vcd) | 16001 | local or newly generated |
| [build/spec/C20.dut.trace](../build/spec/C20.dut.trace) | 105 | local or newly generated |
| [build/spec/C20.hex](../build/spec/C20.hex) | 3072 | local or newly generated |
| [build/spec/C20.vcd](../build/spec/C20.vcd) | 14591 | local or newly generated |
| [build/spec/C21.dut.trace](../build/spec/C21.dut.trace) | 245 | local or newly generated |
| [build/spec/C21.hex](../build/spec/C21.hex) | 3072 | local or newly generated |
| [build/spec/C21.vcd](../build/spec/C21.vcd) | 18259 | local or newly generated |
| [build/spec/C22.dut.trace](../build/spec/C22.dut.trace) | 910 | local or newly generated |
| [build/spec/C22.hex](../build/spec/C22.hex) | 3072 | local or newly generated |
| [build/spec/C22.vcd](../build/spec/C22.vcd) | 36725 | local or newly generated |
| [build/spec/C23.dut.trace](../build/spec/C23.dut.trace) | 280 | local or newly generated |
| [build/spec/C23.hex](../build/spec/C23.hex) | 3072 | local or newly generated |
| [build/spec/C23.vcd](../build/spec/C23.vcd) | 17478 | local or newly generated |
| [build/spec/C24.dut.trace](../build/spec/C24.dut.trace) | 1435 | local or newly generated |
| [build/spec/C24.hex](../build/spec/C24.hex) | 3072 | local or newly generated |
| [build/spec/C24.vcd](../build/spec/C24.vcd) | 44705 | local or newly generated |
| [build/spec/C25.dut.trace](../build/spec/C25.dut.trace) | 1435 | local or newly generated |
| [build/spec/C25.hex](../build/spec/C25.hex) | 3072 | local or newly generated |
| [build/spec/C25.vcd](../build/spec/C25.vcd) | 44925 | local or newly generated |
| [build/spec/C26.dut.trace](../build/spec/C26.dut.trace) | 140 | local or newly generated |
| [build/spec/C26.hex](../build/spec/C26.hex) | 3072 | local or newly generated |
| [build/spec/C26.vcd](../build/spec/C26.vcd) | 15312 | local or newly generated |
| [build/spec/C27.dut.trace](../build/spec/C27.dut.trace) | 245 | local or newly generated |
| [build/spec/C27.hex](../build/spec/C27.hex) | 3072 | local or newly generated |
| [build/spec/C27.vcd](../build/spec/C27.vcd) | 17336 | local or newly generated |
| [build/spec/C28.dut.trace](../build/spec/C28.dut.trace) | 280 | local or newly generated |
| [build/spec/C28.hex](../build/spec/C28.hex) | 3072 | local or newly generated |
| [build/spec/C28.vcd](../build/spec/C28.vcd) | 19173 | local or newly generated |
| [build/spec/C29.dut.trace](../build/spec/C29.dut.trace) | 7070 | local or newly generated |
| [build/spec/C29.hex](../build/spec/C29.hex) | 3072 | local or newly generated |
| [build/spec/C29.vcd](../build/spec/C29.vcd) | 180689 | local or newly generated |
| [build/spec/C30.dut.trace](../build/spec/C30.dut.trace) | 27020 | local or newly generated |
| [build/spec/C30.hex](../build/spec/C30.hex) | 3072 | local or newly generated |
| [build/spec/C30.vcd](../build/spec/C30.vcd) | 807076 | local or newly generated |
| [build/spec/C31.dut.trace](../build/spec/C31.dut.trace) | 140 | local or newly generated |
| [build/spec/C31.hex](../build/spec/C31.hex) | 3072 | local or newly generated |
| [build/spec/C31.vcd](../build/spec/C31.vcd) | 15453 | local or newly generated |
| [build/spec/C32.dut.trace](../build/spec/C32.dut.trace) | 140 | local or newly generated |
| [build/spec/C32.hex](../build/spec/C32.hex) | 3072 | local or newly generated |
| [build/spec/C32.vcd](../build/spec/C32.vcd) | 15648 | local or newly generated |
| [build/spec/C33.dut.trace](../build/spec/C33.dut.trace) | 210 | local or newly generated |
| [build/spec/C33.hex](../build/spec/C33.hex) | 3072 | local or newly generated |
| [build/spec/C33.vcd](../build/spec/C33.vcd) | 16972 | local or newly generated |
| [build/spec/C34.dut.trace](../build/spec/C34.dut.trace) | 44905 | local or newly generated |
| [build/spec/C34.hex](../build/spec/C34.hex) | 3072 | local or newly generated |
| [build/spec/C34.vcd](../build/spec/C34.vcd) | 1444942 | local or newly generated |
| [build/spec/C35.dut.trace](../build/spec/C35.dut.trace) | 420 | local or newly generated |
| [build/spec/C35.hex](../build/spec/C35.hex) | 3072 | local or newly generated |
| [build/spec/C35.vcd](../build/spec/C35.vcd) | 22793 | local or newly generated |
| [build/spec/C36.dut.trace](../build/spec/C36.dut.trace) | 1785 | local or newly generated |
| [build/spec/C36.hex](../build/spec/C36.hex) | 3072 | local or newly generated |
| [build/spec/C36.vcd](../build/spec/C36.vcd) | 58717 | local or newly generated |
| [build/spec/C37.dut.trace](../build/spec/C37.dut.trace) | 1540 | local or newly generated |
| [build/spec/C37.hex](../build/spec/C37.hex) | 3072 | local or newly generated |
| [build/spec/C37.vcd](../build/spec/C37.vcd) | 53520 | local or newly generated |
| [build/spec/C38.dut.trace](../build/spec/C38.dut.trace) | 16730 | local or newly generated |
| [build/spec/C38.hex](../build/spec/C38.hex) | 3072 | local or newly generated |
| [build/spec/C38.vcd](../build/spec/C38.vcd) | 481893 | local or newly generated |
| [build/spec/C39.dut.trace](../build/spec/C39.dut.trace) | 3500 | local or newly generated |
| [build/spec/C39.hex](../build/spec/C39.hex) | 3072 | local or newly generated |
| [build/spec/C39.vcd](../build/spec/C39.vcd) | 108333 | local or newly generated |
| [build/spec/C40.vcd](../build/spec/C40.vcd) | 212418 | local or newly generated |
| [build/spec-ci/C24.vcd.gz](../build/spec-ci/C24.vcd.gz) | 8192 | local or newly generated |
| [build/spec-ci/C25.vcd.gz](../build/spec-ci/C25.vcd.gz) | 7961 | local or newly generated |
| [build/spec-ci/C29.vcd.gz](../build/spec-ci/C29.vcd.gz) | 26528 | local or newly generated |
| [build/spec-ci/C34.vcd.gz](../build/spec-ci/C34.vcd.gz) | 136948 | local or newly generated |
| [build/spec-ci/C35.vcd.gz](../build/spec-ci/C35.vcd.gz) | 5383 | local or newly generated |
| [build/spec-ci/C36.vcd.gz](../build/spec-ci/C36.vcd.gz) | 8136 | local or newly generated |
| [build/spec-ci/C37.vcd.gz](../build/spec-ci/C37.vcd.gz) | 7956 | local or newly generated |
| [build/spec-ci/C39.vcd.gz](../build/spec-ci/C39.vcd.gz) | 14534 | local or newly generated |
| [build/spec-ci/C40.vcd.gz](../build/spec-ci/C40.vcd.gz) | 17165 | local or newly generated |
| [build/spec-ci/CONFORMANCE_REPORT.md](../build/spec-ci/CONFORMANCE_REPORT.md) | 5183 | local or newly generated |
| [build/spec-ci/contracts.zip](../build/spec-ci/contracts.zip) | 115234 | local or newly generated |
| [build/spec-ci/results.json](../build/spec-ci/results.json) | 22281 | local or newly generated |
| [build/synthesis/cpu-compile.log](../build/synthesis/cpu-compile.log) | 0 | local or newly generated |
| [build/synthesis/dsd8_cpu/mapped.json](../build/synthesis/dsd8_cpu/mapped.json) | 3178787 | local or newly generated |
| [build/synthesis/dsd8_cpu/mapped.v](../build/synthesis/dsd8_cpu/mapped.v) | 486545 | local or newly generated |
| [build/synthesis/dsd8_cpu/run.ys](../build/synthesis/dsd8_cpu/run.ys) | 293 | local or newly generated |
| [build/synthesis/dsd8_cpu/stat.json](../build/synthesis/dsd8_cpu/stat.json) | 5837 | local or newly generated |
| [build/synthesis/dsd8_cpu/synthesis.log](../build/synthesis/dsd8_cpu/synthesis.log) | 411539 | local or newly generated |
| [build/synthesis/dsd8_interrupt_top/mapped.json](../build/synthesis/dsd8_interrupt_top/mapped.json) | 4961627 | local or newly generated |
| [build/synthesis/dsd8_interrupt_top/mapped.v](../build/synthesis/dsd8_interrupt_top/mapped.v) | 664444 | local or newly generated |
| [build/synthesis/dsd8_interrupt_top/run.ys](../build/synthesis/dsd8_interrupt_top/run.ys) | 408 | local or newly generated |
| [build/synthesis/dsd8_interrupt_top/stat.json](../build/synthesis/dsd8_interrupt_top/stat.json) | 10764 | local or newly generated |
| [build/synthesis/dsd8_interrupt_top/synthesis.log](../build/synthesis/dsd8_interrupt_top/synthesis.log) | 640893 | local or newly generated |
| [build/synthesis/dsd8_uart_top/mapped.json](../build/synthesis/dsd8_uart_top/mapped.json) | 3660002 | local or newly generated |
| [build/synthesis/dsd8_uart_top/mapped.v](../build/synthesis/dsd8_uart_top/mapped.v) | 538299 | local or newly generated |
| [build/synthesis/dsd8_uart_top/run.ys](../build/synthesis/dsd8_uart_top/run.ys) | 372 | local or newly generated |
| [build/synthesis/dsd8_uart_top/stat.json](../build/synthesis/dsd8_uart_top/stat.json) | 8662 | local or newly generated |
| [build/synthesis/dsd8_uart_top/synthesis.log](../build/synthesis/dsd8_uart_top/synthesis.log) | 534284 | local or newly generated |
| [build/synthesis/interrupt_controller/mapped.json](../build/synthesis/interrupt_controller/mapped.json) | 619974 | local or newly generated |
| [build/synthesis/interrupt_controller/mapped.v](../build/synthesis/interrupt_controller/mapped.v) | 61489 | local or newly generated |
| [build/synthesis/interrupt_controller/run.ys](../build/synthesis/interrupt_controller/run.ys) | 353 | local or newly generated |
| [build/synthesis/interrupt_controller/stat.json](../build/synthesis/interrupt_controller/stat.json) | 1511 | local or newly generated |
| [build/synthesis/interrupt_controller/synthesis.log](../build/synthesis/interrupt_controller/synthesis.log) | 45121 | local or newly generated |
| [build/synthesis/io_bus/mapped.json](../build/synthesis/io_bus/mapped.json) | 422657 | local or newly generated |
| [build/synthesis/io_bus/mapped.v](../build/synthesis/io_bus/mapped.v) | 45217 | local or newly generated |
| [build/synthesis/io_bus/run.ys](../build/synthesis/io_bus/run.ys) | 316 | local or newly generated |
| [build/synthesis/io_bus/stat.json](../build/synthesis/io_bus/stat.json) | 2576 | local or newly generated |
| [build/synthesis/io_bus/synthesis.log](../build/synthesis/io_bus/synthesis.log) | 83804 | local or newly generated |
| [build/synthesis/pwm_controller/mapped.json](../build/synthesis/pwm_controller/mapped.json) | 563185 | local or newly generated |
| [build/synthesis/pwm_controller/mapped.v](../build/synthesis/pwm_controller/mapped.v) | 50737 | local or newly generated |
| [build/synthesis/pwm_controller/run.ys](../build/synthesis/pwm_controller/run.ys) | 323 | local or newly generated |
| [build/synthesis/pwm_controller/stat.json](../build/synthesis/pwm_controller/stat.json) | 2220 | local or newly generated |
| [build/synthesis/pwm_controller/synthesis.log](../build/synthesis/pwm_controller/synthesis.log) | 49529 | local or newly generated |
| [build/synthesis/system-gate.vcd](../build/synthesis/system-gate.vcd) | 466895 | local or newly generated |
| [build/synthesis/T01.trace](../build/synthesis/T01.trace) | 315 | local or newly generated |
| [build/synthesis/T02.trace](../build/synthesis/T02.trace) | 210 | local or newly generated |
| [build/synthesis/T03.trace](../build/synthesis/T03.trace) | 315 | local or newly generated |
| [build/synthesis/T04.trace](../build/synthesis/T04.trace) | 245 | local or newly generated |
| [build/synthesis/T05.trace](../build/synthesis/T05.trace) | 175 | local or newly generated |
| [build/synthesis/T06.trace](../build/synthesis/T06.trace) | 175 | local or newly generated |
| [build/synthesis/T07.trace](../build/synthesis/T07.trace) | 105 | local or newly generated |
| [build/synthesis/T08.trace](../build/synthesis/T08.trace) | 105 | local or newly generated |
| [build/synthesis/T09.trace](../build/synthesis/T09.trace) | 245 | local or newly generated |
| [build/synthesis/T10.trace](../build/synthesis/T10.trace) | 315 | local or newly generated |
| [build/synthesis/T11.trace](../build/synthesis/T11.trace) | 210 | local or newly generated |
| [build/synthesis/T12.trace](../build/synthesis/T12.trace) | 140 | local or newly generated |
| [build/synthesis/T13.trace](../build/synthesis/T13.trace) | 735 | local or newly generated |
| [build/synthesis/T14.trace](../build/synthesis/T14.trace) | 280 | local or newly generated |
| [build/synthesis/T15.trace](../build/synthesis/T15.trace) | 350 | local or newly generated |
| [build/synthesis/T16.trace](../build/synthesis/T16.trace) | 245 | local or newly generated |
| [build/synthesis/T17.trace](../build/synthesis/T17.trace) | 245 | local or newly generated |
| [build/synthesis/T18.trace](../build/synthesis/T18.trace) | 350 | local or newly generated |
| [build/synthesis/T19.trace](../build/synthesis/T19.trace) | 175 | local or newly generated |
| [build/synthesis/T20.trace](../build/synthesis/T20.trace) | 105 | local or newly generated |
| [build/synthesis/T21.trace](../build/synthesis/T21.trace) | 245 | local or newly generated |
| [build/synthesis/T22.trace](../build/synthesis/T22.trace) | 175 | local or newly generated |
| [build/synthesis/T23.trace](../build/synthesis/T23.trace) | 175 | local or newly generated |
| [build/synthesis/T24.trace](../build/synthesis/T24.trace) | 385 | local or newly generated |
| [build/synthesis/T25.trace](../build/synthesis/T25.trace) | 245 | local or newly generated |
| [build/synthesis/T26.trace](../build/synthesis/T26.trace) | 350 | local or newly generated |
| [build/synthesis/T27.trace](../build/synthesis/T27.trace) | 245 | local or newly generated |
| [build/synthesis/T28.trace](../build/synthesis/T28.trace) | 210 | local or newly generated |
| [build/synthesis/T29.trace](../build/synthesis/T29.trace) | 210 | local or newly generated |
| [build/synthesis/T30.trace](../build/synthesis/T30.trace) | 27020 | local or newly generated |
| [build/synthesis/T31.trace](../build/synthesis/T31.trace) | 140 | local or newly generated |
| [build/synthesis/T32.trace](../build/synthesis/T32.trace) | 140 | local or newly generated |
| [build/synthesis/T33.trace](../build/synthesis/T33.trace) | 210 | local or newly generated |
| [build/synthesis/T34.trace](../build/synthesis/T34.trace) | 140 | local or newly generated |
| [build/synthesis/T35.trace](../build/synthesis/T35.trace) | 280 | local or newly generated |
| [build/synthesis/T36.trace](../build/synthesis/T36.trace) | 1785 | local or newly generated |
| [build/synthesis/T37.trace](../build/synthesis/T37.trace) | 1540 | local or newly generated |
| [build/synthesis/T38.trace](../build/synthesis/T38.trace) | 16730 | local or newly generated |
| [build/synthesis/T39.trace](../build/synthesis/T39.trace) | 735 | local or newly generated |
| [build/synthesis/T40.trace](../build/synthesis/T40.trace) | 175 | local or newly generated |
| [build/synthesis/tb_cpu_handshake-compile.log](../build/synthesis/tb_cpu_handshake-compile.log) | 0 | local or newly generated |
| [build/synthesis/tb_cpu_handshake.log](../build/synthesis/tb_cpu_handshake.log) | 80 | local or newly generated |
| [build/synthesis/tb_interrupt_controller-compile.log](../build/synthesis/tb_interrupt_controller-compile.log) | 0 | local or newly generated |
| [build/synthesis/tb_interrupt_controller.log](../build/synthesis/tb_interrupt_controller.log) | 95 | local or newly generated |
| [build/synthesis/tb_pwm_demo-compile.log](../build/synthesis/tb_pwm_demo-compile.log) | 0 | local or newly generated |
| [build/synthesis/tb_pwm_demo.log](../build/synthesis/tb_pwm_demo.log) | 71 | local or newly generated |
| [build/synthesis/tb_pwm_duty_sweep-compile.log](../build/synthesis/tb_pwm_duty_sweep-compile.log) | 0 | local or newly generated |
| [build/synthesis/tb_pwm_duty_sweep.log](../build/synthesis/tb_pwm_duty_sweep.log) | 503 | local or newly generated |
| [build/synthesis/tb_synth_system-compile.log](../build/synthesis/tb_synth_system-compile.log) | 0 | local or newly generated |
| [build/synthesis/tb_synth_system.log](../build/synthesis/tb_synth_system.log) | 244 | local or newly generated |
| [build/synthesis/tb_uart_gate-compile.log](../build/synthesis/tb_uart_gate-compile.log) | 0 | local or newly generated |
| [build/synthesis/tb_uart_gate.log](../build/synthesis/tb_uart_gate.log) | 128 | local or newly generated |
| [build/synthesis/uart/mapped.json](../build/synthesis/uart/mapped.json) | 162709 | local or newly generated |
| [build/synthesis/uart/mapped.v](../build/synthesis/uart/mapped.v) | 17714 | local or newly generated |
| [build/synthesis/uart/run.ys](../build/synthesis/uart/run.ys) | 273 | local or newly generated |
| [build/synthesis/uart/stat.json](../build/synthesis/uart/stat.json) | 1609 | local or newly generated |
| [build/synthesis/uart/synthesis.log](../build/synthesis/uart/synthesis.log) | 39629 | local or newly generated |
| [build/unit/results.json](../build/unit/results.json) | 1925 | local or newly generated |
| [build/unit/tb_alu.log](../build/unit/tb_alu.log) | 88 | local or newly generated |
| [build/unit/tb_alu_example.log](../build/unit/tb_alu_example.log) | 76 | local or newly generated |
| [build/unit/tb_alu_random.log](../build/unit/tb_alu_random.log) | 1146 | local or newly generated |
| [build/unit/tb_control_unit.log](../build/unit/tb_control_unit.log) | 104 | local or newly generated |
| [build/unit/tb_cpu_handshake.log](../build/unit/tb_cpu_handshake.log) | 85 | local or newly generated |
| [build/unit/tb_data_memory.log](../build/unit/tb_data_memory.log) | 101 | local or newly generated |
| [build/unit/tb_dsd8_interrupt_top.log](../build/unit/tb_dsd8_interrupt_top.log) | 110 | local or newly generated |
| [build/unit/tb_dsd8_top.log](../build/unit/tb_dsd8_top.log) | 140 | local or newly generated |
| [build/unit/tb_flags_reg.log](../build/unit/tb_flags_reg.log) | 95 | local or newly generated |
| [build/unit/tb_instr_decoder.log](../build/unit/tb_instr_decoder.log) | 102 | local or newly generated |
| [build/unit/tb_instr_memory.log](../build/unit/tb_instr_memory.log) | 82 | local or newly generated |
| [build/unit/tb_interrupt_controller.log](../build/unit/tb_interrupt_controller.log) | 100 | local or newly generated |
| [build/unit/tb_io_bus.log](../build/unit/tb_io_bus.log) | 90 | local or newly generated |
| [build/unit/tb_prog_counter.log](../build/unit/tb_prog_counter.log) | 102 | local or newly generated |
| [build/unit/tb_pwm_controller.log](../build/unit/tb_pwm_controller.log) | 91 | local or newly generated |
| [build/unit/tb_pwm_demo.log](../build/unit/tb_pwm_demo.log) | 76 | local or newly generated |
| [build/unit/tb_pwm_duty_sweep.log](../build/unit/tb_pwm_duty_sweep.log) | 514 | local or newly generated |
| [build/unit/tb_register_file.log](../build/unit/tb_register_file.log) | 105 | local or newly generated |
| [build/unit/tb_standard_io.log](../build/unit/tb_standard_io.log) | 321 | local or newly generated |
| [build/unit/tb_standard_optional.log](../build/unit/tb_standard_optional.log) | 151 | local or newly generated |
| [build/unit/tb_uart.log](../build/unit/tb_uart.log) | 139 | local or newly generated |
| [build/unit/tb_uart_echo.log](../build/unit/tb_uart_echo.log) | 255 | local or newly generated |
| [build/viewer/configure.gtkw](../build/viewer/configure.gtkw) | 558 | local or newly generated |
| [build/viewer/configure.tcl](../build/viewer/configure.tcl) | 42 | local or newly generated |
| [build/viewer/fetch.gtkw](../build/viewer/fetch.gtkw) | 336 | local or newly generated |
| [build/viewer/fetch.tcl](../build/viewer/fetch.tcl) | 37 | local or newly generated |
| [build/viewer/pwm.gtkw](../build/viewer/pwm.gtkw) | 355 | local or newly generated |
| [build/viewer/pwm.tcl](../build/viewer/pwm.tcl) | 42 | local or newly generated |
| [build/viewer/tb_dsd8_interrupt_top.vcd](../build/viewer/tb_dsd8_interrupt_top.vcd) | 90261 | local or newly generated |
| [build/viewer/tb_dsd8_T36.vcd](../build/viewer/tb_dsd8_T36.vcd) | 51959 | local or newly generated |
| [build/viewer/tb_dsd8_top.vcd](../build/viewer/tb_dsd8_top.vcd) | 22138 | local or newly generated |
| [build/viewer/tb_interrupt_controller.vcd](../build/viewer/tb_interrupt_controller.vcd) | 14391 | local or newly generated |
| [build/viewer/tb_pwm_demo.vcd](../build/viewer/tb_pwm_demo.vcd) | 8627 | local or newly generated |
| [build/viewer/timers.gtkw](../build/viewer/timers.gtkw) | 573 | local or newly generated |
| [build/viewer/timers.tcl](../build/viewer/timers.tcl) | 41 | local or newly generated |
| [build/viewer/transfer.gtkw](../build/viewer/transfer.gtkw) | 456 | local or newly generated |
| [build/viewer/transfer.tcl](../build/viewer/transfer.tcl) | 42 | local or newly generated |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | 1416 | tracked |
| [conversation_log.md](../conversation_log.md) | 87732 | local or newly generated |
| [DELIVERABLES_SUMMARY.md](../DELIVERABLES_SUMMARY.md) | 4450 | tracked |
| [doc/ASSESSMENT_EVIDENCE_PLAN.md](../doc/ASSESSMENT_EVIDENCE_PLAN.md) | 9752 | tracked |
| [doc/BUG_LOG.md](../doc/BUG_LOG.md) | 3879 | tracked |
| [doc/bug_log_template.md](../doc/bug_log_template.md) | 783 | tracked |
| [doc/DESIGN_REPORT.md](../doc/DESIGN_REPORT.md) | 18567 | tracked |
| [doc/design_report_template.md](../doc/design_report_template.md) | 1813 | tracked |
| [doc/ENGINEERING_REPORT.md](../doc/ENGINEERING_REPORT.md) | 76935 | local or newly generated |
| [doc/interrupt_addon.md](../doc/interrupt_addon.md) | 9280 | tracked |
| [doc/VERIFICATION_REPORT.md](../doc/VERIFICATION_REPORT.md) | 13340 | tracked |
| [doc/verification_report_template.md](../doc/verification_report_template.md) | 1714 | tracked |
| [docs/assets/datapath.svg](../docs/assets/datapath.svg) | 3576 | tracked |
| [docs/assets/engineering/add-detail.png](../docs/assets/engineering/add-detail.png) | 29625 | local or newly generated |
| [docs/assets/engineering/add-gtkw.png](../docs/assets/engineering/add-gtkw.png) | 33344 | local or newly generated |
| [docs/assets/engineering/add.svg](../docs/assets/engineering/add.svg) | 7644 | local or newly generated |
| [docs/assets/engineering/branch-detail.png](../docs/assets/engineering/branch-detail.png) | 31927 | local or newly generated |
| [docs/assets/engineering/branch-gtkw.png](../docs/assets/engineering/branch-gtkw.png) | 35816 | local or newly generated |
| [docs/assets/engineering/branch.svg](../docs/assets/engineering/branch.svg) | 25575 | local or newly generated |
| [docs/assets/engineering/handshake-detail.png](../docs/assets/engineering/handshake-detail.png) | 32079 | local or newly generated |
| [docs/assets/engineering/handshake-gtkw.png](../docs/assets/engineering/handshake-gtkw.png) | 35350 | local or newly generated |
| [docs/assets/engineering/handshake.svg](../docs/assets/engineering/handshake.svg) | 19611 | local or newly generated |
| [docs/assets/engineering/integration-log.svg](../docs/assets/engineering/integration-log.svg) | 1617 | local or newly generated |
| [docs/assets/engineering/io-map.svg](../docs/assets/engineering/io-map.svg) | 1586 | local or newly generated |
| [docs/assets/engineering/ldi-detail.png](../docs/assets/engineering/ldi-detail.png) | 27053 | local or newly generated |
| [docs/assets/engineering/ldi-gtkw.png](../docs/assets/engineering/ldi-gtkw.png) | 31029 | local or newly generated |
| [docs/assets/engineering/ldi.svg](../docs/assets/engineering/ldi.svg) | 7314 | local or newly generated |
| [docs/assets/engineering/manifest.json](../docs/assets/engineering/manifest.json) | 17552 | local or newly generated |
| [docs/assets/engineering/pwm-detail.png](../docs/assets/engineering/pwm-detail.png) | 30773 | local or newly generated |
| [docs/assets/engineering/pwm-gtkw.png](../docs/assets/engineering/pwm-gtkw.png) | 34296 | local or newly generated |
| [docs/assets/engineering/pwm-map.svg](../docs/assets/engineering/pwm-map.svg) | 1577 | local or newly generated |
| [docs/assets/engineering/pwm.svg](../docs/assets/engineering/pwm.svg) | 17176 | local or newly generated |
| [docs/assets/engineering/ram-detail.png](../docs/assets/engineering/ram-detail.png) | 33340 | local or newly generated |
| [docs/assets/engineering/ram-gtkw.png](../docs/assets/engineering/ram-gtkw.png) | 36902 | local or newly generated |
| [docs/assets/engineering/ram.svg](../docs/assets/engineering/ram.svg) | 10836 | local or newly generated |
| [docs/assets/engineering/system.svg](../docs/assets/engineering/system.svg) | 3320 | local or newly generated |
| [docs/assets/engineering/timeline.svg](../docs/assets/engineering/timeline.svg) | 2151 | local or newly generated |
| [docs/assets/engineering/timer-detail.png](../docs/assets/engineering/timer-detail.png) | 26155 | local or newly generated |
| [docs/assets/engineering/timer-gtkw.png](../docs/assets/engineering/timer-gtkw.png) | 30043 | local or newly generated |
| [docs/assets/engineering/timer.svg](../docs/assets/engineering/timer.svg) | 9490 | local or newly generated |
| [docs/assets/engineering/uart-detail.png](../docs/assets/engineering/uart-detail.png) | 26662 | local or newly generated |
| [docs/assets/engineering/uart-gtkw.png](../docs/assets/engineering/uart-gtkw.png) | 30018 | local or newly generated |
| [docs/assets/engineering/uart-map.svg](../docs/assets/engineering/uart-map.svg) | 1614 | local or newly generated |
| [docs/assets/engineering/uart.svg](../docs/assets/engineering/uart.svg) | 71953 | local or newly generated |
| [docs/assets/engineering.css](../docs/assets/engineering.css) | 4235 | local or newly generated |
| [docs/assets/fsm.svg](../docs/assets/fsm.svg) | 1878 | tracked |
| [docs/assets/peripherals.svg](../docs/assets/peripherals.svg) | 2296 | tracked |
| [docs/assets/physical.svg](../docs/assets/physical.svg) | 985 | tracked |
| [docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx](../docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx) | 417202 | tracked |
| [docs/assets/report.css](../docs/assets/report.css) | 5632 | tracked |
| [docs/assets/synthesis/dsd8_cpu.svg](../docs/assets/synthesis/dsd8_cpu.svg) | 3149 | tracked |
| [docs/assets/synthesis/dsd8_interrupt_top.svg](../docs/assets/synthesis/dsd8_interrupt_top.svg) | 5880 | tracked |
| [docs/assets/synthesis/dsd8_uart_top.svg](../docs/assets/synthesis/dsd8_uart_top.svg) | 4522 | tracked |
| [docs/assets/synthesis/interrupt_controller.svg](../docs/assets/synthesis/interrupt_controller.svg) | 931 | tracked |
| [docs/assets/synthesis/io_bus.svg](../docs/assets/synthesis/io_bus.svg) | 1221 | tracked |
| [docs/assets/synthesis/pwm_controller.svg](../docs/assets/synthesis/pwm_controller.svg) | 1565 | tracked |
| [docs/assets/synthesis/system-gate.svg](../docs/assets/synthesis/system-gate.svg) | 18802 | tracked |
| [docs/assets/synthesis/uart.svg](../docs/assets/synthesis/uart.svg) | 867 | tracked |
| [docs/assets/waveforms/add.svg](../docs/assets/waveforms/add.svg) | 8346 | tracked |
| [docs/assets/waveforms/alu.svg](../docs/assets/waveforms/alu.svg) | 17354 | tracked |
| [docs/assets/waveforms/branch_loop.svg](../docs/assets/waveforms/branch_loop.svg) | 53156 | tracked |
| [docs/assets/waveforms/concurrent-pwm.svg](../docs/assets/waveforms/concurrent-pwm.svg) | 63628 | tracked |
| [docs/assets/waveforms/configure-gtkw.png](../docs/assets/waveforms/configure-gtkw.png) | 31661 | tracked |
| [docs/assets/waveforms/configure.svg](../docs/assets/waveforms/configure.svg) | 15048 | tracked |
| [docs/assets/waveforms/control.svg](../docs/assets/waveforms/control.svg) | 13769 | tracked |
| [docs/assets/waveforms/decode.svg](../docs/assets/waveforms/decode.svg) | 14661 | tracked |
| [docs/assets/waveforms/disable.svg](../docs/assets/waveforms/disable.svg) | 5747 | tracked |
| [docs/assets/waveforms/fetch-gtkw.png](../docs/assets/waveforms/fetch-gtkw.png) | 34138 | tracked |
| [docs/assets/waveforms/fetch.svg](../docs/assets/waveforms/fetch.svg) | 15917 | tracked |
| [docs/assets/waveforms/flags.svg](../docs/assets/waveforms/flags.svg) | 4505 | tracked |
| [docs/assets/waveforms/halt.svg](../docs/assets/waveforms/halt.svg) | 10658 | tracked |
| [docs/assets/waveforms/io.svg](../docs/assets/waveforms/io.svg) | 6737 | tracked |
| [docs/assets/waveforms/ldi.svg](../docs/assets/waveforms/ldi.svg) | 6750 | tracked |
| [docs/assets/waveforms/live.svg](../docs/assets/waveforms/live.svg) | 15697 | tracked |
| [docs/assets/waveforms/manifest.json](../docs/assets/waveforms/manifest.json) | 17274 | tracked |
| [docs/assets/waveforms/memory.svg](../docs/assets/waveforms/memory.svg) | 16366 | tracked |
| [docs/assets/waveforms/pc.svg](../docs/assets/waveforms/pc.svg) | 6030 | tracked |
| [docs/assets/waveforms/poll.svg](../docs/assets/waveforms/poll.svg) | 17256 | tracked |
| [docs/assets/waveforms/priority.svg](../docs/assets/waveforms/priority.svg) | 12803 | tracked |
| [docs/assets/waveforms/pwm-duty-0.svg](../docs/assets/waveforms/pwm-duty-0.svg) | 48235 | tracked |
| [docs/assets/waveforms/pwm-duty-128.svg](../docs/assets/waveforms/pwm-duty-128.svg) | 48425 | tracked |
| [docs/assets/waveforms/pwm-duty-191.svg](../docs/assets/waveforms/pwm-duty-191.svg) | 48427 | tracked |
| [docs/assets/waveforms/pwm-duty-255.svg](../docs/assets/waveforms/pwm-duty-255.svg) | 48251 | tracked |
| [docs/assets/waveforms/pwm-duty-64.svg](../docs/assets/waveforms/pwm-duty-64.svg) | 48423 | tracked |
| [docs/assets/waveforms/pwm-gtkw.png](../docs/assets/waveforms/pwm-gtkw.png) | 30327 | tracked |
| [docs/assets/waveforms/pwm.svg](../docs/assets/waveforms/pwm.svg) | 19726 | tracked |
| [docs/assets/waveforms/ram.svg](../docs/assets/waveforms/ram.svg) | 10911 | tracked |
| [docs/assets/waveforms/response.svg](../docs/assets/waveforms/response.svg) | 6771 | tracked |
| [docs/assets/waveforms/rf.svg](../docs/assets/waveforms/rf.svg) | 13752 | tracked |
| [docs/assets/waveforms/rom.svg](../docs/assets/waveforms/rom.svg) | 3277 | tracked |
| [docs/assets/waveforms/screenshots.json](../docs/assets/waveforms/screenshots.json) | 3757 | tracked |
| [docs/assets/waveforms/tb_alu.vcd.gz](../docs/assets/waveforms/tb_alu.vcd.gz) | 1190 | tracked |
| [docs/assets/waveforms/tb_control_unit.vcd.gz](../docs/assets/waveforms/tb_control_unit.vcd.gz) | 4243 | tracked |
| [docs/assets/waveforms/tb_cpu_handshake.vcd.gz](../docs/assets/waveforms/tb_cpu_handshake.vcd.gz) | 2707 | tracked |
| [docs/assets/waveforms/tb_data_memory.vcd.gz](../docs/assets/waveforms/tb_data_memory.vcd.gz) | 9446 | tracked |
| [docs/assets/waveforms/tb_dsd8_compare_loop.vcd.gz](../docs/assets/waveforms/tb_dsd8_compare_loop.vcd.gz) | 4294 | tracked |
| [docs/assets/waveforms/tb_dsd8_interrupt_top.vcd.gz](../docs/assets/waveforms/tb_dsd8_interrupt_top.vcd.gz) | 15490 | tracked |
| [docs/assets/waveforms/tb_dsd8_T26.vcd.gz](../docs/assets/waveforms/tb_dsd8_T26.vcd.gz) | 3775 | tracked |
| [docs/assets/waveforms/tb_dsd8_T36.vcd.gz](../docs/assets/waveforms/tb_dsd8_T36.vcd.gz) | 6825 | tracked |
| [docs/assets/waveforms/tb_dsd8_top.vcd.gz](../docs/assets/waveforms/tb_dsd8_top.vcd.gz) | 5196 | tracked |
| [docs/assets/waveforms/tb_dsd8_top_bubblesort.vcd.gz](../docs/assets/waveforms/tb_dsd8_top_bubblesort.vcd.gz) | 38084 | tracked |
| [docs/assets/waveforms/tb_dsd8_top_multiply.vcd.gz](../docs/assets/waveforms/tb_dsd8_top_multiply.vcd.gz) | 7108 | tracked |
| [docs/assets/waveforms/tb_dsd8_top_popcount.vcd.gz](../docs/assets/waveforms/tb_dsd8_top_popcount.vcd.gz) | 7005 | tracked |
| [docs/assets/waveforms/tb_dsd8_top_T34.vcd.gz](../docs/assets/waveforms/tb_dsd8_top_T34.vcd.gz) | 3387 | tracked |
| [docs/assets/waveforms/tb_flags_reg.vcd.gz](../docs/assets/waveforms/tb_flags_reg.vcd.gz) | 471 | tracked |
| [docs/assets/waveforms/tb_instr_decoder.vcd.gz](../docs/assets/waveforms/tb_instr_decoder.vcd.gz) | 753 | tracked |
| [docs/assets/waveforms/tb_instr_memory.vcd.gz](../docs/assets/waveforms/tb_instr_memory.vcd.gz) | 535 | tracked |
| [docs/assets/waveforms/tb_interrupt_controller.vcd.gz](../docs/assets/waveforms/tb_interrupt_controller.vcd.gz) | 2725 | tracked |
| [docs/assets/waveforms/tb_io_bus.vcd.gz](../docs/assets/waveforms/tb_io_bus.vcd.gz) | 715 | tracked |
| [docs/assets/waveforms/tb_prog_counter.vcd.gz](../docs/assets/waveforms/tb_prog_counter.vcd.gz) | 548 | tracked |
| [docs/assets/waveforms/tb_pwm_controller.vcd.gz](../docs/assets/waveforms/tb_pwm_controller.vcd.gz) | 760336 | tracked |
| [docs/assets/waveforms/tb_pwm_demo.vcd.gz](../docs/assets/waveforms/tb_pwm_demo.vcd.gz) | 2099 | tracked |
| [docs/assets/waveforms/tb_pwm_duty_sweep.vcd.gz](../docs/assets/waveforms/tb_pwm_duty_sweep.vcd.gz) | 20995 | tracked |
| [docs/assets/waveforms/tb_register_file.vcd.gz](../docs/assets/waveforms/tb_register_file.vcd.gz) | 952 | tracked |
| [docs/assets/waveforms/timers-gtkw.png](../docs/assets/waveforms/timers-gtkw.png) | 33398 | tracked |
| [docs/assets/waveforms/timers.svg](../docs/assets/waveforms/timers.svg) | 17213 | tracked |
| [docs/assets/waveforms/transfer-gtkw.png](../docs/assets/waveforms/transfer-gtkw.png) | 33854 | tracked |
| [docs/assets/waveforms/transfer.svg](../docs/assets/waveforms/transfer.svg) | 10995 | tracked |
| [docs/assets/waveforms/viva-add.svg](../docs/assets/waveforms/viva-add.svg) | 19473 | tracked |
| [docs/assets/waveforms/viva-add.vcd.gz](../docs/assets/waveforms/viva-add.vcd.gz) | 3364 | tracked |
| [docs/assets/waveforms/viva-loop.vcd.gz](../docs/assets/waveforms/viva-loop.vcd.gz) | 4567 | tracked |
| [docs/BUG_HISTORY.md](../docs/BUG_HISTORY.md) | 10518 | tracked |
| [docs/CLOCK_LEVEL_ENGINEERING.md](../docs/CLOCK_LEVEL_ENGINEERING.md) | 16617 | tracked |
| [docs/compliance.html](../docs/compliance.html) | 6012 | tracked |
| [docs/CONFORMANCE_REPORT.md](../docs/CONFORMANCE_REPORT.md) | 5183 | tracked |
| [docs/CROSS_TEAM.md](../docs/CROSS_TEAM.md) | 2979 | tracked |
| [docs/cycles.html](../docs/cycles.html) | 67014 | tracked |
| [docs/DEMONSTRATIONS.md](../docs/DEMONSTRATIONS.md) | 3579 | tracked |
| [docs/DOCUMENTATION_BUILD.md](../docs/DOCUMENTATION_BUILD.md) | 3813 | local or newly generated |
| [docs/DOCUMENTATION_PLAN.md](../docs/DOCUMENTATION_PLAN.md) | 3753 | local or newly generated |
| [docs/DOCUMENTATION_UPDATE_SUMMARY.md](../docs/DOCUMENTATION_UPDATE_SUMMARY.md) | 7228 | local or newly generated |
| [docs/engineering.html](../docs/engineering.html) | 101505 | local or newly generated |
| [docs/evidence/alu-coverage.txt](../docs/evidence/alu-coverage.txt) | 1043 | tracked |
| [docs/evidence/baseline-traces.zip](../docs/evidence/baseline-traces.zip) | 13426 | tracked |
| [docs/evidence/clock-cycles.md](../docs/evidence/clock-cycles.md) | 41579 | tracked |
| [docs/evidence/clock-level.json](../docs/evidence/clock-level.json) | 250046 | tracked |
| [docs/evidence/compare_loop-capture.log](../docs/evidence/compare_loop-capture.log) | 282 | tracked |
| [docs/evidence/compare_loop.reference.trace](../docs/evidence/compare_loop.reference.trace) | 544 | tracked |
| [docs/evidence/compare_loop.state.json](../docs/evidence/compare_loop.state.json) | 316 | tracked |
| [docs/evidence/compare_loop.trace](../docs/evidence/compare_loop.trace) | 544 | tracked |
| [docs/evidence/documentation/docs-assets-presentation-TriSync_DSD8_Final_Viva.md](../docs/evidence/documentation/docs-assets-presentation-TriSync_DSD8_Final_Viva.md) | 16071 | local or newly generated |
| [docs/evidence/documentation/docs-reference-DSD-8_Processor_Interrupt_System.md](../docs/evidence/documentation/docs-reference-DSD-8_Processor_Interrupt_System.md) | 23922 | local or newly generated |
| [docs/evidence/documentation/docs-reference-DSD8_Architecture_and_Toolchain_Guide.md](../docs/evidence/documentation/docs-reference-DSD8_Architecture_and_Toolchain_Guide.md) | 50516 | local or newly generated |
| [docs/evidence/documentation/docs-reference-DSD8_PWM_Project_Presentation.md](../docs/evidence/documentation/docs-reference-DSD8_PWM_Project_Presentation.md) | 12004 | local or newly generated |
| [docs/evidence/execution.json](../docs/evidence/execution.json) | 5232 | tracked |
| [docs/evidence/external-repositories.json](../docs/evidence/external-repositories.json) | 53199 | tracked |
| [docs/evidence/ldi_add-capture.log](../docs/evidence/ldi_add-capture.log) | 276 | tracked |
| [docs/evidence/negative-controls.txt](../docs/evidence/negative-controls.txt) | 1789 | tracked |
| [docs/evidence/partner-haq-flags.json](../docs/evidence/partner-haq-flags.json) | 932 | tracked |
| [docs/evidence/partner-haq-flags.log](../docs/evidence/partner-haq-flags.log) | 83 | tracked |
| [docs/evidence/performance.json](../docs/evidence/performance.json) | 3063 | tracked |
| [docs/evidence/pwm-duty-sweep.json](../docs/evidence/pwm-duty-sweep.json) | 882 | tracked |
| [docs/evidence/pwm.json](../docs/evidence/pwm.json) | 1044 | tracked |
| [docs/evidence/regression.log](../docs/evidence/regression.log) | 3229 | tracked |
| [docs/evidence/results.json](../docs/evidence/results.json) | 10798 | tracked |
| [docs/evidence/smoke-io.tsv](../docs/evidence/smoke-io.tsv) | 742 | tracked |
| [docs/evidence/spec/C24.vcd.gz](../docs/evidence/spec/C24.vcd.gz) | 8192 | tracked |
| [docs/evidence/spec/C25.vcd.gz](../docs/evidence/spec/C25.vcd.gz) | 7961 | tracked |
| [docs/evidence/spec/C29.vcd.gz](../docs/evidence/spec/C29.vcd.gz) | 26527 | tracked |
| [docs/evidence/spec/C34.vcd.gz](../docs/evidence/spec/C34.vcd.gz) | 136948 | tracked |
| [docs/evidence/spec/C35.vcd.gz](../docs/evidence/spec/C35.vcd.gz) | 5383 | tracked |
| [docs/evidence/spec/C36.vcd.gz](../docs/evidence/spec/C36.vcd.gz) | 8135 | tracked |
| [docs/evidence/spec/C37.vcd.gz](../docs/evidence/spec/C37.vcd.gz) | 7957 | tracked |
| [docs/evidence/spec/C39.vcd.gz](../docs/evidence/spec/C39.vcd.gz) | 14534 | tracked |
| [docs/evidence/spec/C40.vcd.gz](../docs/evidence/spec/C40.vcd.gz) | 17165 | tracked |
| [docs/evidence/spec/coexistence.svg](../docs/evidence/spec/coexistence.svg) | 48261 | tracked |
| [docs/evidence/spec/command-1.log](../docs/evidence/spec/command-1.log) | 3463 | tracked |
| [docs/evidence/spec/command-2.log](../docs/evidence/spec/command-2.log) | 12 | tracked |
| [docs/evidence/spec/command-3.log](../docs/evidence/spec/command-3.log) | 2054 | tracked |
| [docs/evidence/spec/command-4.log](../docs/evidence/spec/command-4.log) | 47 | tracked |
| [docs/evidence/spec/command-5.log](../docs/evidence/spec/command-5.log) | 104 | tracked |
| [docs/evidence/spec/command-6.log](../docs/evidence/spec/command-6.log) | 962 | tracked |
| [docs/evidence/spec/contracts.zip](../docs/evidence/spec/contracts.zip) | 115234 | tracked |
| [docs/evidence/spec/current-transfer.svg](../docs/evidence/spec/current-transfer.svg) | 18307 | tracked |
| [docs/evidence/spec/current.json](../docs/evidence/spec/current.json) | 80082 | tracked |
| [docs/evidence/spec/results.json](../docs/evidence/spec/results.json) | 22281 | tracked |
| [docs/evidence/spec/standard-io.svg](../docs/evidence/spec/standard-io.svg) | 297566 | tracked |
| [docs/evidence/spec/tb_dsd8_interrupt_top.log](../docs/evidence/spec/tb_dsd8_interrupt_top.log) | 249 | tracked |
| [docs/evidence/spec/tb_dsd8_interrupt_top.vcd.gz](../docs/evidence/spec/tb_dsd8_interrupt_top.vcd.gz) | 16727 | tracked |
| [docs/evidence/spec/tb_dsd8_top_bubblesort.log](../docs/evidence/spec/tb_dsd8_top_bubblesort.log) | 285 | tracked |
| [docs/evidence/spec/tb_dsd8_top_bubblesort.vcd.gz](../docs/evidence/spec/tb_dsd8_top_bubblesort.vcd.gz) | 43867 | tracked |
| [docs/evidence/spec/tb_dsd8_top_compare_loop.log](../docs/evidence/spec/tb_dsd8_top_compare_loop.log) | 282 | tracked |
| [docs/evidence/spec/tb_dsd8_top_compare_loop.vcd.gz](../docs/evidence/spec/tb_dsd8_top_compare_loop.vcd.gz) | 5219 | tracked |
| [docs/evidence/spec/tb_dsd8_top_ldi_add.log](../docs/evidence/spec/tb_dsd8_top_ldi_add.log) | 276 | tracked |
| [docs/evidence/spec/tb_dsd8_top_ldi_add.vcd.gz](../docs/evidence/spec/tb_dsd8_top_ldi_add.vcd.gz) | 3898 | tracked |
| [docs/evidence/spec/tb_dsd8_top_multiply.log](../docs/evidence/spec/tb_dsd8_top_multiply.log) | 280 | tracked |
| [docs/evidence/spec/tb_dsd8_top_multiply.vcd.gz](../docs/evidence/spec/tb_dsd8_top_multiply.vcd.gz) | 8138 | tracked |
| [docs/evidence/spec/tb_dsd8_top_popcount.log](../docs/evidence/spec/tb_dsd8_top_popcount.log) | 280 | tracked |
| [docs/evidence/spec/tb_dsd8_top_popcount.vcd.gz](../docs/evidence/spec/tb_dsd8_top_popcount.vcd.gz) | 7959 | tracked |
| [docs/evidence/spec/tb_dsd8_top_T34.log](../docs/evidence/spec/tb_dsd8_top_T34.log) | 272 | tracked |
| [docs/evidence/spec/tb_dsd8_top_T34.vcd.gz](../docs/evidence/spec/tb_dsd8_top_T34.vcd.gz) | 3948 | tracked |
| [docs/evidence/spec/tb_dsd8_top_walkthrough.log](../docs/evidence/spec/tb_dsd8_top_walkthrough.log) | 281 | tracked |
| [docs/evidence/spec/tb_dsd8_top_walkthrough.vcd.gz](../docs/evidence/spec/tb_dsd8_top_walkthrough.vcd.gz) | 5801 | tracked |
| [docs/evidence/spec/tb_pwm_demo.log](../docs/evidence/spec/tb_pwm_demo.log) | 205 | tracked |
| [docs/evidence/spec/tb_pwm_demo.vcd.gz](../docs/evidence/spec/tb_pwm_demo.vcd.gz) | 2100 | tracked |
| [docs/evidence/spec/tb_pwm_duty_sweep.log](../docs/evidence/spec/tb_pwm_duty_sweep.log) | 511 | tracked |
| [docs/evidence/spec/tb_pwm_duty_sweep.vcd.gz](../docs/evidence/spec/tb_pwm_duty_sweep.vcd.gz) | 20997 | tracked |
| [docs/evidence/spec/tb_standard_io.log](../docs/evidence/spec/tb_standard_io.log) | 453 | tracked |
| [docs/evidence/spec/tb_standard_io.vcd.gz](../docs/evidence/spec/tb_standard_io.vcd.gz) | 63985 | tracked |
| [docs/evidence/spec/tb_standard_optional.log](../docs/evidence/spec/tb_standard_optional.log) | 289 | tracked |
| [docs/evidence/spec/tb_standard_optional.vcd.gz](../docs/evidence/spec/tb_standard_optional.vcd.gz) | 8124 | tracked |
| [docs/evidence/spec/tb_uart.log](../docs/evidence/spec/tb_uart.log) | 264 | tracked |
| [docs/evidence/spec/tb_uart.vcd.gz](../docs/evidence/spec/tb_uart.vcd.gz) | 153596 | tracked |
| [docs/evidence/spec/tb_uart_echo.log](../docs/evidence/spec/tb_uart_echo.log) | 385 | tracked |
| [docs/evidence/spec/tb_uart_echo.vcd.gz](../docs/evidence/spec/tb_uart_echo.vcd.gz) | 17162 | tracked |
| [docs/evidence/spec/uart-echo.svg](../docs/evidence/spec/uart-echo.svg) | 118254 | tracked |
| [docs/evidence/spec/unit-tb_alu.log](../docs/evidence/spec/unit-tb_alu.log) | 88 | tracked |
| [docs/evidence/spec/unit-tb_alu_example.log](../docs/evidence/spec/unit-tb_alu_example.log) | 76 | tracked |
| [docs/evidence/spec/unit-tb_alu_random.log](../docs/evidence/spec/unit-tb_alu_random.log) | 1146 | tracked |
| [docs/evidence/spec/unit-tb_control_unit.log](../docs/evidence/spec/unit-tb_control_unit.log) | 104 | tracked |
| [docs/evidence/spec/unit-tb_cpu_handshake.log](../docs/evidence/spec/unit-tb_cpu_handshake.log) | 85 | tracked |
| [docs/evidence/spec/unit-tb_data_memory.log](../docs/evidence/spec/unit-tb_data_memory.log) | 101 | tracked |
| [docs/evidence/spec/unit-tb_dsd8_interrupt_top.log](../docs/evidence/spec/unit-tb_dsd8_interrupt_top.log) | 110 | tracked |
| [docs/evidence/spec/unit-tb_dsd8_top.log](../docs/evidence/spec/unit-tb_dsd8_top.log) | 140 | tracked |
| [docs/evidence/spec/unit-tb_flags_reg.log](../docs/evidence/spec/unit-tb_flags_reg.log) | 95 | tracked |
| [docs/evidence/spec/unit-tb_instr_decoder.log](../docs/evidence/spec/unit-tb_instr_decoder.log) | 102 | tracked |
| [docs/evidence/spec/unit-tb_instr_memory.log](../docs/evidence/spec/unit-tb_instr_memory.log) | 82 | tracked |
| [docs/evidence/spec/unit-tb_interrupt_controller.log](../docs/evidence/spec/unit-tb_interrupt_controller.log) | 100 | tracked |
| [docs/evidence/spec/unit-tb_io_bus.log](../docs/evidence/spec/unit-tb_io_bus.log) | 90 | tracked |
| [docs/evidence/spec/unit-tb_prog_counter.log](../docs/evidence/spec/unit-tb_prog_counter.log) | 102 | tracked |
| [docs/evidence/spec/unit-tb_pwm_controller.log](../docs/evidence/spec/unit-tb_pwm_controller.log) | 91 | tracked |
| [docs/evidence/spec/unit-tb_pwm_demo.log](../docs/evidence/spec/unit-tb_pwm_demo.log) | 76 | tracked |
| [docs/evidence/spec/unit-tb_pwm_duty_sweep.log](../docs/evidence/spec/unit-tb_pwm_duty_sweep.log) | 514 | tracked |
| [docs/evidence/spec/unit-tb_register_file.log](../docs/evidence/spec/unit-tb_register_file.log) | 105 | tracked |
| [docs/evidence/spec/unit-tb_standard_io.log](../docs/evidence/spec/unit-tb_standard_io.log) | 321 | tracked |
| [docs/evidence/spec/unit-tb_standard_optional.log](../docs/evidence/spec/unit-tb_standard_optional.log) | 151 | tracked |
| [docs/evidence/spec/unit-tb_uart.log](../docs/evidence/spec/unit-tb_uart.log) | 139 | tracked |
| [docs/evidence/spec/unit-tb_uart_echo.log](../docs/evidence/spec/unit-tb_uart_echo.log) | 255 | tracked |
| [docs/evidence/synthesis/dsd8_cpu-stat.json](../docs/evidence/synthesis/dsd8_cpu-stat.json) | 6034 | tracked |
| [docs/evidence/synthesis/dsd8_cpu.json.gz](../docs/evidence/synthesis/dsd8_cpu.json.gz) | 99852 | tracked |
| [docs/evidence/synthesis/dsd8_cpu.log.gz](../docs/evidence/synthesis/dsd8_cpu.log.gz) | 32812 | tracked |
| [docs/evidence/synthesis/dsd8_cpu.v.gz](../docs/evidence/synthesis/dsd8_cpu.v.gz) | 49746 | tracked |
| [docs/evidence/synthesis/dsd8_interrupt_top-stat.json](../docs/evidence/synthesis/dsd8_interrupt_top-stat.json) | 11118 | tracked |
| [docs/evidence/synthesis/dsd8_interrupt_top.json.gz](../docs/evidence/synthesis/dsd8_interrupt_top.json.gz) | 165711 | tracked |
| [docs/evidence/synthesis/dsd8_interrupt_top.log.gz](../docs/evidence/synthesis/dsd8_interrupt_top.log.gz) | 51093 | tracked |
| [docs/evidence/synthesis/dsd8_interrupt_top.v.gz](../docs/evidence/synthesis/dsd8_interrupt_top.v.gz) | 78658 | tracked |
| [docs/evidence/synthesis/dsd8_uart_top-stat.json](../docs/evidence/synthesis/dsd8_uart_top-stat.json) | 8941 | tracked |
| [docs/evidence/synthesis/dsd8_uart_top.json.gz](../docs/evidence/synthesis/dsd8_uart_top.json.gz) | 117863 | tracked |
| [docs/evidence/synthesis/dsd8_uart_top.log.gz](../docs/evidence/synthesis/dsd8_uart_top.log.gz) | 40935 | tracked |
| [docs/evidence/synthesis/dsd8_uart_top.v.gz](../docs/evidence/synthesis/dsd8_uart_top.v.gz) | 59047 | tracked |
| [docs/evidence/synthesis/gate-traces.zip](../docs/evidence/synthesis/gate-traces.zip) | 13277 | tracked |
| [docs/evidence/synthesis/interrupt_controller-stat.json](../docs/evidence/synthesis/interrupt_controller-stat.json) | 1560 | tracked |
| [docs/evidence/synthesis/interrupt_controller.json.gz](../docs/evidence/synthesis/interrupt_controller.json.gz) | 21418 | tracked |
| [docs/evidence/synthesis/interrupt_controller.log.gz](../docs/evidence/synthesis/interrupt_controller.log.gz) | 5418 | tracked |
| [docs/evidence/synthesis/interrupt_controller.v.gz](../docs/evidence/synthesis/interrupt_controller.v.gz) | 9879 | tracked |
| [docs/evidence/synthesis/io_bus-stat.json](../docs/evidence/synthesis/io_bus-stat.json) | 2656 | tracked |
| [docs/evidence/synthesis/io_bus.json.gz](../docs/evidence/synthesis/io_bus.json.gz) | 17679 | tracked |
| [docs/evidence/synthesis/io_bus.log.gz](../docs/evidence/synthesis/io_bus.log.gz) | 9069 | tracked |
| [docs/evidence/synthesis/io_bus.v.gz](../docs/evidence/synthesis/io_bus.v.gz) | 7587 | tracked |
| [docs/evidence/synthesis/pwm_controller-stat.json](../docs/evidence/synthesis/pwm_controller-stat.json) | 2293 | tracked |
| [docs/evidence/synthesis/pwm_controller.json.gz](../docs/evidence/synthesis/pwm_controller.json.gz) | 19698 | tracked |
| [docs/evidence/synthesis/pwm_controller.log.gz](../docs/evidence/synthesis/pwm_controller.log.gz) | 5966 | tracked |
| [docs/evidence/synthesis/pwm_controller.v.gz](../docs/evidence/synthesis/pwm_controller.v.gz) | 8339 | tracked |
| [docs/evidence/synthesis/rom-before.json](../docs/evidence/synthesis/rom-before.json) | 270 | tracked |
| [docs/evidence/synthesis/rom-before.log](../docs/evidence/synthesis/rom-before.log) | 4958 | tracked |
| [docs/evidence/synthesis/rom-zero-init.log](../docs/evidence/synthesis/rom-zero-init.log) | 275 | tracked |
| [docs/evidence/synthesis/summary.json](../docs/evidence/synthesis/summary.json) | 27834 | tracked |
| [docs/evidence/synthesis/system-gate.vcd.gz](../docs/evidence/synthesis/system-gate.vcd.gz) | 89561 | tracked |
| [docs/evidence/synthesis/uart-stat.json](../docs/evidence/synthesis/uart-stat.json) | 1662 | tracked |
| [docs/evidence/synthesis/uart.json.gz](../docs/evidence/synthesis/uart.json.gz) | 6953 | tracked |
| [docs/evidence/synthesis/uart.log.gz](../docs/evidence/synthesis/uart.log.gz) | 5548 | tracked |
| [docs/evidence/synthesis/uart.v.gz](../docs/evidence/synthesis/uart.v.gz) | 3147 | tracked |
| [docs/evidence/walkthrough.trace](../docs/evidence/walkthrough.trace) | 476 | tracked |
| [docs/execution.html](../docs/execution.html) | 11697 | tracked |
| [docs/FINAL_HANDOFF.md](../docs/FINAL_HANDOFF.md) | 8012 | tracked |
| [docs/FINAL_PRESENTATION_NOTES.md](../docs/FINAL_PRESENTATION_NOTES.md) | 17240 | tracked |
| [docs/FINAL_PROJECT_AUDIT.md](../docs/FINAL_PROJECT_AUDIT.md) | 13012 | tracked |
| [docs/FINAL_SPEC_COMPLIANCE_MATRIX.md](../docs/FINAL_SPEC_COMPLIANCE_MATRIX.md) | 25958 | tracked |
| [docs/FINAL_SUBMISSION_CHECKLIST.md](../docs/FINAL_SUBMISSION_CHECKLIST.md) | 5543 | tracked |
| [docs/GROUP_COMPARISON.md](../docs/GROUP_COMPARISON.md) | 6546 | tracked |
| [docs/handoff.html](../docs/handoff.html) | 13729 | tracked |
| [docs/IMPLEMENTATION_AUDIT.md](../docs/IMPLEMENTATION_AUDIT.md) | 15380 | tracked |
| [docs/index.html](../docs/index.html) | 22044 | tracked |
| [docs/modules.html](../docs/modules.html) | 28643 | tracked |
| [docs/PARTNER_REVIEW_PACKET.md](../docs/PARTNER_REVIEW_PACKET.md) | 2500 | tracked |
| [docs/PROFESSOR_AUDIO_REQUIREMENTS.md](../docs/PROFESSOR_AUDIO_REQUIREMENTS.md) | 3547 | tracked |
| [docs/PUBLICATION.md](../docs/PUBLICATION.md) | 10191 | tracked |
| [docs/PULL_REQUEST_BODY.md](../docs/PULL_REQUEST_BODY.md) | 4435 | tracked |
| [docs/reference/DSD-8_Processor_Interrupt_System.pptx](../docs/reference/DSD-8_Processor_Interrupt_System.pptx) | 138635 | tracked |
| [docs/reference/DSD8_Architecture_and_Toolchain_Guide.pptx](../docs/reference/DSD8_Architecture_and_Toolchain_Guide.pptx) | 310515 | tracked |
| [docs/reference/DSD8_PWM_Project_Presentation.pptx](../docs/reference/DSD8_PWM_Project_Presentation.pptx) | 69837 | tracked |
| [docs/reference/DSD8_TECHNICAL_VIVA_GUIDE.md](../docs/reference/DSD8_TECHNICAL_VIVA_GUIDE.md) | 26697 | tracked |
| [docs/reference/FACULTY_README_2026-12-03.md](../docs/reference/FACULTY_README_2026-12-03.md) | 43943 | tracked |
| [docs/reference/FINAL_PRESENTATION_GUIDE.md](../docs/reference/FINAL_PRESENTATION_GUIDE.md) | 8984 | tracked |
| [docs/reference/FINAL_PROJECT_COMPLETION_REPORT.md](../docs/reference/FINAL_PROJECT_COMPLETION_REPORT.md) | 9849 | tracked |
| [docs/reference/guide_ppt_text.txt](../docs/reference/guide_ppt_text.txt) | 48525 | local or newly generated |
| [docs/reference/Interrupt_Implementation_Roadmap.md](../docs/reference/Interrupt_Implementation_Roadmap.md) | 23214 | tracked |
| [docs/reference/interrupt_ppt_text.txt](../docs/reference/interrupt_ppt_text.txt) | 23349 | local or newly generated |
| [docs/reference/Interrupt_Quick_Reference.md](../docs/reference/Interrupt_Quick_Reference.md) | 15264 | tracked |
| [docs/reference/kickoff_text.txt](../docs/reference/kickoff_text.txt) | 22558 | local or newly generated |
| [docs/reference/PWM_TECHNICAL_DEFENCE_GUIDE.md](../docs/reference/PWM_TECHNICAL_DEFENCE_GUIDE.md) | 17848 | tracked |
| [docs/reference/spec_text.txt](../docs/reference/spec_text.txt) | 60546 | local or newly generated |
| [docs/reference/START_HERE_Interrupt_Addon.md](../docs/reference/START_HERE_Interrupt_Addon.md) | 11818 | tracked |
| [docs/reference/Timer_Counter_Interrupt_Specification.md](../docs/reference/Timer_Counter_Interrupt_Specification.md) | 43347 | tracked |
| [docs/reports/engineering-validation.json](../docs/reports/engineering-validation.json) | 5297 | local or newly generated |
| [docs/reports/TrySync_Design_Report.pdf](../docs/reports/TrySync_Design_Report.pdf) | 283774 | tracked |
| [docs/reports/TrySync_Engineering_Report.pdf](../docs/reports/TrySync_Engineering_Report.pdf) | 1639188 | local or newly generated |
| [docs/reports/TrySync_Verification_Report.pdf](../docs/reports/TrySync_Verification_Report.pdf) | 15595 | tracked |
| [docs/reports/validation.json](../docs/reports/validation.json) | 2617 | tracked |
| [docs/results.html](../docs/results.html) | 16772 | tracked |
| [docs/review.html](../docs/review.html) | 7090 | local or newly generated |
| [docs/STANDARD_IO.md](../docs/STANDARD_IO.md) | 5858 | tracked |
| [docs/SYNTHESIS.md](../docs/SYNTHESIS.md) | 8746 | tracked |
| [docs/TEAM.md](../docs/TEAM.md) | 3818 | tracked |
| [docs/TESTBENCH_STRATEGY.md](../docs/TESTBENCH_STRATEGY.md) | 3887 | local or newly generated |
| [docs/VIDEO.md](../docs/VIDEO.md) | 9203 | tracked |
| [docs/viva/ABDUL_WASIA.md](../docs/viva/ABDUL_WASIA.md) | 1710 | tracked |
| [docs/viva/FAROOQ_AHMED.md](../docs/viva/FAROOQ_AHMED.md) | 1510 | tracked |
| [docs/viva/MUHAMMAD_ZUHAIB.md](../docs/viva/MUHAMMAD_ZUHAIB.md) | 1587 | tracked |
| [docs/viva/SYSTEM_ANSWERS.md](../docs/viva/SYSTEM_ANSWERS.md) | 5460 | tracked |
| [DSD-8 Processor Project Kickoff.pdf](../DSD-8%20Processor%20Project%20Kickoff.pdf) | 10801519 | tracked |
| [DSD8-Processor-Project-Specification.pdf](../DSD8-Processor-Project-Specification.pdf) | 296252 | tracked |
| [DSD8_Interactive_Processor_Simulator.html](../DSD8_Interactive_Processor_Simulator.html) | 82604 | tracked |
| [dsd8asm.py](../dsd8asm.py) | 6367 | tracked |
| [dsd8sim.py](../dsd8sim.py) | 7712 | tracked |
| [extract_pdfs.py](../extract_pdfs.py) | 1056 | tracked |
| [final.md](../final.md) | 48576 | tracked |
| [README.md](../README.md) | 17783 | tracked |
| [rtl/alu.v](../rtl/alu.v) | 3113 | tracked |
| [rtl/control_unit.v](../rtl/control_unit.v) | 7425 | tracked |
| [rtl/data_memory.v](../rtl/data_memory.v) | 988 | tracked |
| [rtl/dsd8_cpu.v](../rtl/dsd8_cpu.v) | 8962 | tracked |
| [rtl/dsd8_interrupt_top.v](../rtl/dsd8_interrupt_top.v) | 4023 | tracked |
| [rtl/dsd8_top.v](../rtl/dsd8_top.v) | 3263 | tracked |
| [rtl/dsd8_uart_top.v](../rtl/dsd8_uart_top.v) | 1402 | tracked |
| [rtl/flags_reg.v](../rtl/flags_reg.v) | 949 | tracked |
| [rtl/instr_decoder.v](../rtl/instr_decoder.v) | 1387 | tracked |
| [rtl/instr_memory.v](../rtl/instr_memory.v) | 1386 | tracked |
| [rtl/interrupt_controller.v](../rtl/interrupt_controller.v) | 7091 | tracked |
| [rtl/io_bus.v](../rtl/io_bus.v) | 4882 | tracked |
| [rtl/prog_counter.v](../rtl/prog_counter.v) | 1013 | tracked |
| [rtl/pwm_controller.v](../rtl/pwm_controller.v) | 6047 | tracked |
| [rtl/register_file.v](../rtl/register_file.v) | 1358 | tracked |
| [rtl/uart.v](../rtl/uart.v) | 2791 | tracked |
| [run_dashboard.py](../run_dashboard.py) | 2366 | tracked |
| [run_interrupt_tests.py](../run_interrupt_tests.py) | 1005 | tracked |
| [scripts/audit_external.py](../scripts/audit_external.py) | 3387 | tracked |
| [scripts/build_academic_reports.py](../scripts/build_academic_reports.py) | 9218 | tracked |
| [scripts/build_clock_evidence.py](../scripts/build_clock_evidence.py) | 12403 | tracked |
| [scripts/build_documentation_assets.py](../scripts/build_documentation_assets.py) | 17771 | local or newly generated |
| [scripts/build_engineering_report.py](../scripts/build_engineering_report.py) | 16194 | local or newly generated |
| [scripts/build_evidence.py](../scripts/build_evidence.py) | 13647 | tracked |
| [scripts/build_spec_evidence.py](../scripts/build_spec_evidence.py) | 7948 | tracked |
| [scripts/build_viva_presentation.py](../scripts/build_viva_presentation.py) | 57457 | tracked |
| [scripts/capture_gtkw.py](../scripts/capture_gtkw.py) | 2979 | tracked |
| [scripts/check_browser.mjs](../scripts/check_browser.mjs) | 4690 | tracked |
| [scripts/check_documentation_browser.mjs](../scripts/check_documentation_browser.mjs) | 4366 | local or newly generated |
| [scripts/generate_conformance.py](../scripts/generate_conformance.py) | 9380 | tracked |
| [scripts/install_hooks.sh](../scripts/install_hooks.sh) | 640 | tracked |
| [scripts/lint.sh](../scripts/lint.sh) | 832 | tracked |
| [scripts/module_notes.py](../scripts/module_notes.py) | 9571 | tracked |
| [scripts/render_compliance.py](../scripts/render_compliance.py) | 6008 | tracked |
| [scripts/render_report.py](../scripts/render_report.py) | 24706 | tracked |
| [scripts/replay_bugs.py](../scripts/replay_bugs.py) | 2535 | tracked |
| [scripts/run_all.py](../scripts/run_all.py) | 8710 | tracked |
| [scripts/run_conformance.py](../scripts/run_conformance.py) | 12460 | tracked |
| [scripts/run_partner.py](../scripts/run_partner.py) | 1889 | tracked |
| [scripts/run_spec_contracts.py](../scripts/run_spec_contracts.py) | 13649 | tracked |
| [scripts/run_synthesis.py](../scripts/run_synthesis.py) | 14811 | tracked |
| [scripts/run_unit_tests.py](../scripts/run_unit_tests.py) | 4454 | tracked |
| [scripts/run_wave.py](../scripts/run_wave.py) | 4142 | tracked |
| [scripts/validate_documentation.py](../scripts/validate_documentation.py) | 6622 | local or newly generated |
| [scripts/validate_report.py](../scripts/validate_report.py) | 11464 | tracked |
| [scripts/validate_spec.py](../scripts/validate_spec.py) | 3560 | tracked |
| [scripts/vcd.py](../scripts/vcd.py) | 3408 | tracked |
| [scripts/wave_views.py](../scripts/wave_views.py) | 10597 | tracked |
| [scripts/windows_path.py](../scripts/windows_path.py) | 1085 | tracked |
| [sim/bubblesort.asm](../sim/bubblesort.asm) | 1697 | tracked |
| [sim/bubblesort.hex](../sim/bubblesort.hex) | 3072 | tracked |
| [sim/bubblesort_dut.trace](../sim/bubblesort_dut.trace) | 16730 | local or newly generated |
| [sim/bubblesort_gold.trace](../sim/bubblesort_gold.trace) | 16730 | local or newly generated |
| [sim/compare_loop.asm](../sim/compare_loop.asm) | 243 | tracked |
| [sim/compare_loop.hex](../sim/compare_loop.hex) | 3072 | tracked |
| [sim/dut.trace](../sim/dut.trace) | 16730 | local or newly generated |
| [sim/interrupt_smoke.asm](../sim/interrupt_smoke.asm) | 1194 | tracked |
| [sim/interrupt_smoke.hex](../sim/interrupt_smoke.hex) | 3072 | tracked |
| [sim/ldi_add.asm](../sim/ldi_add.asm) | 104 | tracked |
| [sim/ldi_add.hex](../sim/ldi_add.hex) | 3072 | tracked |
| [sim/multiply.asm](../sim/multiply.asm) | 764 | tracked |
| [sim/multiply.hex](../sim/multiply.hex) | 3072 | tracked |
| [sim/peripherals.v](../sim/peripherals.v) | 4392 | tracked |
| [sim/popcount.asm](../sim/popcount.asm) | 638 | tracked |
| [sim/popcount.hex](../sim/popcount.hex) | 3072 | tracked |
| [sim/standard_optional.asm](../sim/standard_optional.asm) | 397 | tracked |
| [sim/standard_optional.hex](../sim/standard_optional.hex) | 3072 | tracked |
| [sim/T01_dut.trace](../sim/T01_dut.trace) | 315 | local or newly generated |
| [sim/T02_dut.trace](../sim/T02_dut.trace) | 210 | local or newly generated |
| [sim/T03_dut.trace](../sim/T03_dut.trace) | 315 | local or newly generated |
| [sim/T04_dut.trace](../sim/T04_dut.trace) | 245 | local or newly generated |
| [sim/T05_dut.trace](../sim/T05_dut.trace) | 175 | local or newly generated |
| [sim/T06_dut.trace](../sim/T06_dut.trace) | 175 | local or newly generated |
| [sim/T07_dut.trace](../sim/T07_dut.trace) | 105 | local or newly generated |
| [sim/T08_dut.trace](../sim/T08_dut.trace) | 105 | local or newly generated |
| [sim/T09_dut.trace](../sim/T09_dut.trace) | 245 | local or newly generated |
| [sim/T10_dut.trace](../sim/T10_dut.trace) | 315 | local or newly generated |
| [sim/T11_dut.trace](../sim/T11_dut.trace) | 210 | local or newly generated |
| [sim/T12_dut.trace](../sim/T12_dut.trace) | 140 | local or newly generated |
| [sim/T13_dut.trace](../sim/T13_dut.trace) | 735 | local or newly generated |
| [sim/T14_dut.trace](../sim/T14_dut.trace) | 280 | local or newly generated |
| [sim/T15_dut.trace](../sim/T15_dut.trace) | 350 | local or newly generated |
| [sim/T16_dut.trace](../sim/T16_dut.trace) | 245 | local or newly generated |
| [sim/T17_dut.trace](../sim/T17_dut.trace) | 245 | local or newly generated |
| [sim/T18_dut.trace](../sim/T18_dut.trace) | 350 | local or newly generated |
| [sim/T19_dut.trace](../sim/T19_dut.trace) | 175 | local or newly generated |
| [sim/T20_dut.trace](../sim/T20_dut.trace) | 105 | local or newly generated |
| [sim/T21_dut.trace](../sim/T21_dut.trace) | 245 | local or newly generated |
| [sim/T22_dut.trace](../sim/T22_dut.trace) | 175 | local or newly generated |
| [sim/T23_dut.trace](../sim/T23_dut.trace) | 175 | local or newly generated |
| [sim/T24_dut.trace](../sim/T24_dut.trace) | 385 | local or newly generated |
| [sim/T25_dut.trace](../sim/T25_dut.trace) | 245 | local or newly generated |
| [sim/T26_dut.trace](../sim/T26_dut.trace) | 350 | local or newly generated |
| [sim/T27_dut.trace](../sim/T27_dut.trace) | 245 | local or newly generated |
| [sim/T28_dut.trace](../sim/T28_dut.trace) | 210 | local or newly generated |
| [sim/T29_dut.trace](../sim/T29_dut.trace) | 210 | local or newly generated |
| [sim/T30_dut.trace](../sim/T30_dut.trace) | 27020 | local or newly generated |
| [sim/T31_dut.trace](../sim/T31_dut.trace) | 140 | local or newly generated |
| [sim/T32_dut.trace](../sim/T32_dut.trace) | 140 | local or newly generated |
| [sim/T33_dut.trace](../sim/T33_dut.trace) | 210 | local or newly generated |
| [sim/T34_dut.trace](../sim/T34_dut.trace) | 140 | local or newly generated |
| [sim/T35_dut.trace](../sim/T35_dut.trace) | 280 | local or newly generated |
| [sim/T36_dut.trace](../sim/T36_dut.trace) | 1785 | local or newly generated |
| [sim/T37_dut.trace](../sim/T37_dut.trace) | 1540 | local or newly generated |
| [sim/T38_dut.trace](../sim/T38_dut.trace) | 16730 | local or newly generated |
| [sim/T39_dut.trace](../sim/T39_dut.trace) | 735 | local or newly generated |
| [sim/T40_dut.trace](../sim/T40_dut.trace) | 175 | local or newly generated |
| [sim/tb_spec_contract.v](../sim/tb_spec_contract.v) | 2032 | tracked |
| [sim/tb_synth_system.v](../sim/tb_synth_system.v) | 2050 | tracked |
| [sim/tb_uart_gate.v](../sim/tb_uart_gate.v) | 1681 | tracked |
| [sim/tests/T01.asm](../sim/tests/T01.asm) | 170 | tracked |
| [sim/tests/T01.hex](../sim/tests/T01.hex) | 3072 | tracked |
| [sim/tests/T01_gold.trace](../sim/tests/T01_gold.trace) | 315 | tracked |
| [sim/tests/T02.asm](../sim/tests/T02.asm) | 137 | tracked |
| [sim/tests/T02.hex](../sim/tests/T02.hex) | 3072 | tracked |
| [sim/tests/T02_gold.trace](../sim/tests/T02_gold.trace) | 210 | tracked |
| [sim/tests/T03.asm](../sim/tests/T03.asm) | 149 | tracked |
| [sim/tests/T03.hex](../sim/tests/T03.hex) | 3072 | tracked |
| [sim/tests/T03_gold.trace](../sim/tests/T03_gold.trace) | 315 | tracked |
| [sim/tests/T04.asm](../sim/tests/T04.asm) | 225 | tracked |
| [sim/tests/T04.hex](../sim/tests/T04.hex) | 3072 | tracked |
| [sim/tests/T04_gold.trace](../sim/tests/T04_gold.trace) | 245 | tracked |
| [sim/tests/T05.asm](../sim/tests/T05.asm) | 60 | tracked |
| [sim/tests/T05.hex](../sim/tests/T05.hex) | 3072 | tracked |
| [sim/tests/T05_gold.trace](../sim/tests/T05_gold.trace) | 175 | tracked |
| [sim/tests/T06.asm](../sim/tests/T06.asm) | 130 | tracked |
| [sim/tests/T06.hex](../sim/tests/T06.hex) | 3072 | tracked |
| [sim/tests/T06_gold.trace](../sim/tests/T06_gold.trace) | 175 | tracked |
| [sim/tests/T07.asm](../sim/tests/T07.asm) | 93 | tracked |
| [sim/tests/T07.hex](../sim/tests/T07.hex) | 3072 | tracked |
| [sim/tests/T07_gold.trace](../sim/tests/T07_gold.trace) | 105 | tracked |
| [sim/tests/T08.asm](../sim/tests/T08.asm) | 72 | tracked |
| [sim/tests/T08.hex](../sim/tests/T08.hex) | 3072 | tracked |
| [sim/tests/T08_gold.trace](../sim/tests/T08_gold.trace) | 105 | tracked |
| [sim/tests/T09.asm](../sim/tests/T09.asm) | 156 | tracked |
| [sim/tests/T09.hex](../sim/tests/T09.hex) | 3072 | tracked |
| [sim/tests/T09_gold.trace](../sim/tests/T09_gold.trace) | 245 | tracked |
| [sim/tests/T10.asm](../sim/tests/T10.asm) | 171 | tracked |
| [sim/tests/T10.hex](../sim/tests/T10.hex) | 3072 | tracked |
| [sim/tests/T10_gold.trace](../sim/tests/T10_gold.trace) | 315 | tracked |
| [sim/tests/T11.asm](../sim/tests/T11.asm) | 183 | tracked |
| [sim/tests/T11.hex](../sim/tests/T11.hex) | 3072 | tracked |
| [sim/tests/T11_gold.trace](../sim/tests/T11_gold.trace) | 210 | tracked |
| [sim/tests/T12.asm](../sim/tests/T12.asm) | 110 | tracked |
| [sim/tests/T12.hex](../sim/tests/T12.hex) | 3072 | tracked |
| [sim/tests/T12_gold.trace](../sim/tests/T12_gold.trace) | 140 | tracked |
| [sim/tests/T13.asm](../sim/tests/T13.asm) | 342 | tracked |
| [sim/tests/T13.hex](../sim/tests/T13.hex) | 3072 | tracked |
| [sim/tests/T13_gold.trace](../sim/tests/T13_gold.trace) | 735 | tracked |
| [sim/tests/T14.asm](../sim/tests/T14.asm) | 209 | tracked |
| [sim/tests/T14.hex](../sim/tests/T14.hex) | 3072 | tracked |
| [sim/tests/T14_gold.trace](../sim/tests/T14_gold.trace) | 280 | tracked |
| [sim/tests/T15.asm](../sim/tests/T15.asm) | 263 | tracked |
| [sim/tests/T15.hex](../sim/tests/T15.hex) | 3072 | tracked |
| [sim/tests/T15_gold.trace](../sim/tests/T15_gold.trace) | 350 | tracked |
| [sim/tests/T16.asm](../sim/tests/T16.asm) | 209 | tracked |
| [sim/tests/T16.hex](../sim/tests/T16.hex) | 3072 | tracked |
| [sim/tests/T16_gold.trace](../sim/tests/T16_gold.trace) | 245 | tracked |
| [sim/tests/T17.asm](../sim/tests/T17.asm) | 173 | tracked |
| [sim/tests/T17.hex](../sim/tests/T17.hex) | 3072 | tracked |
| [sim/tests/T17_gold.trace](../sim/tests/T17_gold.trace) | 245 | tracked |
| [sim/tests/T18.asm](../sim/tests/T18.asm) | 248 | tracked |
| [sim/tests/T18.hex](../sim/tests/T18.hex) | 3072 | tracked |
| [sim/tests/T18_gold.trace](../sim/tests/T18_gold.trace) | 350 | tracked |
| [sim/tests/T19.asm](../sim/tests/T19.asm) | 148 | tracked |
| [sim/tests/T19.hex](../sim/tests/T19.hex) | 3072 | tracked |
| [sim/tests/T19_gold.trace](../sim/tests/T19_gold.trace) | 175 | tracked |
| [sim/tests/T20.asm](../sim/tests/T20.asm) | 119 | tracked |
| [sim/tests/T20.hex](../sim/tests/T20.hex) | 3072 | tracked |
| [sim/tests/T20_gold.trace](../sim/tests/T20_gold.trace) | 105 | tracked |
| [sim/tests/T21.asm](../sim/tests/T21.asm) | 201 | tracked |
| [sim/tests/T21.hex](../sim/tests/T21.hex) | 3072 | tracked |
| [sim/tests/T21_gold.trace](../sim/tests/T21_gold.trace) | 245 | tracked |
| [sim/tests/T22.asm](../sim/tests/T22.asm) | 236 | tracked |
| [sim/tests/T22.hex](../sim/tests/T22.hex) | 3072 | tracked |
| [sim/tests/T22_gold.trace](../sim/tests/T22_gold.trace) | 175 | tracked |
| [sim/tests/T23.asm](../sim/tests/T23.asm) | 154 | tracked |
| [sim/tests/T23.hex](../sim/tests/T23.hex) | 3072 | tracked |
| [sim/tests/T23_gold.trace](../sim/tests/T23_gold.trace) | 175 | tracked |
| [sim/tests/T24.asm](../sim/tests/T24.asm) | 179 | tracked |
| [sim/tests/T24.hex](../sim/tests/T24.hex) | 3072 | tracked |
| [sim/tests/T24_gold.trace](../sim/tests/T24_gold.trace) | 385 | tracked |
| [sim/tests/T25.asm](../sim/tests/T25.asm) | 156 | tracked |
| [sim/tests/T25.hex](../sim/tests/T25.hex) | 3072 | tracked |
| [sim/tests/T25_gold.trace](../sim/tests/T25_gold.trace) | 245 | tracked |
| [sim/tests/T26.asm](../sim/tests/T26.asm) | 116 | tracked |
| [sim/tests/T26.hex](../sim/tests/T26.hex) | 3072 | tracked |
| [sim/tests/T26_gold.trace](../sim/tests/T26_gold.trace) | 350 | tracked |
| [sim/tests/T27.asm](../sim/tests/T27.asm) | 190 | tracked |
| [sim/tests/T27.hex](../sim/tests/T27.hex) | 3072 | tracked |
| [sim/tests/T27_gold.trace](../sim/tests/T27_gold.trace) | 245 | tracked |
| [sim/tests/T28.asm](../sim/tests/T28.asm) | 193 | tracked |
| [sim/tests/T28.hex](../sim/tests/T28.hex) | 3072 | tracked |
| [sim/tests/T28_gold.trace](../sim/tests/T28_gold.trace) | 210 | tracked |
| [sim/tests/T29.asm](../sim/tests/T29.asm) | 151 | tracked |
| [sim/tests/T29.hex](../sim/tests/T29.hex) | 3072 | tracked |
| [sim/tests/T29_gold.trace](../sim/tests/T29_gold.trace) | 210 | tracked |
| [sim/tests/T30.asm](../sim/tests/T30.asm) | 190 | tracked |
| [sim/tests/T30.hex](../sim/tests/T30.hex) | 3072 | tracked |
| [sim/tests/T30_gold.trace](../sim/tests/T30_gold.trace) | 27020 | tracked |
| [sim/tests/T31.asm](../sim/tests/T31.asm) | 88 | tracked |
| [sim/tests/T31.hex](../sim/tests/T31.hex) | 3072 | tracked |
| [sim/tests/T31_gold.trace](../sim/tests/T31_gold.trace) | 140 | tracked |
| [sim/tests/T32.asm](../sim/tests/T32.asm) | 149 | tracked |
| [sim/tests/T32.hex](../sim/tests/T32.hex) | 3072 | tracked |
| [sim/tests/T32_gold.trace](../sim/tests/T32_gold.trace) | 140 | tracked |
| [sim/tests/T33.asm](../sim/tests/T33.asm) | 165 | tracked |
| [sim/tests/T33.hex](../sim/tests/T33.hex) | 3072 | tracked |
| [sim/tests/T33_gold.trace](../sim/tests/T33_gold.trace) | 210 | tracked |
| [sim/tests/T34.asm](../sim/tests/T34.asm) | 84 | tracked |
| [sim/tests/T34.hex](../sim/tests/T34.hex) | 3072 | tracked |
| [sim/tests/T34_gold.trace](../sim/tests/T34_gold.trace) | 140 | tracked |
| [sim/tests/T35.asm](../sim/tests/T35.asm) | 214 | tracked |
| [sim/tests/T35.hex](../sim/tests/T35.hex) | 3072 | tracked |
| [sim/tests/T35_gold.trace](../sim/tests/T35_gold.trace) | 280 | tracked |
| [sim/tests/T36.asm](../sim/tests/T36.asm) | 201 | tracked |
| [sim/tests/T36.hex](../sim/tests/T36.hex) | 3072 | tracked |
| [sim/tests/T36_gold.trace](../sim/tests/T36_gold.trace) | 1785 | tracked |
| [sim/tests/T37.asm](../sim/tests/T37.asm) | 193 | tracked |
| [sim/tests/T37.hex](../sim/tests/T37.hex) | 3072 | tracked |
| [sim/tests/T37_gold.trace](../sim/tests/T37_gold.trace) | 1540 | tracked |
| [sim/tests/T38.asm](../sim/tests/T38.asm) | 736 | tracked |
| [sim/tests/T38.hex](../sim/tests/T38.hex) | 3072 | tracked |
| [sim/tests/T38_gold.trace](../sim/tests/T38_gold.trace) | 16730 | tracked |
| [sim/tests/T39.asm](../sim/tests/T39.asm) | 360 | tracked |
| [sim/tests/T39.hex](../sim/tests/T39.hex) | 3072 | tracked |
| [sim/tests/T39_gold.trace](../sim/tests/T39_gold.trace) | 735 | tracked |
| [sim/tests/T40.asm](../sim/tests/T40.asm) | 91 | tracked |
| [sim/tests/T40.hex](../sim/tests/T40.hex) | 3072 | tracked |
| [sim/tests/T40_gold.trace](../sim/tests/T40_gold.trace) | 175 | tracked |
| [sim/uart_echo.asm](../sim/uart_echo.asm) | 172 | tracked |
| [sim/uart_echo.hex](../sim/uart_echo.hex) | 3072 | tracked |
| [sim/walkthrough.asm](../sim/walkthrough.asm) | 328 | tracked |
| [sim/walkthrough.hex](../sim/walkthrough.hex) | 3072 | tracked |
| [sim/waves/DSD8_Demo_ALU.gtkw](../sim/waves/DSD8_Demo_ALU.gtkw) | 212 | tracked |
| [sim/waves/DSD8_Demo_CPU_T36.gtkw](../sim/waves/DSD8_Demo_CPU_T36.gtkw) | 330 | tracked |
| [sim/waves/DSD8_Demo_Polling_Integration.gtkw](../sim/waves/DSD8_Demo_Polling_Integration.gtkw) | 579 | tracked |
| [sim/waves/DSD8_Demo_Timer_Controller.gtkw](../sim/waves/DSD8_Demo_Timer_Controller.gtkw) | 578 | tracked |
| [sim/waves/GTKwave.gtkw](../sim/waves/GTKwave.gtkw) | 740 | local or newly generated |
| [sim/waves/GTKwave.vcd](../sim/waves/GTKwave.vcd) | 23932 | local or newly generated |
| [sim/waves/GTKwave_interrupt_controller.gtkw](../sim/waves/GTKwave_interrupt_controller.gtkw) | 779 | local or newly generated |
| [sim/waves/GTKwave_interrupt_controller.vcd](../sim/waves/GTKwave_interrupt_controller.vcd) | 10952 | local or newly generated |
| [sim/waves/PWM_Basic.gtkw](../sim/waves/PWM_Basic.gtkw) | 279 | tracked |
| [sim/waves/PWM_Complementary_Deadtime.gtkw](../sim/waves/PWM_Complementary_Deadtime.gtkw) | 392 | tracked |
| [sim/waves/PWM_CPU_Configuration.gtkw](../sim/waves/PWM_CPU_Configuration.gtkw) | 560 | tracked |
| [sim/waves/PWM_Two_Channel.gtkw](../sim/waves/PWM_Two_Channel.gtkw) | 350 | tracked |
| [sim/waves/sample_bubblesort.gtkw](../sim/waves/sample_bubblesort.gtkw) | 1111 | local or newly generated |
| [sim/waves/sample_bubblesort.vcd](../sim/waves/sample_bubblesort.vcd) | 445008 | local or newly generated |
| [sim/waves/sample_multiply.gtkw](../sim/waves/sample_multiply.gtkw) | 1106 | local or newly generated |
| [sim/waves/sample_multiply.vcd](../sim/waves/sample_multiply.vcd) | 54286 | local or newly generated |
| [sim/waves/sample_popcount.gtkw](../sim/waves/sample_popcount.gtkw) | 1106 | local or newly generated |
| [sim/waves/sample_popcount.vcd](../sim/waves/sample_popcount.vcd) | 49539 | local or newly generated |
| [sim/waves/T01.gtkw](../sim/waves/T01.gtkw) | 1082 | local or newly generated |
| [sim/waves/T01.vcd](../sim/waves/T01.vcd) | 34549 | local or newly generated |
| [sim/waves/T02.gtkw](../sim/waves/T02.gtkw) | 1082 | local or newly generated |
| [sim/waves/T02.vcd](../sim/waves/T02.vcd) | 31208 | local or newly generated |
| [sim/waves/T03.gtkw](../sim/waves/T03.gtkw) | 1082 | local or newly generated |
| [sim/waves/T03.vcd](../sim/waves/T03.vcd) | 34051 | local or newly generated |
| [sim/waves/T04.gtkw](../sim/waves/T04.gtkw) | 1082 | local or newly generated |
| [sim/waves/T04.vcd](../sim/waves/T04.vcd) | 32419 | local or newly generated |
| [sim/waves/T05.gtkw](../sim/waves/T05.gtkw) | 1082 | local or newly generated |
| [sim/waves/T05.vcd](../sim/waves/T05.vcd) | 28239 | local or newly generated |
| [sim/waves/T06.gtkw](../sim/waves/T06.gtkw) | 1082 | local or newly generated |
| [sim/waves/T06.vcd](../sim/waves/T06.vcd) | 31141 | local or newly generated |
| [sim/waves/T07.gtkw](../sim/waves/T07.gtkw) | 1082 | local or newly generated |
| [sim/waves/T07.vcd](../sim/waves/T07.vcd) | 29362 | local or newly generated |
| [sim/waves/T08.gtkw](../sim/waves/T08.gtkw) | 1082 | local or newly generated |
| [sim/waves/T08.vcd](../sim/waves/T08.vcd) | 29489 | local or newly generated |
| [sim/waves/T09.gtkw](../sim/waves/T09.gtkw) | 1082 | local or newly generated |
| [sim/waves/T09.vcd](../sim/waves/T09.vcd) | 31842 | local or newly generated |
| [sim/waves/T10.gtkw](../sim/waves/T10.gtkw) | 1082 | local or newly generated |
| [sim/waves/T10.vcd](../sim/waves/T10.vcd) | 33999 | local or newly generated |
| [sim/waves/T11.gtkw](../sim/waves/T11.gtkw) | 1082 | local or newly generated |
| [sim/waves/T11.vcd](../sim/waves/T11.vcd) | 31628 | local or newly generated |
| [sim/waves/T12.gtkw](../sim/waves/T12.gtkw) | 1082 | local or newly generated |
| [sim/waves/T12.vcd](../sim/waves/T12.vcd) | 29644 | local or newly generated |
| [sim/waves/T13.gtkw](../sim/waves/T13.gtkw) | 1082 | local or newly generated |
| [sim/waves/T13.vcd](../sim/waves/T13.vcd) | 42309 | local or newly generated |
| [sim/waves/T14.gtkw](../sim/waves/T14.gtkw) | 1082 | local or newly generated |
| [sim/waves/T14.vcd](../sim/waves/T14.vcd) | 32324 | local or newly generated |
| [sim/waves/T15.gtkw](../sim/waves/T15.gtkw) | 1082 | local or newly generated |
| [sim/waves/T15.vcd](../sim/waves/T15.vcd) | 35565 | local or newly generated |
| [sim/waves/T16.gtkw](../sim/waves/T16.gtkw) | 1082 | local or newly generated |
| [sim/waves/T16.vcd](../sim/waves/T16.vcd) | 32744 | local or newly generated |
| [sim/waves/T17.gtkw](../sim/waves/T17.gtkw) | 1082 | local or newly generated |
| [sim/waves/T17.vcd](../sim/waves/T17.vcd) | 32900 | local or newly generated |
| [sim/waves/T18.gtkw](../sim/waves/T18.gtkw) | 1082 | local or newly generated |
| [sim/waves/T18.vcd](../sim/waves/T18.vcd) | 35451 | local or newly generated |
| [sim/waves/T19.gtkw](../sim/waves/T19.gtkw) | 1082 | local or newly generated |
| [sim/waves/T19.vcd](../sim/waves/T19.vcd) | 30399 | local or newly generated |
| [sim/waves/T20.gtkw](../sim/waves/T20.gtkw) | 1082 | local or newly generated |
| [sim/waves/T20.vcd](../sim/waves/T20.vcd) | 29007 | local or newly generated |
| [sim/waves/T21.gtkw](../sim/waves/T21.gtkw) | 1082 | local or newly generated |
| [sim/waves/T21.vcd](../sim/waves/T21.vcd) | 32669 | local or newly generated |
| [sim/waves/T22.gtkw](../sim/waves/T22.gtkw) | 1082 | local or newly generated |
| [sim/waves/T22.vcd](../sim/waves/T22.vcd) | 31436 | local or newly generated |
| [sim/waves/T23.gtkw](../sim/waves/T23.gtkw) | 1082 | local or newly generated |
| [sim/waves/T23.vcd](../sim/waves/T23.vcd) | 29849 | local or newly generated |
| [sim/waves/T24.gtkw](../sim/waves/T24.gtkw) | 1082 | local or newly generated |
| [sim/waves/T24.vcd](../sim/waves/T24.vcd) | 34753 | local or newly generated |
| [sim/waves/T25.gtkw](../sim/waves/T25.gtkw) | 1082 | local or newly generated |
| [sim/waves/T25.vcd](../sim/waves/T25.vcd) | 32176 | local or newly generated |
| [sim/waves/T26.gtkw](../sim/waves/T26.gtkw) | 1082 | local or newly generated |
| [sim/waves/T26.vcd](../sim/waves/T26.vcd) | 35089 | local or newly generated |
| [sim/waves/T27.gtkw](../sim/waves/T27.gtkw) | 1082 | local or newly generated |
| [sim/waves/T27.vcd](../sim/waves/T27.vcd) | 31700 | local or newly generated |
| [sim/waves/T28.gtkw](../sim/waves/T28.gtkw) | 1082 | local or newly generated |
| [sim/waves/T28.vcd](../sim/waves/T28.vcd) | 32191 | local or newly generated |
| [sim/waves/T29.gtkw](../sim/waves/T29.gtkw) | 1082 | local or newly generated |
| [sim/waves/T29.vcd](../sim/waves/T29.vcd) | 31122 | local or newly generated |
| [sim/waves/T30.gtkw](../sim/waves/T30.gtkw) | 1083 | local or newly generated |
| [sim/waves/T30.vcd](../sim/waves/T30.vcd) | 809084 | local or newly generated |
| [sim/waves/T31.gtkw](../sim/waves/T31.gtkw) | 1082 | local or newly generated |
| [sim/waves/T31.vcd](../sim/waves/T31.vcd) | 29642 | local or newly generated |
| [sim/waves/T32.gtkw](../sim/waves/T32.gtkw) | 1082 | local or newly generated |
| [sim/waves/T32.vcd](../sim/waves/T32.vcd) | 30012 | local or newly generated |
| [sim/waves/T33.gtkw](../sim/waves/T33.gtkw) | 1082 | local or newly generated |
| [sim/waves/T33.vcd](../sim/waves/T33.vcd) | 31316 | local or newly generated |
| [sim/waves/T34.gtkw](../sim/waves/T34.gtkw) | 1082 | local or newly generated |
| [sim/waves/T34.vcd](../sim/waves/T34.vcd) | 29822 | local or newly generated |
| [sim/waves/T35.gtkw](../sim/waves/T35.gtkw) | 1082 | local or newly generated |
| [sim/waves/T35.vcd](../sim/waves/T35.vcd) | 33186 | local or newly generated |
| [sim/waves/T36.gtkw](../sim/waves/T36.gtkw) | 1082 | local or newly generated |
| [sim/waves/T36.vcd](../sim/waves/T36.vcd) | 72635 | local or newly generated |
| [sim/waves/T37.gtkw](../sim/waves/T37.gtkw) | 1082 | local or newly generated |
| [sim/waves/T37.vcd](../sim/waves/T37.vcd) | 67629 | local or newly generated |
| [sim/waves/T38.gtkw](../sim/waves/T38.gtkw) | 1083 | local or newly generated |
| [sim/waves/T38.vcd](../sim/waves/T38.vcd) | 485113 | local or newly generated |
| [sim/waves/T39.gtkw](../sim/waves/T39.gtkw) | 1082 | local or newly generated |
| [sim/waves/T39.vcd](../sim/waves/T39.vcd) | 44604 | local or newly generated |
| [sim/waves/T40.gtkw](../sim/waves/T40.gtkw) | 1082 | local or newly generated |
| [sim/waves/T40.vcd](../sim/waves/T40.vcd) | 30294 | local or newly generated |
| [sim/waves/tb_alu.gtkw](../sim/waves/tb_alu.gtkw) | 163 | local or newly generated |
| [sim/waves/tb_alu.log](../sim/waves/tb_alu.log) | 212 | local or newly generated |
| [sim/waves/tb_alu.vcd](../sim/waves/tb_alu.vcd) | 4490 | local or newly generated |
| [sim/waves/tb_alu_random.gtkw](../sim/waves/tb_alu_random.gtkw) | 1085 | local or newly generated |
| [sim/waves/tb_alu_random.vcd](../sim/waves/tb_alu_random.vcd) | 2230027 | local or newly generated |
| [sim/waves/tb_control_unit.gtkw](../sim/waves/tb_control_unit.gtkw) | 488 | local or newly generated |
| [sim/waves/tb_control_unit.log](../sim/waves/tb_control_unit.log) | 237 | local or newly generated |
| [sim/waves/tb_control_unit.vcd](../sim/waves/tb_control_unit.vcd) | 26694 | local or newly generated |
| [sim/waves/tb_cpu_handshake.gtkw](../sim/waves/tb_cpu_handshake.gtkw) | 469 | local or newly generated |
| [sim/waves/tb_cpu_handshake.log](../sim/waves/tb_cpu_handshake.log) | 219 | local or newly generated |
| [sim/waves/tb_cpu_handshake.vcd](../sim/waves/tb_cpu_handshake.vcd) | 10086 | local or newly generated |
| [sim/waves/tb_data_memory.gtkw](../sim/waves/tb_data_memory.gtkw) | 178 | local or newly generated |
| [sim/waves/tb_data_memory.log](../sim/waves/tb_data_memory.log) | 233 | local or newly generated |
| [sim/waves/tb_data_memory.vcd](../sim/waves/tb_data_memory.vcd) | 59196 | local or newly generated |
| [sim/waves/tb_dsd8_bubblesort.gtkw](../sim/waves/tb_dsd8_bubblesort.gtkw) | 1113 | local or newly generated |
| [sim/waves/tb_dsd8_bubblesort.vcd](../sim/waves/tb_dsd8_bubblesort.vcd) | 476949 | local or newly generated |
| [sim/waves/tb_dsd8_compare_loop.gtkw](../sim/waves/tb_dsd8_compare_loop.gtkw) | 756 | local or newly generated |
| [sim/waves/tb_dsd8_compare_loop.log](../sim/waves/tb_dsd8_compare_loop.log) | 251 | local or newly generated |
| [sim/waves/tb_dsd8_compare_loop.trace](../sim/waves/tb_dsd8_compare_loop.trace) | 560 | local or newly generated |
| [sim/waves/tb_dsd8_compare_loop.vcd](../sim/waves/tb_dsd8_compare_loop.vcd) | 22247 | local or newly generated |
| [sim/waves/tb_dsd8_interrupt_top.gtkw](../sim/waves/tb_dsd8_interrupt_top.gtkw) | 844 | local or newly generated |
| [sim/waves/tb_dsd8_interrupt_top.log](../sim/waves/tb_dsd8_interrupt_top.log) | 249 | local or newly generated |
| [sim/waves/tb_dsd8_interrupt_top.vcd](../sim/waves/tb_dsd8_interrupt_top.vcd) | 95855 | local or newly generated |
| [sim/waves/tb_dsd8_T26.gtkw](../sim/waves/tb_dsd8_T26.gtkw) | 756 | local or newly generated |
| [sim/waves/tb_dsd8_T26.log](../sim/waves/tb_dsd8_T26.log) | 242 | local or newly generated |
| [sim/waves/tb_dsd8_T26.trace](../sim/waves/tb_dsd8_T26.trace) | 350 | local or newly generated |
| [sim/waves/tb_dsd8_T26.vcd](../sim/waves/tb_dsd8_T26.vcd) | 17118 | local or newly generated |
| [sim/waves/tb_dsd8_T36.gtkw](../sim/waves/tb_dsd8_T36.gtkw) | 756 | local or newly generated |
| [sim/waves/tb_dsd8_T36.log](../sim/waves/tb_dsd8_T36.log) | 244 | local or newly generated |
| [sim/waves/tb_dsd8_T36.trace](../sim/waves/tb_dsd8_T36.trace) | 1785 | local or newly generated |
| [sim/waves/tb_dsd8_T36.vcd](../sim/waves/tb_dsd8_T36.vcd) | 51959 | local or newly generated |
| [sim/waves/tb_dsd8_top.gtkw](../sim/waves/tb_dsd8_top.gtkw) | 344 | local or newly generated |
| [sim/waves/tb_dsd8_top.log](../sim/waves/tb_dsd8_top.log) | 269 | local or newly generated |
| [sim/waves/tb_dsd8_top.vcd](../sim/waves/tb_dsd8_top.vcd) | 22138 | local or newly generated |
| [sim/waves/tb_dsd8_top_bubblesort.gtkw](../sim/waves/tb_dsd8_top_bubblesort.gtkw) | 344 | local or newly generated |
| [sim/waves/tb_dsd8_top_bubblesort.log](../sim/waves/tb_dsd8_top_bubblesort.log) | 285 | local or newly generated |
| [sim/waves/tb_dsd8_top_bubblesort.vcd](../sim/waves/tb_dsd8_top_bubblesort.vcd) | 482835 | local or newly generated |
| [sim/waves/tb_dsd8_top_compare_loop.gtkw](../sim/waves/tb_dsd8_top_compare_loop.gtkw) | 344 | local or newly generated |
| [sim/waves/tb_dsd8_top_compare_loop.log](../sim/waves/tb_dsd8_top_compare_loop.log) | 282 | local or newly generated |
| [sim/waves/tb_dsd8_top_compare_loop.vcd](../sim/waves/tb_dsd8_top_compare_loop.vcd) | 26024 | local or newly generated |
| [sim/waves/tb_dsd8_top_ldi_add.gtkw](../sim/waves/tb_dsd8_top_ldi_add.gtkw) | 344 | local or newly generated |
| [sim/waves/tb_dsd8_top_ldi_add.log](../sim/waves/tb_dsd8_top_ldi_add.log) | 276 | local or newly generated |
| [sim/waves/tb_dsd8_top_ldi_add.vcd](../sim/waves/tb_dsd8_top_ldi_add.vcd) | 15307 | local or newly generated |
| [sim/waves/tb_dsd8_top_multiply.gtkw](../sim/waves/tb_dsd8_top_multiply.gtkw) | 344 | local or newly generated |
| [sim/waves/tb_dsd8_top_multiply.log](../sim/waves/tb_dsd8_top_multiply.log) | 280 | local or newly generated |
| [sim/waves/tb_dsd8_top_multiply.vcd](../sim/waves/tb_dsd8_top_multiply.vcd) | 58585 | local or newly generated |
| [sim/waves/tb_dsd8_top_popcount.gtkw](../sim/waves/tb_dsd8_top_popcount.gtkw) | 344 | local or newly generated |
| [sim/waves/tb_dsd8_top_popcount.log](../sim/waves/tb_dsd8_top_popcount.log) | 280 | local or newly generated |
| [sim/waves/tb_dsd8_top_popcount.vcd](../sim/waves/tb_dsd8_top_popcount.vcd) | 53388 | local or newly generated |
| [sim/waves/tb_dsd8_top_T34.gtkw](../sim/waves/tb_dsd8_top_T34.gtkw) | 344 | local or newly generated |
| [sim/waves/tb_dsd8_top_T34.log](../sim/waves/tb_dsd8_top_T34.log) | 272 | local or newly generated |
| [sim/waves/tb_dsd8_top_T34.vcd](../sim/waves/tb_dsd8_top_T34.vcd) | 15372 | local or newly generated |
| [sim/waves/tb_dsd8_top_walkthrough.gtkw](../sim/waves/tb_dsd8_top_walkthrough.gtkw) | 344 | local or newly generated |
| [sim/waves/tb_dsd8_top_walkthrough.log](../sim/waves/tb_dsd8_top_walkthrough.log) | 281 | local or newly generated |
| [sim/waves/tb_dsd8_top_walkthrough.vcd](../sim/waves/tb_dsd8_top_walkthrough.vcd) | 24670 | local or newly generated |
| [sim/waves/tb_flags_reg.gtkw](../sim/waves/tb_flags_reg.gtkw) | 155 | local or newly generated |
| [sim/waves/tb_flags_reg.log](../sim/waves/tb_flags_reg.log) | 225 | local or newly generated |
| [sim/waves/tb_flags_reg.vcd](../sim/waves/tb_flags_reg.vcd) | 1202 | local or newly generated |
| [sim/waves/tb_instr_decoder.gtkw](../sim/waves/tb_instr_decoder.gtkw) | 315 | local or newly generated |
| [sim/waves/tb_instr_decoder.log](../sim/waves/tb_instr_decoder.log) | 236 | local or newly generated |
| [sim/waves/tb_instr_decoder.vcd](../sim/waves/tb_instr_decoder.vcd) | 2466 | local or newly generated |
| [sim/waves/tb_instr_memory.gtkw](../sim/waves/tb_instr_memory.gtkw) | 113 | local or newly generated |
| [sim/waves/tb_instr_memory.log](../sim/waves/tb_instr_memory.log) | 215 | local or newly generated |
| [sim/waves/tb_instr_memory.vcd](../sim/waves/tb_instr_memory.vcd) | 1491 | local or newly generated |
| [sim/waves/tb_interrupt_controller.gtkw](../sim/waves/tb_interrupt_controller.gtkw) | 309 | local or newly generated |
| [sim/waves/tb_interrupt_controller.log](../sim/waves/tb_interrupt_controller.log) | 241 | local or newly generated |
| [sim/waves/tb_interrupt_controller.vcd](../sim/waves/tb_interrupt_controller.vcd) | 14391 | local or newly generated |
| [sim/waves/tb_io_bus.gtkw](../sim/waves/tb_io_bus.gtkw) | 306 | local or newly generated |
| [sim/waves/tb_io_bus.log](../sim/waves/tb_io_bus.log) | 217 | local or newly generated |
| [sim/waves/tb_io_bus.vcd](../sim/waves/tb_io_bus.vcd) | 2025 | local or newly generated |
| [sim/waves/tb_prog_counter.gtkw](../sim/waves/tb_prog_counter.gtkw) | 188 | local or newly generated |
| [sim/waves/tb_prog_counter.log](../sim/waves/tb_prog_counter.log) | 235 | local or newly generated |
| [sim/waves/tb_prog_counter.vcd](../sim/waves/tb_prog_counter.vcd) | 1512 | local or newly generated |
| [sim/waves/tb_pwm_controller.gtkw](../sim/waves/tb_pwm_controller.gtkw) | 793 | local or newly generated |
| [sim/waves/tb_pwm_controller.log](../sim/waves/tb_pwm_controller.log) | 226 | local or newly generated |
| [sim/waves/tb_pwm_controller.vcd](../sim/waves/tb_pwm_controller.vcd) | 5522981 | local or newly generated |
| [sim/waves/tb_pwm_demo.gtkw](../sim/waves/tb_pwm_demo.gtkw) | 480 | local or newly generated |
| [sim/waves/tb_pwm_demo.log](../sim/waves/tb_pwm_demo.log) | 205 | local or newly generated |
| [sim/waves/tb_pwm_demo.vcd](../sim/waves/tb_pwm_demo.vcd) | 8627 | local or newly generated |
| [sim/waves/tb_pwm_duty_sweep.gtkw](../sim/waves/tb_pwm_duty_sweep.gtkw) | 673 | local or newly generated |
| [sim/waves/tb_pwm_duty_sweep.log](../sim/waves/tb_pwm_duty_sweep.log) | 511 | local or newly generated |
| [sim/waves/tb_pwm_duty_sweep.vcd](../sim/waves/tb_pwm_duty_sweep.vcd) | 114909 | local or newly generated |
| [sim/waves/tb_register_file.gtkw](../sim/waves/tb_register_file.gtkw) | 264 | local or newly generated |
| [sim/waves/tb_register_file.log](../sim/waves/tb_register_file.log) | 239 | local or newly generated |
| [sim/waves/tb_register_file.vcd](../sim/waves/tb_register_file.vcd) | 3251 | local or newly generated |
| [sim/waves/tb_standard_io.gtkw](../sim/waves/tb_standard_io.gtkw) | 418 | local or newly generated |
| [sim/waves/tb_standard_io.log](../sim/waves/tb_standard_io.log) | 453 | local or newly generated |
| [sim/waves/tb_standard_io.vcd](../sim/waves/tb_standard_io.vcd) | 551166 | local or newly generated |
| [sim/waves/tb_standard_optional.gtkw](../sim/waves/tb_standard_optional.gtkw) | 347 | local or newly generated |
| [sim/waves/tb_standard_optional.log](../sim/waves/tb_standard_optional.log) | 289 | local or newly generated |
| [sim/waves/tb_standard_optional.vcd](../sim/waves/tb_standard_optional.vcd) | 39346 | local or newly generated |
| [sim/waves/tb_uart.gtkw](../sim/waves/tb_uart.gtkw) | 220 | local or newly generated |
| [sim/waves/tb_uart.log](../sim/waves/tb_uart.log) | 264 | local or newly generated |
| [sim/waves/tb_uart.vcd](../sim/waves/tb_uart.vcd) | 1092844 | local or newly generated |
| [sim/waves/tb_uart_echo.gtkw](../sim/waves/tb_uart_echo.gtkw) | 387 | local or newly generated |
| [sim/waves/tb_uart_echo.log](../sim/waves/tb_uart_echo.log) | 385 | local or newly generated |
| [sim/waves/tb_uart_echo.vcd](../sim/waves/tb_uart_echo.vcd) | 212482 | local or newly generated |
| [sim/waves/verified_dsd8_interrupt_top.gtkw](../sim/waves/verified_dsd8_interrupt_top.gtkw) | 780 | local or newly generated |
| [sim/waves/verified_dsd8_interrupt_top.vcd](../sim/waves/verified_dsd8_interrupt_top.vcd) | 24092 | local or newly generated |
| [sim/waves/verified_interrupt_controller.gtkw](../sim/waves/verified_interrupt_controller.gtkw) | 781 | local or newly generated |
| [sim/waves/verified_interrupt_controller.vcd](../sim/waves/verified_interrupt_controller.vcd) | 10960 | local or newly generated |
| [tb/README.md](../tb/README.md) | 2532 | tracked |
| [tb/rom_edges.hex](../tb/rom_edges.hex) | 20 | tracked |
| [tb/tb_alu.v](../tb/tb_alu.v) | 3543 | tracked |
| [tb/tb_alu_example.v](../tb/tb_alu_example.v) | 6001 | tracked |
| [tb/tb_alu_random.v](../tb/tb_alu_random.v) | 8885 | tracked |
| [tb/tb_control_unit.v](../tb/tb_control_unit.v) | 4546 | tracked |
| [tb/tb_cpu_handshake.v](../tb/tb_cpu_handshake.v) | 2151 | tracked |
| [tb/tb_data_memory.v](../tb/tb_data_memory.v) | 2201 | tracked |
| [tb/tb_dsd8.v](../tb/tb_dsd8.v) | 4680 | tracked |
| [tb/tb_dsd8_interrupt_top.v](../tb/tb_dsd8_interrupt_top.v) | 4097 | tracked |
| [tb/tb_dsd8_top.v](../tb/tb_dsd8_top.v) | 2333 | tracked |
| [tb/tb_flags_reg.v](../tb/tb_flags_reg.v) | 2003 | tracked |
| [tb/tb_instr_decoder.v](../tb/tb_instr_decoder.v) | 2954 | tracked |
| [tb/tb_instr_memory.v](../tb/tb_instr_memory.v) | 655 | tracked |
| [tb/tb_interrupt_controller.v](../tb/tb_interrupt_controller.v) | 5502 | tracked |
| [tb/tb_io_bus.v](../tb/tb_io_bus.v) | 2997 | tracked |
| [tb/tb_prog_counter.v](../tb/tb_prog_counter.v) | 2844 | tracked |
| [tb/tb_pwm_controller.v](../tb/tb_pwm_controller.v) | 17535 | tracked |
| [tb/tb_pwm_demo.v](../tb/tb_pwm_demo.v) | 4840 | tracked |
| [tb/tb_pwm_duty_sweep.v](../tb/tb_pwm_duty_sweep.v) | 4090 | tracked |
| [tb/tb_register_file.v](../tb/tb_register_file.v) | 3562 | tracked |
| [tb/tb_standard_io.v](../tb/tb_standard_io.v) | 6087 | tracked |
| [tb/tb_standard_optional.v](../tb/tb_standard_optional.v) | 1299 | tracked |
| [tb/tb_uart.v](../tb/tb_uart.v) | 1600 | tracked |
| [tb/tb_uart_echo.v](../tb/tb_uart_echo.v) | 3335 | tracked |
| [TESTING_REPORT.md](../TESTING_REPORT.md) | 9224 | tracked |
| [tests/conformance/README.md](../tests/conformance/README.md) | 1010 | tracked |
| [tests/conformance/sample01_multiply.asm](../tests/conformance/sample01_multiply.asm) | 812 | tracked |
| [tests/conformance/sample02_popcount.asm](../tests/conformance/sample02_popcount.asm) | 680 | tracked |
| [tests/partner/haq_flags.v](../tests/partner/haq_flags.v) | 2158 | tracked |
| [tools/CHANGELOG.txt](../tools/CHANGELOG.txt) | 8310 | tracked |
| [tools/doc/innoextract.txt](../tools/doc/innoextract.txt) | 26588 | tracked |
| [tools/dsd8asm.py](../tools/dsd8asm.py) | 10921 | tracked |
| [tools/dsd8sim.py](../tools/dsd8sim.py) | 11595 | tracked |
| [tools/license/Boost.LICENSE_1_0.txt](../tools/license/Boost.LICENSE_1_0.txt) | 1361 | tracked |
| [tools/license/innoextract.LICENSE.txt](../tools/license/innoextract.LICENSE.txt) | 904 | tracked |
| [tools/license/liblzma.COPYING.txt](../tools/license/liblzma.COPYING.txt) | 2839 | tracked |
| [tools/license/libstdc++.COPYING.RUNTIME.txt](../tools/license/libstdc++.COPYING.RUNTIME.txt) | 3397 | tracked |
| [tools/license/libstdc++.COPYING3.txt](../tools/license/libstdc++.COPYING3.txt) | 35821 | tracked |
| [tools/README.txt](../tools/README.txt) | 2223 | tracked |
| [tools/VERSION.txt](../tools/VERSION.txt) | 141 | tracked |
| [web/index.html](../web/index.html) | 18261 | tracked |
| [web/style.css](../web/style.css) | 21983 | tracked |
