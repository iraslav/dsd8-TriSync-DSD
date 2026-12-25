# Repository asset inventory

Generated from the actual checkout by `python scripts/build_documentation_assets.py --inventory`. SHA-256, sizes, VCD signal counts, image dimensions, PDF page counts and PowerPoint slide/note counts are in the [JSON inventory](evidence/documentation/asset-inventory.json).

Complete project tree except Git internals, caches and bundled third-party tool distribution. Local build/sim assets are listed but are not assumed published.

## Artifact counts

| Type | Files |
| --- | ---: |
| `.asm` | 51 |
| `.css` | 4 |
| `.gtkw` | 122 |
| `.hex` | 93 |
| `.html` | 14 |
| `.json` | 70 |
| `.json.gz` | 7 |
| `.log` | 169 |
| `.log.gz` | 7 |
| `.md` | 69 |
| `.mjs` | 4 |
| `.pdf` | 5 |
| `.png` | 183 |
| `.pptx` | 4 |
| `.ps1` | 1 |
| `.py` | 539 |
| `.sh` | 2 |
| `.svg` | 110 |
| `.tcl` | 32 |
| `.trace` | 253 |
| `.tsv` | 1 |
| `.txt` | 67 |
| `.v` | 268 |
| `.v.gz` | 7 |
| `.vcd` | 155 |
| `.vcd.gz` | 81 |
| `.ys` | 15 |
| `.zip` | 4 |

## Usability and provenance

Use `evidence/spec/` for current standard-I/O/echo timing, `evidence/synthesis/` for generic netlists, and `assets/waveforms/` for dated original captures. A log figure is a verbatim rendering, not a terminal screenshot. Architecture/register diagrams explain actual source; they are not measurement evidence. Paths under ignored `build/` and untracked `sim/waves/` are plain text, not links; regenerate build outputs with the commands in [DOCUMENTATION_BUILD.md](DOCUMENTATION_BUILD.md), and GTKWave working files with the documented `scripts/run_wave.py` command. Local build outputs may be absent in a clone. See the [gap assessment](DOCUMENTATION_PLAN.md) and [figure manifest](assets/engineering/manifest.json).

## Complete artifact list

| Artifact | Bytes | Publication state |
| --- | ---: | --- |
| [.vscode/settings.json](../.vscode/settings.json) | 40 | tracked |
| `build/browser/cycles-1440.png` | 77677 | local or newly generated |
| `build/browser/cycles-390.png` | 45527 | local or newly generated |
| `build/browser/report-1440.png` | 81708 | local or newly generated |
| `build/browser/report-390.png` | 41859 | local or newly generated |
| `build/browser/results.json` | 1835 | local or newly generated |
| `build/compare_loop.reference.trace` | 544 | local or newly generated |
| `build/compare_loop.state.json` | 315 | local or newly generated |
| `build/conformance/results.json` | 3448 | local or newly generated |
| `build/conformance/sample01_multiply/sample01_multiply.dut.trace` | 1734 | local or newly generated |
| `build/conformance/sample01_multiply/sample01_multiply.gold.trace` | 1734 | local or newly generated |
| `build/conformance/sample01_multiply/sample01_multiply.hex` | 60 | local or newly generated |
| `build/conformance/sample02_popcount/sample02_popcount.dut.trace` | 1496 | local or newly generated |
| `build/conformance/sample02_popcount/sample02_popcount.gold.trace` | 1496 | local or newly generated |
| `build/conformance/sample02_popcount/sample02_popcount.hex` | 55 | local or newly generated |
| `build/conformance/T01/T01.dut.trace` | 306 | local or newly generated |
| `build/conformance/T02/T02.dut.trace` | 204 | local or newly generated |
| `build/conformance/T03/T03.dut.trace` | 306 | local or newly generated |
| `build/conformance/T04/T04.dut.trace` | 238 | local or newly generated |
| `build/conformance/T05/T05.dut.trace` | 170 | local or newly generated |
| `build/conformance/T06/T06.dut.trace` | 170 | local or newly generated |
| `build/conformance/T07/T07.dut.trace` | 102 | local or newly generated |
| `build/conformance/T08/T08.dut.trace` | 102 | local or newly generated |
| `build/conformance/T09/T09.dut.trace` | 238 | local or newly generated |
| `build/conformance/T10/T10.dut.trace` | 306 | local or newly generated |
| `build/conformance/T11/T11.dut.trace` | 204 | local or newly generated |
| `build/conformance/T12/T12.dut.trace` | 136 | local or newly generated |
| `build/conformance/T13/T13.dut.trace` | 714 | local or newly generated |
| `build/conformance/T14/T14.dut.trace` | 272 | local or newly generated |
| `build/conformance/T15/T15.dut.trace` | 340 | local or newly generated |
| `build/conformance/T16/T16.dut.trace` | 238 | local or newly generated |
| `build/conformance/T17/T17.dut.trace` | 238 | local or newly generated |
| `build/conformance/T18/T18.dut.trace` | 340 | local or newly generated |
| `build/conformance/T19/T19.dut.trace` | 170 | local or newly generated |
| `build/conformance/T20/T20.dut.trace` | 102 | local or newly generated |
| `build/conformance/T21/T21.dut.trace` | 238 | local or newly generated |
| `build/conformance/T22/T22.dut.trace` | 170 | local or newly generated |
| `build/conformance/T23/T23.dut.trace` | 170 | local or newly generated |
| `build/conformance/T24/T24.dut.trace` | 374 | local or newly generated |
| `build/conformance/T25/T25.dut.trace` | 238 | local or newly generated |
| `build/conformance/T26/T26.dut.trace` | 340 | local or newly generated |
| `build/conformance/T27/T27.dut.trace` | 238 | local or newly generated |
| `build/conformance/T28/T28.dut.trace` | 204 | local or newly generated |
| `build/conformance/T29/T29.dut.trace` | 204 | local or newly generated |
| `build/conformance/T30/T30.dut.trace` | 26248 | local or newly generated |
| `build/conformance/T31/T31.dut.trace` | 136 | local or newly generated |
| `build/conformance/T32/T32.dut.trace` | 136 | local or newly generated |
| `build/conformance/T33/T33.dut.trace` | 204 | local or newly generated |
| `build/conformance/T34/T34.dut.trace` | 136 | local or newly generated |
| `build/conformance/T35/T35.dut.trace` | 272 | local or newly generated |
| `build/conformance/T36/T36.dut.trace` | 1734 | local or newly generated |
| `build/conformance/T37/T37.dut.trace` | 1496 | local or newly generated |
| `build/conformance/T38/T38.dut.trace` | 16252 | local or newly generated |
| `build/conformance/T39/T39.dut.trace` | 714 | local or newly generated |
| `build/conformance/T40/T40.dut.trace` | 170 | local or newly generated |
| `build/dashboard-live/compare_loop.gtkw` | 1314 | local or newly generated |
| `build/dashboard-live/compare_loop.vcd` | 31426 | local or newly generated |
| `build/dashboard-live/interrupt_smoke.gtkw` | 1614 | local or newly generated |
| `build/dashboard-live/interrupt_smoke.vcd` | 119471 | local or newly generated |
| `build/dashboard-live/ldi_add.gtkw` | 1314 | local or newly generated |
| `build/dashboard-live/ldi_add.vcd` | 17784 | local or newly generated |
| `build/dashboard-live/walkthrough.gtkw` | 1314 | local or newly generated |
| `build/dashboard-live/walkthrough.vcd` | 29887 | local or newly generated |
| `build/documentation-browser/engineering-1440.png` | 120036 | local or newly generated |
| `build/documentation-browser/engineering-390.png` | 40187 | local or newly generated |
| `build/documentation-browser/results.json` | 1211 | local or newly generated |
| `build/documentation-browser/review-1440.png` | 97171 | local or newly generated |
| `build/documentation-browser/review-390.png` | 43569 | local or newly generated |
| `build/documentation-browser/waveforms-1440.png` | 176033 | local or newly generated |
| `build/documentation-browser/waveforms-390.png` | 55188 | local or newly generated |
| `build/documentation-viewer/add.gtkw` | 440 | local or newly generated |
| `build/documentation-viewer/add.tcl` | 40 | local or newly generated |
| `build/documentation-viewer/add.vcd` | 15307 | local or newly generated |
| `build/documentation-viewer/alu.gtkw` | 197 | local or newly generated |
| `build/documentation-viewer/alu.tcl` | 35 | local or newly generated |
| `build/documentation-viewer/alu.vcd` | 4490 | local or newly generated |
| `build/documentation-viewer/branch.gtkw` | 401 | local or newly generated |
| `build/documentation-viewer/branch.tcl` | 41 | local or newly generated |
| `build/documentation-viewer/branch.vcd` | 26024 | local or newly generated |
| `build/documentation-viewer/configure.gtkw` | 530 | local or newly generated |
| `build/documentation-viewer/configure.tcl` | 41 | local or newly generated |
| `build/documentation-viewer/configure.vcd` | 95855 | local or newly generated |
| `build/documentation-viewer/control.gtkw` | 304 | local or newly generated |
| `build/documentation-viewer/control.tcl` | 36 | local or newly generated |
| `build/documentation-viewer/control.vcd` | 26694 | local or newly generated |
| `build/documentation-viewer/decode.gtkw` | 321 | local or newly generated |
| `build/documentation-viewer/decode.tcl` | 34 | local or newly generated |
| `build/documentation-viewer/decode.vcd` | 2466 | local or newly generated |
| `build/documentation-viewer/flags.gtkw` | 166 | local or newly generated |
| `build/documentation-viewer/flags.tcl` | 35 | local or newly generated |
| `build/documentation-viewer/flags.vcd` | 1202 | local or newly generated |
| `build/documentation-viewer/handshake.gtkw` | 450 | local or newly generated |
| `build/documentation-viewer/handshake.tcl` | 41 | local or newly generated |
| `build/documentation-viewer/handshake.vcd` | 24670 | local or newly generated |
| `build/documentation-viewer/io.gtkw` | 225 | local or newly generated |
| `build/documentation-viewer/io.tcl` | 35 | local or newly generated |
| `build/documentation-viewer/io.vcd` | 3713 | local or newly generated |
| `build/documentation-viewer/ldi.gtkw` | 370 | local or newly generated |
| `build/documentation-viewer/ldi.tcl` | 39 | local or newly generated |
| `build/documentation-viewer/ldi.vcd` | 15307 | local or newly generated |
| `build/documentation-viewer/pc.gtkw` | 198 | local or newly generated |
| `build/documentation-viewer/pc.tcl` | 39 | local or newly generated |
| `build/documentation-viewer/pc.vcd` | 1512 | local or newly generated |
| `build/documentation-viewer/pwm-duty-0.gtkw` | 235 | local or newly generated |
| `build/documentation-viewer/pwm-duty-0.tcl` | 42 | local or newly generated |
| `build/documentation-viewer/pwm-duty-0.vcd` | 115155 | local or newly generated |
| `build/documentation-viewer/pwm-duty-128.gtkw` | 235 | local or newly generated |
| `build/documentation-viewer/pwm-duty-128.tcl` | 43 | local or newly generated |
| `build/documentation-viewer/pwm-duty-128.vcd` | 115155 | local or newly generated |
| `build/documentation-viewer/pwm-duty-191.gtkw` | 235 | local or newly generated |
| `build/documentation-viewer/pwm-duty-191.tcl` | 44 | local or newly generated |
| `build/documentation-viewer/pwm-duty-191.vcd` | 115155 | local or newly generated |
| `build/documentation-viewer/pwm-duty-255.gtkw` | 235 | local or newly generated |
| `build/documentation-viewer/pwm-duty-255.tcl` | 45 | local or newly generated |
| `build/documentation-viewer/pwm-duty-255.vcd` | 115155 | local or newly generated |
| `build/documentation-viewer/pwm-duty-64.gtkw` | 235 | local or newly generated |
| `build/documentation-viewer/pwm-duty-64.tcl` | 43 | local or newly generated |
| `build/documentation-viewer/pwm-duty-64.vcd` | 115155 | local or newly generated |
| `build/documentation-viewer/pwm.gtkw` | 415 | local or newly generated |
| `build/documentation-viewer/pwm.tcl` | 41 | local or newly generated |
| `build/documentation-viewer/pwm.vcd` | 8627 | local or newly generated |
| `build/documentation-viewer/ram.gtkw` | 491 | local or newly generated |
| `build/documentation-viewer/ram.tcl` | 41 | local or newly generated |
| `build/documentation-viewer/ram.vcd` | 24670 | local or newly generated |
| `build/documentation-viewer/response.gtkw` | 286 | local or newly generated |
| `build/documentation-viewer/response.tcl` | 40 | local or newly generated |
| `build/documentation-viewer/response.vcd` | 10086 | local or newly generated |
| `build/documentation-viewer/rf.gtkw` | 271 | local or newly generated |
| `build/documentation-viewer/rf.tcl` | 41 | local or newly generated |
| `build/documentation-viewer/rf.vcd` | 3251 | local or newly generated |
| `build/documentation-viewer/rom.gtkw` | 126 | local or newly generated |
| `build/documentation-viewer/rom.tcl` | 35 | local or newly generated |
| `build/documentation-viewer/rom.vcd` | 1491 | local or newly generated |
| `build/documentation-viewer/system.gtkw` | 705 | local or newly generated |
| `build/documentation-viewer/system.tcl` | 43 | local or newly generated |
| `build/documentation-viewer/system.vcd` | 95855 | local or newly generated |
| `build/documentation-viewer/timer.gtkw` | 294 | local or newly generated |
| `build/documentation-viewer/timer.tcl` | 43 | local or newly generated |
| `build/documentation-viewer/timer.vcd` | 551166 | local or newly generated |
| `build/documentation-viewer/timers.gtkw` | 546 | local or newly generated |
| `build/documentation-viewer/timers.tcl` | 40 | local or newly generated |
| `build/documentation-viewer/timers.vcd` | 14391 | local or newly generated |
| `build/documentation-viewer/uart.gtkw` | 383 | local or newly generated |
| `build/documentation-viewer/uart.tcl` | 42 | local or newly generated |
| `build/documentation-viewer/uart.vcd` | 212482 | local or newly generated |
| `build/documentation-viewer/unit-ram.gtkw` | 188 | local or newly generated |
| `build/documentation-viewer/unit-ram.tcl` | 41 | local or newly generated |
| `build/documentation-viewer/unit-ram.vcd` | 59196 | local or newly generated |
| `build/engineering-preview/contact-1.png` | 592815 | local or newly generated |
| `build/engineering-preview/contact-2.png` | 650043 | local or newly generated |
| `build/engineering-preview/contact-3.png` | 694444 | local or newly generated |
| `build/engineering-preview/contact-4.png` | 177604 | local or newly generated |
| `build/engineering-preview/page-01.png` | 77569 | local or newly generated |
| `build/engineering-preview/page-02.png` | 84560 | local or newly generated |
| `build/engineering-preview/page-03.png` | 91763 | local or newly generated |
| `build/engineering-preview/page-04.png` | 63404 | local or newly generated |
| `build/engineering-preview/page-05.png` | 91544 | local or newly generated |
| `build/engineering-preview/page-06.png` | 116696 | local or newly generated |
| `build/engineering-preview/page-07.png` | 107230 | local or newly generated |
| `build/engineering-preview/page-08.png` | 125753 | local or newly generated |
| `build/engineering-preview/page-09.png` | 94294 | local or newly generated |
| `build/engineering-preview/page-10.png` | 115061 | local or newly generated |
| `build/engineering-preview/page-11.png` | 131160 | local or newly generated |
| `build/engineering-preview/page-12.png` | 120263 | local or newly generated |
| `build/engineering-preview/page-13.png` | 108683 | local or newly generated |
| `build/engineering-preview/page-14.png` | 115440 | local or newly generated |
| `build/engineering-preview/page-15.png` | 113703 | local or newly generated |
| `build/engineering-preview/page-16.png` | 111821 | local or newly generated |
| `build/engineering-preview/page-17.png` | 142070 | local or newly generated |
| `build/engineering-preview/page-18.png` | 122692 | local or newly generated |
| `build/engineering-preview/page-19.png` | 114284 | local or newly generated |
| `build/engineering-preview/page-20.png` | 42283 | local or newly generated |
| `build/engineering-preview/page-21.png` | 131459 | local or newly generated |
| `build/engineering-preview/page-22.png` | 116368 | local or newly generated |
| `build/engineering-preview/page-23.png` | 128962 | local or newly generated |
| `build/engineering-preview/page-24.png` | 116418 | local or newly generated |
| `build/engineering-preview/page-25.png` | 108164 | local or newly generated |
| `build/engineering-preview/page-26.png` | 95005 | local or newly generated |
| `build/engineering-preview/page-27.png` | 92749 | local or newly generated |
| `build/engineering-preview/page-28.png` | 154440 | local or newly generated |
| `build/engineering-preview/page-29.png` | 144988 | local or newly generated |
| `build/engineering-preview/page-30.png` | 110243 | local or newly generated |
| `build/engineering-preview/page-31.png` | 133755 | local or newly generated |
| `build/engineering-preview/page-32.png` | 156698 | local or newly generated |
| `build/engineering-preview/page-33.png` | 119132 | local or newly generated |
| `build/engineering-preview/page-34.png` | 102888 | local or newly generated |
| `build/engineering-preview/page-35.png` | 96041 | local or newly generated |
| `build/engineering-preview/page-36.png` | 102457 | local or newly generated |
| `build/engineering-preview/page-37.png` | 94984 | local or newly generated |
| `build/engineering-preview/page-38.png` | 85170 | local or newly generated |
| `build/engineering-preview/page-39.png` | 72277 | local or newly generated |
| `build/engineering-preview/page-40.png` | 79775 | local or newly generated |
| `build/engineering-preview/page-41.png` | 78988 | local or newly generated |
| `build/engineering-preview/page-42.png` | 85152 | local or newly generated |
| `build/engineering-preview/page-43.png` | 72268 | local or newly generated |
| `build/engineering-preview/page-44.png` | 79031 | local or newly generated |
| `build/final-dashboard-server-error.log` | 0 | local or newly generated |
| `build/final-dashboard-server.log` | 42 | local or newly generated |
| `build/final-gate/dsd8_cpu.v` | 486545 | local or newly generated |
| `build/final-gate/dsd8_interrupt_top.v` | 664444 | local or newly generated |
| `build/final-gate/dsd8_uart_top.v` | 538299 | local or newly generated |
| `build/final-gate/interrupt_controller.v` | 61489 | local or newly generated |
| `build/final-gate/pwm_controller.v` | 50737 | local or newly generated |
| `build/final-gate/T01.trace` | 306 | local or newly generated |
| `build/final-gate/T02.trace` | 204 | local or newly generated |
| `build/final-gate/T03.trace` | 306 | local or newly generated |
| `build/final-gate/T04.trace` | 238 | local or newly generated |
| `build/final-gate/T05.trace` | 170 | local or newly generated |
| `build/final-gate/T06.trace` | 170 | local or newly generated |
| `build/final-gate/T07.trace` | 102 | local or newly generated |
| `build/final-gate/T08.trace` | 102 | local or newly generated |
| `build/final-gate/T09.trace` | 238 | local or newly generated |
| `build/final-gate/T10.trace` | 306 | local or newly generated |
| `build/final-gate/T11.trace` | 204 | local or newly generated |
| `build/final-gate/T12.trace` | 136 | local or newly generated |
| `build/final-gate/T13.trace` | 714 | local or newly generated |
| `build/final-gate/T14.trace` | 272 | local or newly generated |
| `build/final-gate/T15.trace` | 340 | local or newly generated |
| `build/final-gate/T16.trace` | 238 | local or newly generated |
| `build/final-gate/T17.trace` | 238 | local or newly generated |
| `build/final-gate/T18.trace` | 340 | local or newly generated |
| `build/final-gate/T19.trace` | 170 | local or newly generated |
| `build/final-gate/T20.trace` | 102 | local or newly generated |
| `build/final-gate/T21.trace` | 238 | local or newly generated |
| `build/final-gate/T22.trace` | 170 | local or newly generated |
| `build/final-gate/T23.trace` | 170 | local or newly generated |
| `build/final-gate/T24.trace` | 374 | local or newly generated |
| `build/final-gate/T25.trace` | 238 | local or newly generated |
| `build/final-gate/T26.trace` | 340 | local or newly generated |
| `build/final-gate/T27.trace` | 238 | local or newly generated |
| `build/final-gate/T28.trace` | 204 | local or newly generated |
| `build/final-gate/T29.trace` | 204 | local or newly generated |
| `build/final-gate/T30.trace` | 26248 | local or newly generated |
| `build/final-gate/T31.trace` | 136 | local or newly generated |
| `build/final-gate/T32.trace` | 136 | local or newly generated |
| `build/final-gate/T33.trace` | 204 | local or newly generated |
| `build/final-gate/T34.trace` | 136 | local or newly generated |
| `build/final-gate/T35.trace` | 272 | local or newly generated |
| `build/final-gate/T36.trace` | 1734 | local or newly generated |
| `build/final-gate/T37.trace` | 1496 | local or newly generated |
| `build/final-gate/T38.trace` | 16252 | local or newly generated |
| `build/final-gate/T39.trace` | 714 | local or newly generated |
| `build/final-gate/T40.trace` | 170 | local or newly generated |
| `build/gtkwave/pwm_demo_zoom.tcl` | 41 | local or newly generated |
| `build/interrupt_smoke.hex` | 2560 | local or newly generated |
| `build/interrupt_smoke_reassembled.hex` | 2560 | local or newly generated |
| `build/negative-controls/dsd8_cpu.v` | 8641 | local or newly generated |
| `build/negative-controls/io_bus.v` | 3303 | local or newly generated |
| `build/negative-controls/tb_alu_example.v` | 5785 | local or newly generated |
| `build/negative-controls/tb_alu_random.v` | 8269 | local or newly generated |
| `build/negative-controls/tb_cpu_handshake.v` | 2151 | local or newly generated |
| `build/negative-controls/tb_io_bus.v` | 2997 | local or newly generated |
| `build/partner/imported.v` | 2158 | local or newly generated |
| `build/partner/result.json` | 272 | local or newly generated |
| `build/presentation_assets/add.png` | 42053 | local or newly generated |
| `build/presentation_assets/branch_loop.png` | 53446 | local or newly generated |
| `build/presentation_assets/concurrent.png` | 51240 | local or newly generated |
| `build/presentation_assets/ldi.png` | 32002 | local or newly generated |
| `build/presentation_assets/pwm-duty-sweep.png` | 45007 | local or newly generated |
| `build/presentation_assets/uart-current.png` | 32661 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-1.png` | 83612 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-2.png` | 94643 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-3.png` | 82139 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-4.png` | 68152 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-5.png` | 81359 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-6.png` | 91942 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-7.png` | 78137 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-8.png` | 94403 | local or newly generated |
| `build/report-preview/TrySync_Design_Report-contact.png` | 735111 | local or newly generated |
| `build/report-preview/TrySync_Verification_Report-1.png` | 85331 | local or newly generated |
| `build/report-preview/TrySync_Verification_Report-2.png` | 89252 | local or newly generated |
| `build/report-preview/TrySync_Verification_Report-3.png` | 77920 | local or newly generated |
| `build/report-preview/TrySync_Verification_Report-4.png` | 82303 | local or newly generated |
| `build/report-preview/TrySync_Verification_Report-5.png` | 109256 | local or newly generated |
| `build/report-preview/TrySync_Verification_Report-contact.png` | 503036 | local or newly generated |
| `build/spec/C01.dut.trace` | 306 | local or newly generated |
| `build/spec/C01.hex` | 2560 | local or newly generated |
| `build/spec/C01.vcd` | 20163 | local or newly generated |
| `build/spec/C02.dut.trace` | 204 | local or newly generated |
| `build/spec/C02.hex` | 2560 | local or newly generated |
| `build/spec/C02.vcd` | 16790 | local or newly generated |
| `build/spec/C03.dut.trace` | 4386 | local or newly generated |
| `build/spec/C03.hex` | 2560 | local or newly generated |
| `build/spec/C03.vcd` | 135635 | local or newly generated |
| `build/spec/C04.dut.trace` | 238 | local or newly generated |
| `build/spec/C04.hex` | 2560 | local or newly generated |
| `build/spec/C04.vcd` | 18017 | local or newly generated |
| `build/spec/C05.dut.trace` | 170 | local or newly generated |
| `build/spec/C05.hex` | 2560 | local or newly generated |
| `build/spec/C05.vcd` | 13884 | local or newly generated |
| `build/spec/C06.dut.trace` | 170 | local or newly generated |
| `build/spec/C06.hex` | 2560 | local or newly generated |
| `build/spec/C06.vcd` | 16708 | local or newly generated |
| `build/spec/C07.dut.trace` | 102 | local or newly generated |
| `build/spec/C07.hex` | 2560 | local or newly generated |
| `build/spec/C07.vcd` | 14924 | local or newly generated |
| `build/spec/C08.dut.trace` | 102 | local or newly generated |
| `build/spec/C08.hex` | 2560 | local or newly generated |
| `build/spec/C08.vcd` | 15054 | local or newly generated |
| `build/spec/C09.dut.trace` | 26214 | local or newly generated |
| `build/spec/C09.hex` | 2560 | local or newly generated |
| `build/spec/C09.vcd` | 692735 | local or newly generated |
| `build/spec/C10.dut.trace` | 306 | local or newly generated |
| `build/spec/C10.hex` | 2560 | local or newly generated |
| `build/spec/C10.vcd` | 19635 | local or newly generated |
| `build/spec/C11.dut.trace` | 204 | local or newly generated |
| `build/spec/C11.hex` | 2560 | local or newly generated |
| `build/spec/C11.vcd` | 17224 | local or newly generated |
| `build/spec/C12.dut.trace` | 136 | local or newly generated |
| `build/spec/C12.hex` | 2560 | local or newly generated |
| `build/spec/C12.vcd` | 15222 | local or newly generated |
| `build/spec/C13.dut.trace` | 70856 | local or newly generated |
| `build/spec/C13.hex` | 2560 | local or newly generated |
| `build/spec/C13.vcd` | 2036261 | local or newly generated |
| `build/spec/C14.dut.trace` | 272 | local or newly generated |
| `build/spec/C14.hex` | 2560 | local or newly generated |
| `build/spec/C14.vcd` | 17950 | local or newly generated |
| `build/spec/C15.dut.trace` | 340 | local or newly generated |
| `build/spec/C15.hex` | 2560 | local or newly generated |
| `build/spec/C15.vcd` | 21181 | local or newly generated |
| `build/spec/C16.dut.trace` | 238 | local or newly generated |
| `build/spec/C16.hex` | 2560 | local or newly generated |
| `build/spec/C16.vcd` | 18318 | local or newly generated |
| `build/spec/C17.dut.trace` | 238 | local or newly generated |
| `build/spec/C17.hex` | 2560 | local or newly generated |
| `build/spec/C17.vcd` | 18483 | local or newly generated |
| `build/spec/C18.dut.trace` | 340 | local or newly generated |
| `build/spec/C18.hex` | 2560 | local or newly generated |
| `build/spec/C18.vcd` | 21071 | local or newly generated |
| `build/spec/C19.dut.trace` | 170 | local or newly generated |
| `build/spec/C19.hex` | 2560 | local or newly generated |
| `build/spec/C19.vcd` | 16001 | local or newly generated |
| `build/spec/C20.dut.trace` | 102 | local or newly generated |
| `build/spec/C20.hex` | 2560 | local or newly generated |
| `build/spec/C20.vcd` | 14591 | local or newly generated |
| `build/spec/C21.dut.trace` | 238 | local or newly generated |
| `build/spec/C21.hex` | 2560 | local or newly generated |
| `build/spec/C21.vcd` | 18259 | local or newly generated |
| `build/spec/C22.dut.trace` | 884 | local or newly generated |
| `build/spec/C22.hex` | 2560 | local or newly generated |
| `build/spec/C22.vcd` | 36725 | local or newly generated |
| `build/spec/C23.dut.trace` | 272 | local or newly generated |
| `build/spec/C23.hex` | 2560 | local or newly generated |
| `build/spec/C23.vcd` | 17478 | local or newly generated |
| `build/spec/C24.dut.trace` | 1394 | local or newly generated |
| `build/spec/C24.hex` | 2560 | local or newly generated |
| `build/spec/C24.vcd` | 44705 | local or newly generated |
| `build/spec/C25.dut.trace` | 1394 | local or newly generated |
| `build/spec/C25.hex` | 2560 | local or newly generated |
| `build/spec/C25.vcd` | 44925 | local or newly generated |
| `build/spec/C26.dut.trace` | 136 | local or newly generated |
| `build/spec/C26.hex` | 2560 | local or newly generated |
| `build/spec/C26.vcd` | 15312 | local or newly generated |
| `build/spec/C27.dut.trace` | 238 | local or newly generated |
| `build/spec/C27.hex` | 2560 | local or newly generated |
| `build/spec/C27.vcd` | 17336 | local or newly generated |
| `build/spec/C28.dut.trace` | 272 | local or newly generated |
| `build/spec/C28.hex` | 2560 | local or newly generated |
| `build/spec/C28.vcd` | 19173 | local or newly generated |
| `build/spec/C29.dut.trace` | 6868 | local or newly generated |
| `build/spec/C29.hex` | 2560 | local or newly generated |
| `build/spec/C29.vcd` | 180689 | local or newly generated |
| `build/spec/C30.dut.trace` | 26248 | local or newly generated |
| `build/spec/C30.hex` | 2560 | local or newly generated |
| `build/spec/C30.vcd` | 807076 | local or newly generated |
| `build/spec/C31.dut.trace` | 136 | local or newly generated |
| `build/spec/C31.hex` | 2560 | local or newly generated |
| `build/spec/C31.vcd` | 15453 | local or newly generated |
| `build/spec/C32.dut.trace` | 136 | local or newly generated |
| `build/spec/C32.hex` | 2560 | local or newly generated |
| `build/spec/C32.vcd` | 15648 | local or newly generated |
| `build/spec/C33.dut.trace` | 204 | local or newly generated |
| `build/spec/C33.hex` | 2560 | local or newly generated |
| `build/spec/C33.vcd` | 16972 | local or newly generated |
| `build/spec/C34.dut.trace` | 43622 | local or newly generated |
| `build/spec/C34.hex` | 2560 | local or newly generated |
| `build/spec/C34.vcd` | 1444942 | local or newly generated |
| `build/spec/C35.dut.trace` | 408 | local or newly generated |
| `build/spec/C35.hex` | 2560 | local or newly generated |
| `build/spec/C35.vcd` | 22793 | local or newly generated |
| `build/spec/C36.dut.trace` | 1734 | local or newly generated |
| `build/spec/C36.hex` | 2560 | local or newly generated |
| `build/spec/C36.vcd` | 58717 | local or newly generated |
| `build/spec/C37.dut.trace` | 1496 | local or newly generated |
| `build/spec/C37.hex` | 2560 | local or newly generated |
| `build/spec/C37.vcd` | 53520 | local or newly generated |
| `build/spec/C38.dut.trace` | 16252 | local or newly generated |
| `build/spec/C38.hex` | 2560 | local or newly generated |
| `build/spec/C38.vcd` | 481893 | local or newly generated |
| `build/spec/C39.dut.trace` | 3400 | local or newly generated |
| `build/spec/C39.hex` | 2560 | local or newly generated |
| `build/spec/C39.vcd` | 108333 | local or newly generated |
| `build/spec/C40.vcd` | 212418 | local or newly generated |
| `build/spec-ci/C24.vcd.gz` | 8192 | local or newly generated |
| `build/spec-ci/C25.vcd.gz` | 7961 | local or newly generated |
| `build/spec-ci/C29.vcd.gz` | 26527 | local or newly generated |
| `build/spec-ci/C34.vcd.gz` | 136948 | local or newly generated |
| `build/spec-ci/C35.vcd.gz` | 5382 | local or newly generated |
| `build/spec-ci/C36.vcd.gz` | 8135 | local or newly generated |
| `build/spec-ci/C37.vcd.gz` | 7956 | local or newly generated |
| `build/spec-ci/C39.vcd.gz` | 14533 | local or newly generated |
| `build/spec-ci/C40.vcd.gz` | 17165 | local or newly generated |
| `build/spec-ci/CONFORMANCE_REPORT.md` | 5131 | local or newly generated |
| `build/spec-ci/contracts.zip` | 115234 | local or newly generated |
| `build/spec-ci/results.json` | 21659 | local or newly generated |
| `build/synthesis/cpu-compile.log` | 0 | local or newly generated |
| `build/synthesis/dsd8_cpu/mapped.json` | 3178787 | local or newly generated |
| `build/synthesis/dsd8_cpu/mapped.v` | 486545 | local or newly generated |
| `build/synthesis/dsd8_cpu/run.ys` | 293 | local or newly generated |
| `build/synthesis/dsd8_cpu/stat.json` | 5837 | local or newly generated |
| `build/synthesis/dsd8_cpu/synthesis.log` | 411539 | local or newly generated |
| `build/synthesis/dsd8_interrupt_top/mapped.json` | 4961627 | local or newly generated |
| `build/synthesis/dsd8_interrupt_top/mapped.v` | 664444 | local or newly generated |
| `build/synthesis/dsd8_interrupt_top/run.ys` | 408 | local or newly generated |
| `build/synthesis/dsd8_interrupt_top/stat.json` | 10764 | local or newly generated |
| `build/synthesis/dsd8_interrupt_top/synthesis.log` | 640893 | local or newly generated |
| `build/synthesis/dsd8_uart_top/mapped.json` | 3660002 | local or newly generated |
| `build/synthesis/dsd8_uart_top/mapped.v` | 538299 | local or newly generated |
| `build/synthesis/dsd8_uart_top/run.ys` | 372 | local or newly generated |
| `build/synthesis/dsd8_uart_top/stat.json` | 8662 | local or newly generated |
| `build/synthesis/dsd8_uart_top/synthesis.log` | 534284 | local or newly generated |
| `build/synthesis/interrupt_controller/mapped.json` | 619974 | local or newly generated |
| `build/synthesis/interrupt_controller/mapped.v` | 61489 | local or newly generated |
| `build/synthesis/interrupt_controller/run.ys` | 353 | local or newly generated |
| `build/synthesis/interrupt_controller/stat.json` | 1511 | local or newly generated |
| `build/synthesis/interrupt_controller/synthesis.log` | 45121 | local or newly generated |
| `build/synthesis/io_bus/mapped.json` | 422657 | local or newly generated |
| `build/synthesis/io_bus/mapped.v` | 45217 | local or newly generated |
| `build/synthesis/io_bus/run.ys` | 316 | local or newly generated |
| `build/synthesis/io_bus/stat.json` | 2576 | local or newly generated |
| `build/synthesis/io_bus/synthesis.log` | 83804 | local or newly generated |
| `build/synthesis/pwm_controller/mapped.json` | 563185 | local or newly generated |
| `build/synthesis/pwm_controller/mapped.v` | 50737 | local or newly generated |
| `build/synthesis/pwm_controller/run.ys` | 323 | local or newly generated |
| `build/synthesis/pwm_controller/stat.json` | 2220 | local or newly generated |
| `build/synthesis/pwm_controller/synthesis.log` | 49529 | local or newly generated |
| `build/synthesis/system-gate.vcd` | 466895 | local or newly generated |
| `build/synthesis/T01.trace` | 306 | local or newly generated |
| `build/synthesis/T02.trace` | 204 | local or newly generated |
| `build/synthesis/T03.trace` | 306 | local or newly generated |
| `build/synthesis/T04.trace` | 238 | local or newly generated |
| `build/synthesis/T05.trace` | 170 | local or newly generated |
| `build/synthesis/T06.trace` | 170 | local or newly generated |
| `build/synthesis/T07.trace` | 102 | local or newly generated |
| `build/synthesis/T08.trace` | 102 | local or newly generated |
| `build/synthesis/T09.trace` | 238 | local or newly generated |
| `build/synthesis/T10.trace` | 306 | local or newly generated |
| `build/synthesis/T11.trace` | 204 | local or newly generated |
| `build/synthesis/T12.trace` | 136 | local or newly generated |
| `build/synthesis/T13.trace` | 714 | local or newly generated |
| `build/synthesis/T14.trace` | 272 | local or newly generated |
| `build/synthesis/T15.trace` | 340 | local or newly generated |
| `build/synthesis/T16.trace` | 238 | local or newly generated |
| `build/synthesis/T17.trace` | 238 | local or newly generated |
| `build/synthesis/T18.trace` | 340 | local or newly generated |
| `build/synthesis/T19.trace` | 170 | local or newly generated |
| `build/synthesis/T20.trace` | 102 | local or newly generated |
| `build/synthesis/T21.trace` | 238 | local or newly generated |
| `build/synthesis/T22.trace` | 170 | local or newly generated |
| `build/synthesis/T23.trace` | 170 | local or newly generated |
| `build/synthesis/T24.trace` | 374 | local or newly generated |
| `build/synthesis/T25.trace` | 238 | local or newly generated |
| `build/synthesis/T26.trace` | 340 | local or newly generated |
| `build/synthesis/T27.trace` | 238 | local or newly generated |
| `build/synthesis/T28.trace` | 204 | local or newly generated |
| `build/synthesis/T29.trace` | 204 | local or newly generated |
| `build/synthesis/T30.trace` | 26248 | local or newly generated |
| `build/synthesis/T31.trace` | 136 | local or newly generated |
| `build/synthesis/T32.trace` | 136 | local or newly generated |
| `build/synthesis/T33.trace` | 204 | local or newly generated |
| `build/synthesis/T34.trace` | 136 | local or newly generated |
| `build/synthesis/T35.trace` | 272 | local or newly generated |
| `build/synthesis/T36.trace` | 1734 | local or newly generated |
| `build/synthesis/T37.trace` | 1496 | local or newly generated |
| `build/synthesis/T38.trace` | 16252 | local or newly generated |
| `build/synthesis/T39.trace` | 714 | local or newly generated |
| `build/synthesis/T40.trace` | 170 | local or newly generated |
| `build/synthesis/tb_cpu_handshake-compile.log` | 0 | local or newly generated |
| `build/synthesis/tb_cpu_handshake.log` | 80 | local or newly generated |
| `build/synthesis/tb_interrupt_controller-compile.log` | 0 | local or newly generated |
| `build/synthesis/tb_interrupt_controller.log` | 95 | local or newly generated |
| `build/synthesis/tb_pwm_demo-compile.log` | 0 | local or newly generated |
| `build/synthesis/tb_pwm_demo.log` | 71 | local or newly generated |
| `build/synthesis/tb_pwm_duty_sweep-compile.log` | 0 | local or newly generated |
| `build/synthesis/tb_pwm_duty_sweep.log` | 503 | local or newly generated |
| `build/synthesis/tb_synth_system-compile.log` | 0 | local or newly generated |
| `build/synthesis/tb_synth_system.log` | 244 | local or newly generated |
| `build/synthesis/tb_uart_gate-compile.log` | 0 | local or newly generated |
| `build/synthesis/tb_uart_gate.log` | 128 | local or newly generated |
| `build/synthesis/uart/mapped.json` | 162709 | local or newly generated |
| `build/synthesis/uart/mapped.v` | 17714 | local or newly generated |
| `build/synthesis/uart/run.ys` | 273 | local or newly generated |
| `build/synthesis/uart/stat.json` | 1609 | local or newly generated |
| `build/synthesis/uart/synthesis.log` | 39629 | local or newly generated |
| `build/unit/results.json` | 1813 | local or newly generated |
| `build/unit/tb_alu.log` | 86 | local or newly generated |
| `build/unit/tb_alu_example.log` | 74 | local or newly generated |
| `build/unit/tb_alu_random.log` | 1116 | local or newly generated |
| `build/unit/tb_control_unit.log` | 102 | local or newly generated |
| `build/unit/tb_cpu_handshake.log` | 83 | local or newly generated |
| `build/unit/tb_dashboard_live.log` | 112 | local or newly generated |
| `build/unit/tb_data_memory.log` | 99 | local or newly generated |
| `build/unit/tb_dsd8_interrupt_top.log` | 108 | local or newly generated |
| `build/unit/tb_dsd8_top.log` | 137 | local or newly generated |
| `build/unit/tb_flags_reg.log` | 93 | local or newly generated |
| `build/unit/tb_instr_decoder.log` | 100 | local or newly generated |
| `build/unit/tb_instr_memory.log` | 80 | local or newly generated |
| `build/unit/tb_interrupt_controller.log` | 98 | local or newly generated |
| `build/unit/tb_io_bus.log` | 88 | local or newly generated |
| `build/unit/tb_prog_counter.log` | 100 | local or newly generated |
| `build/unit/tb_pwm_controller.log` | 89 | local or newly generated |
| `build/unit/tb_pwm_demo.log` | 74 | local or newly generated |
| `build/unit/tb_pwm_duty_sweep.log` | 506 | local or newly generated |
| `build/unit/tb_register_file.log` | 103 | local or newly generated |
| `build/unit/tb_standard_io.log` | 311 | local or newly generated |
| `build/unit/tb_standard_optional.log` | 149 | local or newly generated |
| `build/unit/tb_uart.log` | 137 | local or newly generated |
| `build/unit/tb_uart_echo.log` | 249 | local or newly generated |
| `build/viewer/configure.gtkw` | 540 | local or newly generated |
| `build/viewer/configure.tcl` | 41 | local or newly generated |
| `build/viewer/fetch.gtkw` | 320 | local or newly generated |
| `build/viewer/fetch.tcl` | 36 | local or newly generated |
| `build/viewer/pwm.gtkw` | 340 | local or newly generated |
| `build/viewer/pwm.tcl` | 41 | local or newly generated |
| `build/viewer/tb_dsd8_interrupt_top.vcd` | 90261 | local or newly generated |
| `build/viewer/tb_dsd8_T36.vcd` | 51959 | local or newly generated |
| `build/viewer/tb_dsd8_top.vcd` | 22138 | local or newly generated |
| `build/viewer/tb_interrupt_controller.vcd` | 14391 | local or newly generated |
| `build/viewer/tb_pwm_demo.vcd` | 8627 | local or newly generated |
| `build/viewer/timers.gtkw` | 556 | local or newly generated |
| `build/viewer/timers.tcl` | 40 | local or newly generated |
| `build/viewer/transfer.gtkw` | 438 | local or newly generated |
| `build/viewer/transfer.tcl` | 41 | local or newly generated |
| `build/visual-review/dashboard-1.png` | 547583 | local or newly generated |
| `build/visual-review/dashboard-2.png` | 665494 | local or newly generated |
| `build/visual-review/dashboard-3.png` | 258943 | local or newly generated |
| `build/visual-review/waveforms-1.png` | 392692 | local or newly generated |
| `build/visual-review/waveforms-2.png` | 338694 | local or newly generated |
| `build/visual-review/waveforms-3.png` | 260751 | local or newly generated |
| `build/visual-review/waveforms-4.png` | 223689 | local or newly generated |
| `build/visual-review/waveforms-5.png` | 160587 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/__init__.py` | 5145 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/_compat.py` | 17939 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/_termui_impl.py` | 32697 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/_textwrap.py` | 6270 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/_utils.py` | 1259 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/_winconsole.py` | 8413 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/core.py` | 149005 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/decorators.py` | 21744 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/exceptions.py` | 11862 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/formatting.py` | 10444 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/globals.py` | 1923 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/parser.py` | 19052 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/shell_completion.py` | 26058 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/termui.py` | 35883 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/testing.py` | 27625 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/types.py` | 47335 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click/utils.py` | 21421 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/click-8.5.1.dist-info/licenses/LICENSE.txt` | 1475 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/__init__.py` | 355 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/__main__.py` | 874 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/__pip-runner__.py` | 1451 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/__init__.py` | 511 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/build_env/__init__.py` | 788 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/build_env/base.py` | 3440 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/build_env/installer.py` | 13046 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/build_env/noop.py` | 1001 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/build_env/venv.py` | 5692 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/build_env/virtual.py` | 4858 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cache.py` | 10457 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/__init__.py` | 131 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/autocompletion.py` | 7353 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/base_command.py` | 9431 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/cmdoptions.py` | 41180 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/command_context.py` | 817 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/index_command.py` | 7504 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/main.py` | 3209 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/main_parser.py` | 4368 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/parser.py` | 14147 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/progress_bars.py` | 4706 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/req_command.py` | 18952 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/spinners.py` | 7362 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/cli/status_codes.py` | 136 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/__init__.py` | 4026 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/cache.py` | 9251 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/check.py` | 2244 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/completion.py` | 4565 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/configuration.py` | 10132 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/debug.py` | 6556 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/download.py` | 5404 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/freeze.py` | 3100 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/hash.py` | 1679 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/help.py` | 1108 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/index.py` | 5608 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/inspect.py` | 3185 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/install.py` | 33761 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/list.py` | 13908 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/lock.py` | 5987 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/search.py` | 5782 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/show.py` | 8247 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/uninstall.py` | 3868 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/commands/wheel.py` | 6187 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/configuration.py` | 14562 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/distributions/__init__.py` | 858 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/distributions/base.py` | 1907 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/distributions/installed.py` | 994 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/distributions/sdist.py` | 7783 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/distributions/wheel.py` | 1429 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/exceptions.py` | 38302 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/index/__init__.py` | 29 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/index/collector.py` | 16578 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/index/package_finder.py` | 43149 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/index/sources.py` | 8621 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/locations/__init__.py` | 14022 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/locations/_distutils.py` | 5975 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/locations/_sysconfig.py` | 7788 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/locations/base.py` | 2548 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/main.py` | 338 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/metadata/__init__.py` | 5824 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/metadata/_json.py` | 2711 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/metadata/base.py` | 25642 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/metadata/importlib/__init__.py` | 135 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/metadata/importlib/_compat.py` | 2804 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/metadata/importlib/_dists.py` | 8717 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/metadata/importlib/_envs.py` | 5590 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/metadata/pkg_resources.py` | 10544 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/__init__.py` | 62 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/candidate.py` | 824 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/direct_url.py` | 944 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/format_control.py` | 2471 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/index.py` | 1030 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/installation_report.py` | 2846 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/link.py` | 23474 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/release_control.py` | 3365 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/scheme.py` | 558 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/search_scope.py` | 4461 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/selection_prefs.py` | 1503 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/target_python.py` | 4243 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/models/wheel.py` | 2920 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/network/__init__.py` | 49 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/network/auth.py` | 21545 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/network/cache.py` | 4862 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/network/download.py` | 14618 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/network/lazy_wheel.py` | 7646 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/network/session.py` | 19924 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/network/utils.py` | 8128 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/network/xmlrpc.py` | 1830 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/__init__.py` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/build/__init__.py` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/build/build_tracker.py` | 4771 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/build/metadata.py` | 1421 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/build/metadata_editable.py` | 1509 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/build/wheel.py` | 1136 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/build/wheel_editable.py` | 1478 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/check.py` | 5891 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/freeze.py` | 9854 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/install/__init__.py` | 50 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/install/wheel.py` | 29078 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/operations/prepare.py` | 35030 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/pyproject.py` | 4555 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/req/__init__.py` | 3140 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/req/constructors.py` | 22276 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/req/pep723.py` | 1242 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/req/req_dependency_group.py` | 3145 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/req/req_file.py` | 20644 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/req/req_install.py` | 32173 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/req/req_set.py` | 2828 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/req/req_uninstall.py` | 24276 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/__init__.py` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/base.py` | 573 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/legacy/__init__.py` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/legacy/resolver.py` | 24110 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/__init__.py` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/base.py` | 5900 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/candidates.py` | 20848 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/factory.py` | 36162 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/found_candidates.py` | 6005 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/provider.py` | 12310 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/reporter.py` | 3918 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/requirements.py` | 8239 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/resolution/resolvelib/resolver.py` | 13849 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/self_outdated_check.py` | 8097 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/__init__.py` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/_jaraco_text.py` | 3350 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/_log.py` | 1015 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/appdirs.py` | 1681 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/compat.py` | 2601 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/compatibility_tags.py` | 6630 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/datetime.py` | 868 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/deprecation.py` | 4537 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/direct_url_helpers.py` | 3363 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/egg_link.py` | 2459 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/entrypoints.py` | 3324 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/filesystem.py` | 6812 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/filetypes.py` | 689 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/glibc.py` | 3726 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/hashes.py` | 5040 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/logging.py` | 13919 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/misc.py` | 25408 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/packaging.py` | 1601 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/pylock.py` | 10290 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/retry.py` | 1488 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/subprocess.py` | 9001 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/temp_dir.py` | 9303 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/unpacking.py` | 14789 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/urls.py` | 1647 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/virtualenv.py` | 2272 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/utils/wheel.py` | 4468 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/vcs/__init__.py` | 596 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/vcs/bazaar.py` | 3734 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/vcs/git.py` | 19273 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/vcs/mercurial.py` | 5575 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/vcs/subversion.py` | 11787 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/vcs/versioncontrol.py` | 22579 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_internal/wheel_builder.py` | 9146 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/__init__.py` | 4907 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/bom.cdx.json` | 5319 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/__init__.py` | 820 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/_cmd.py` | 1737 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/adapter.py` | 6586 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/cache.py` | 1953 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/caches/__init__.py` | 303 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/caches/file_cache.py` | 4117 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/caches/redis_cache.py` | 1386 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/controller.py` | 19102 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/filewrapper.py` | 4354 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/heuristics.py` | 4881 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/LICENSE.txt` | 558 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/serialize.py` | 5163 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/cachecontrol/wrapper.py` | 1417 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/certifi/__init__.py` | 94 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/certifi/__main__.py` | 255 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/certifi/core.py` | 3442 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distlib/__init__.py` | 625 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distlib/compat.py` | 40605 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distlib/LICENSE.txt` | 14531 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distlib/resources.py` | 11350 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distlib/scripts.py` | 18835 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distlib/util.py` | 68167 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distro/__init__.py` | 981 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distro/__main__.py` | 64 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/distro/distro.py` | 49430 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/__init__.py` | 868 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/__main__.py` | 83 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/cli.py` | 4139 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/codec.py` | 5040 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/compat.py` | 1353 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/core.py` | 24685 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/idnadata.py` | 44862 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/intranges.py` | 1851 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/LICENSE.md` | 1541 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/package_data.py` | 21 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/idna/uts46data.py` | 234325 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/msgpack/__init__.py` | 1109 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/msgpack/exceptions.py` | 1081 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/msgpack/ext.py` | 5726 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/msgpack/fallback.py` | 32390 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/__init__.py` | 494 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/_elffile.py` | 3211 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/_manylinux.py` | 9559 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/_musllinux.py` | 2707 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/_parser.py` | 11698 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/_structures.py` | 1109 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/_tokenizer.py` | 5391 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/dependency_groups.py` | 10218 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/direct_url.py` | 10917 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/errors.py` | 2680 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/licenses/__init__.py` | 7293 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/licenses/_spdx.py` | 51122 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/markers.py` | 17067 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/metadata.py` | 38770 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/pylock.py` | 33890 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/requirements.py` | 4395 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/specifiers.py` | 71550 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/tags.py` | 34236 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/utils.py` | 9848 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/packaging/version.py` | 38393 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pkg_resources/__init__.py` | 124451 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/__init__.py` | 32389 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/__main__.py` | 1773 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/_xdg.py` | 7894 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/android.py` | 11566 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/api.py` | 14887 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/macos.py` | 9538 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/unix.py` | 13317 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/version.py` | 522 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/platformdirs/windows.py` | 15798 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/__init__.py` | 2986 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/__main__.py` | 356 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/console.py` | 1721 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/filter.py` | 1913 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/filters/__init__.py` | 40397 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/formatter.py` | 4393 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/formatters/__init__.py` | 5388 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/formatters/_mapping.py` | 4176 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/lexer.py` | 35394 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/lexers/__init__.py` | 12118 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/lexers/_mapping.py` | 77934 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/lexers/python.py` | 54250 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/modeline.py` | 1008 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/plugin.py` | 1928 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/regexopt.py` | 3308 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/scanner.py` | 3095 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/sphinxext.py` | 7984 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/style.py` | 6423 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/styles/__init__.py` | 2045 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/styles/_mapping.py` | 3312 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/token.py` | 6229 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/unistring.py` | 63211 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pygments/util.py` | 10046 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pyproject_hooks/__init__.py` | 691 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pyproject_hooks/_impl.py` | 14936 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pyproject_hooks/_in_process/__init__.py` | 557 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py` | 12216 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/__init__.py` | 5873 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/__version__.py` | 435 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/_internal_utils.py` | 1542 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/_types.py` | 5838 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/adapters.py` | 28208 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/api.py` | 7152 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/auth.py` | 12233 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/certs.py` | 442 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/compat.py` | 2035 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/cookies.py` | 21549 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/exceptions.py` | 4576 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/help.py` | 4114 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/hooks.py` | 1138 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/models.py` | 41848 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/packages.py` | 1057 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/sessions.py` | 34248 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/status_codes.py` | 4351 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/structures.py` | 4134 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/requests/utils.py` | 36334 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/__init__.py` | 541 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/providers.py` | 8914 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/reporters.py` | 2037 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/resolvers/__init__.py` | 640 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/resolvers/abstract.py` | 1543 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/resolvers/criterion.py` | 1768 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/resolvers/exceptions.py` | 1768 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/resolvers/resolution.py` | 24212 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/resolvelib/structs.py` | 6420 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/__init__.py` | 6090 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/__main__.py` | 7896 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_cell_widths.py` | 10209 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_emoji_codes.py` | 140235 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_emoji_replace.py` | 1064 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_export_format.py` | 2128 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_extension.py` | 265 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_fileno.py` | 799 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_inspect.py` | 9656 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_log_render.py` | 3225 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_loop.py` | 1236 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_null_file.py` | 1394 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_palettes.py` | 7063 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_pick.py` | 423 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_ratio.py` | 5325 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_spinners.py` | 19919 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_stack.py` | 351 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_timer.py` | 417 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_win32_console.py` | 22755 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_windows.py` | 1925 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_windows_renderer.py` | 2783 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/_wrap.py` | 3404 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/abc.py` | 890 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/align.py` | 10324 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/ansi.py` | 6921 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/bar.py` | 3263 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/box.py` | 10686 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/cells.py` | 5130 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/color.py` | 18211 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/color_triplet.py` | 1054 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/columns.py` | 7131 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/console.py` | 100849 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/constrain.py` | 1288 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/containers.py` | 5502 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/control.py` | 6487 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/default_styles.py` | 8257 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/diagnose.py` | 1025 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/emoji.py` | 2367 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/errors.py` | 642 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/file_proxy.py` | 1683 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/filesize.py` | 2484 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/highlighter.py` | 9586 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/json.py` | 5031 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/jupyter.py` | 3252 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/layout.py` | 14004 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/live.py` | 15180 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/live_render.py` | 3521 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/logging.py` | 12468 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/markup.py` | 8451 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/measure.py` | 5305 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/padding.py` | 4908 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/pager.py` | 828 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/palette.py` | 3396 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/panel.py` | 11157 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/pretty.py` | 36391 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/progress.py` | 60408 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/progress_bar.py` | 8162 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/prompt.py` | 12447 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/protocol.py` | 1391 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/region.py` | 166 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/repr.py` | 4431 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/rule.py` | 4602 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/scope.py` | 2843 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/screen.py` | 1591 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/segment.py` | 24743 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/spinner.py` | 4214 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/status.py` | 4424 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/style.py` | 26990 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/styled.py` | 1258 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/syntax.py` | 36371 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/table.py` | 40049 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/terminal_theme.py` | 3370 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/text.py` | 47552 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/theme.py` | 3771 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/themes.py` | 102 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/traceback.py` | 35861 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/rich/tree.py` | 9451 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/tomli/__init__.py` | 314 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/tomli/_parser.py` | 26440 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/tomli/_re.py` | 3396 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/tomli/_types.py` | 254 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/tomli_w/__init__.py` | 169 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/tomli_w/_writer.py` | 6961 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/truststore/__init__.py` | 1320 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/truststore/_api.py` | 11413 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/truststore/_macos.py` | 20503 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/truststore/_openssl.py` | 2412 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/truststore/_ssl_constants.py` | 1130 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/truststore/_windows.py` | 17993 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/__init__.py` | 6979 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/_base_connection.py` | 5580 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/_collections.py` | 17522 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/_request_methods.py` | 9931 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/_version.py` | 520 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/connection.py` | 42786 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/connectionpool.py` | 44164 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/contrib/__init__.py` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/contrib/emscripten/__init__.py` | 870 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/contrib/emscripten/connection.py` | 8960 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/contrib/emscripten/fetch.py` | 23520 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/contrib/emscripten/request.py` | 566 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/contrib/emscripten/response.py` | 9719 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/contrib/pyopenssl.py` | 19760 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/contrib/socks.py` | 7639 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/exceptions.py` | 9945 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/fields.py` | 10801 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/filepost.py` | 2388 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/http2/__init__.py` | 1741 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/http2/connection.py` | 12578 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/http2/probe.py` | 3014 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/LICENSE.txt` | 1093 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/poolmanager.py` | 23929 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/response.py` | 53031 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/__init__.py` | 1001 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/connection.py` | 4444 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/proxy.py` | 1148 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/request.py` | 8086 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/response.py` | 3374 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/retry.py` | 19577 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/ssl_.py` | 17742 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/ssl_match_hostname.py` | 5479 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/ssltransport.py` | 8847 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/timeout.py` | 10363 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/url.py` | 15256 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/util.py` | 1146 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/urllib3/util/wait.py` | 4423 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip/_vendor/vendor.txt` | 317 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip-26.2.1.dist-info/entry_points.txt` | 84 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip-26.2.1.dist-info/licenses/AUTHORS.txt` | 12139 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip-26.2.1.dist-info/licenses/LICENSE.txt` | 1093 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip-26.2.1.dist-info/licenses/src/pip/_vendor/cachecontrol/LICENSE.txt` | 558 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip-26.2.1.dist-info/licenses/src/pip/_vendor/distlib/LICENSE.txt` | 14531 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip-26.2.1.dist-info/licenses/src/pip/_vendor/idna/LICENSE.md` | 1541 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/pip-26.2.1.dist-info/licenses/src/pip/_vendor/urllib3/LICENSE.txt` | 1093 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/__init__.py` | 51672 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/__main__.py` | 2157 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/_android.py` | 2359 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/_paths.py` | 4860 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/_runtime.py` | 3031 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/_xdg.py` | 10456 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/android.py` | 8219 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/api.py` | 31439 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/ios.py` | 6195 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/macos.py` | 13041 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/pytest_plugin.py` | 1010 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/testing.py` | 4882 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/unix.py` | 22571 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/version.py` | 524 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs/windows.py` | 18976 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs-4.14.10.dist-info/entry_points.txt` | 53 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/platformdirs-4.14.10.dist-info/sboms/platformdirs.cdx.json` | 495916 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/__init__.py` | 1926 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_bindings.py` | 313636 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_config.py` | 20753 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_engine.py` | 821 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_error.py` | 2115 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_exportable.py` | 318 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_extern.py` | 1801 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_ffi.py` | 7054 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_func.py` | 8334 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_globals.py` | 2257 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_instance.py` | 3400 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_instance_pre.py` | 1912 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_linker.py` | 10873 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_managed.py` | 2574 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_memory.py` | 6115 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_module.py` | 5898 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_sharedmemory.py` | 2748 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_slab.py` | 671 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_store.py` | 6021 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_table.py` | 3850 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_tag.py` | 1812 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_trap.py` | 12495 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_types.py` | 17626 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_value.py` | 9509 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_wasi.py` | 8112 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/_wat2wasm.py` | 1802 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/__init__.py` | 1303 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/_component.py` | 5796 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/_enter.py` | 1165 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/_func.py` | 2797 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/_instance.py` | 2198 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/_linker.py` | 10495 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/_resource_type.py` | 1327 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/_resources.py` | 4568 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime/component/_types.py` | 50684 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/wasmtime-47.0.1.dist-info/top_level.txt` | 9 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_runtime/__init__.py` | 6682 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_runtime-1.96.dist-info/licenses/LICENSE.txt` | 763 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_runtime-1.96.dist-info/top_level.txt` | 15 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/__init__.py` | 1189 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/sby.py` | 19752 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/abc9_map.v` | 1206 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/abc9_model.v` | 764 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/abc9_unmap.v` | 751 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/achronix/speedster22i/cells_map.v` | 2628 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/achronix/speedster22i/cells_sim.v` | 2340 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/adff2dff.v` | 575 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/abc9_model.v` | 1504 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/arith_map.v` | 4049 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/brams.txt` | 5225 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/brams_map.v` | 5688 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/cells_map.v` | 16248 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/cells_sim.v` | 28805 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/dsp_map.v` | 1110 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/ff_map.v` | 2364 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/lut_map.v` | 2546 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/lutrams.txt` | 353 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/lutrams_map.v` | 2510 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/analogdevices/mux_map.v` | 2505 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/anlogic/arith_map.v` | 2467 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/anlogic/brams.txt` | 1137 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/anlogic/brams_map.v` | 12152 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/anlogic/cells_map.v` | 3928 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/anlogic/cells_sim.v` | 3204 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/anlogic/eagle_bb.v` | 33554 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/anlogic/lutrams.txt` | 151 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/anlogic/lutrams_map.v` | 661 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/choices/han-carlson.v` | 1188 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/choices/kogge-stone.v` | 1583 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/choices/sklansky.v` | 781 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/cmp2lcu.v` | 5260 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/cmp2lut.v` | 2644 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/cmp2softlogic.v` | 2716 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/dff2ff.v` | 299 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ecp5/cells_bb.v` | 62108 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ecp5/cells_sim.v` | 11868 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/efinix/arith_map.v` | 2427 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/efinix/brams.txt` | 296 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/efinix/brams_map.v` | 3601 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/efinix/cells_map.v` | 2693 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/efinix/cells_sim.v` | 5361 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/efinix/gbuf_map.v` | 131 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/fabulous/cells_bb.v` | 449 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gate2lut.v` | 1447 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/arith_map.v` | 1947 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/brams.txt` | 1210 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/brams_map.v` | 29096 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/cells_bb.v` | 11626 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/cells_sim.v` | 64076 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/inv_map.v` | 180 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/lut_map.v` | 1513 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/lut_tree_map.v` | 19119 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/mul_map.v` | 2029 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/mux_map.v` | 1437 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gatemate/reg_map.v` | 1820 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/arith_map.v` | 2103 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/brams.txt` | 1201 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/brams_map.v` | 8961 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/brams_map_gw5a.v` | 8925 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/cells_latch.v` | 1228 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/cells_map.v` | 6100 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/cells_sim.v` | 49381 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/cells_xtra_gw1n.v` | 65241 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/cells_xtra_gw2a.v` | 64153 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/cells_xtra_gw5a.v` | 146647 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/dsp_map.v` | 1357 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/lutrams.txt` | 160 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/gowin/lutrams_map.v` | 1122 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/abc9_model.v` | 3612 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/arith_map.v` | 2171 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/brams.txt` | 300 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/brams_map.v` | 4318 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/cells_map.v` | 1087 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/cells_sim.v` | 153943 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/dsp_map.v` | 789 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/ff_map.v` | 3043 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/latches_map.v` | 258 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/spram.txt` | 153 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/ice40/spram_map.v` | 475 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/include/backends/cxxrtl/runtime/README.txt` | 1195 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/common/altpll_bb.v` | 14302 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/common/brams_m9k.txt` | 518 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/common/brams_map_m9k.v` | 4318 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/common/ff_map.v` | 630 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/common/m9k_bb.v` | 3076 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/cyclone10lp/cells_map.v` | 3440 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/cyclone10lp/cells_sim.v` | 4373 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/cycloneiv/cells_map.v` | 2300 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/cycloneiv/cells_sim.v` | 9688 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/cycloneive/cells_map.v` | 3435 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/cycloneive/cells_sim.v` | 9839 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/max10/cells_map.v` | 2316 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/max10/cells_sim.v` | 10812 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel/max10/dsp_map.v` | 2070 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/abc9_map.v` | 630 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/abc9_model.v` | 342 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/abc9_unmap.v` | 352 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/alm_map.v` | 1504 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/alm_sim.v` | 6106 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/arith_alm_map.v` | 2096 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/bram_m10k.txt` | 578 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/bram_m10k_map.v` | 746 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/dff_map.v` | 579 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/dff_sim.v` | 3656 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/dsp_map.v` | 891 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/dsp_sim.v` | 2238 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/lutram_mlab.txt` | 317 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/megafunction_bb.v` | 23485 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/mem_sim.v` | 3709 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/common/misc_sim.v` | 563 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/intel_alm/cyclonev/cells_sim.v` | 5522 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/arith_map_ccu2c.v` | 2592 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/arith_map_ccu2d.v` | 2596 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/arith_map_nexus.v` | 2804 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/brams_16kd.txt` | 812 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/brams_8kc.txt` | 917 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/brams_map_16kd.v` | 11907 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/brams_map_8kc.v` | 8100 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/brams_map_nexus.v` | 15615 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/brams_nexus.txt` | 882 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_bb_ecp5.v` | 62108 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_bb_nexus.v` | 1204704 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_bb_xo2.v` | 22342 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_bb_xo3.v` | 22342 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_bb_xo3d.v` | 22369 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_map_nexus.v` | 3947 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_map_trellis.v` | 15010 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_sim_ecp5.v` | 11868 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_sim_nexus.v` | 25103 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_sim_xo2.v` | 49 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_sim_xo3.v` | 49 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/cells_sim_xo3d.v` | 49 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/dsp_map_18x18.v` | 1436 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/dsp_map_nexus.v` | 4852 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/latches_map.v` | 258 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/lrams_map_nexus.v` | 8557 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/lrams_nexus.txt` | 324 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/lutrams_map_nexus.v` | 429 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/lutrams_map_trellis.v` | 519 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/lutrams_nexus.txt` | 148 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/lattice/lutrams_trellis.txt` | 145 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/microchip/arith_map.v` | 2823 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/microchip/cells_map.v` | 3260 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/microchip/cells_sim.v` | 11825 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/microchip/LSRAM.txt` | 4763 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/microchip/LSRAM_map.v` | 9348 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/microchip/polarfire_dsp_map.v` | 2207 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/microchip/uSRAM.txt` | 1596 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/microchip/uSRAM_map.v` | 2886 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/mul2dsp.v` | 9201 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/arith_map.v` | 2095 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/brams.txt` | 832 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/brams_map.v` | 2514 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_bb.v` | 2925 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_bb_l.v` | 53764 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_bb_m.v` | 35018 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_bb_u.v` | 70764 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_map.v` | 4402 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_sim.v` | 10418 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_sim_l.v` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_sim_m.v` | 0 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_sim_u.v` | 7926 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_wrap.v` | 3853 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_wrap_l.v` | 45791 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_wrap_m.v` | 30155 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/cells_wrap_u.v` | 87726 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/io_map.v` | 483 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/latches_map.v` | 258 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/rf_rams_l.txt` | 216 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/rf_rams_m.txt` | 216 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/rf_rams_map_l.v` | 662 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/rf_rams_map_m.v` | 662 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/rf_rams_map_u.v` | 8390 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nanoxplore/rf_rams_u.txt` | 1050 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nexus/cells_sim.v` | 25103 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/nexus/cells_xtra.v` | 1204704 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/pmux2mux.v` | 342 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_autotune.py` | 25325 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_cmdline.py` | 6470 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_core.py` | 66243 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_design.py` | 9150 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_engine_abc.py` | 9976 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_engine_aiger.py` | 11980 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_engine_btor.py` | 14948 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_engine_itp.py` | 4252 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_engine_smtbmc.py` | 12827 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_jobserver.py` | 12200 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_mode_bmc.py` | 2040 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_mode_cover.py` | 1598 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_mode_live.py` | 1491 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_mode_prove.py` | 2212 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_sim.py` | 4532 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/sby_status.py` | 21065 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/smtio.py` | 49883 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/python3/ywio.py` | 12434 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/common/cells_sim.v` | 366 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/pp3/abc9_map.v` | 769 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/pp3/abc9_model.v` | 197 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/pp3/abc9_unmap.v` | 384 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/pp3/cells_map.v` | 499 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/pp3/cells_sim.v` | 7927 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/pp3/ffs_map.v` | 194 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/pp3/latches_map.v` | 258 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/pp3/lut_map.v` | 928 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/arith_map.v` | 2559 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/bram_types_sim.v` | 2551705 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/brams_map.v` | 103559 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/brams_sim.v` | 339635 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/cells_sim.v` | 7346 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/dsp_final_map.v` | 7383 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/dsp_map.v` | 3086 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/dsp_sim.v` | 107262 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/ffs_map.v` | 3132 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/libmap_brams.txt` | 352 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/libmap_brams_map.v` | 14120 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/sram1024x18_mem.v` | 1127 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/TDP18K_FIFO.v` | 10404 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/quicklogic/qlf_k6n10f/ufifo_ctl.v` | 19068 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/sf2/arith_map.v` | 1941 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/sf2/cells_map.v` | 1745 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/sf2/cells_sim.v` | 8449 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/simcells.v` | 91313 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/simlib.v` | 79219 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/smtmap.v` | 654 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/techmap.v` | 16627 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/abc9_model.v` | 1497 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/arith_map.v` | 4592 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xc2v.txt` | 665 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xc2v_map.v` | 11752 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xc3sda.txt` | 2357 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xc3sda_map.v` | 5618 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xc4v.txt` | 3268 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xc4v_map.v` | 3501 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xc5v_map.v` | 5590 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xc6v_map.v` | 7211 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xcu_map.v` | 5948 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xcv.txt` | 302 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/brams_xcv_map.v` | 5210 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/cells_map.v` | 16083 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/cells_sim.v` | 161292 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/cells_xtra.v` | 1632201 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/ff_map.v` | 4942 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/lut_map.v` | 3502 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/lutrams_xc5v.txt` | 1364 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/lutrams_xc5v_map.v` | 19522 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/lutrams_xcu.txt` | 2165 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/lutrams_xcv.txt` | 797 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/lutrams_xcv_map.v` | 3209 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/mux_map.v` | 2498 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/urams.txt` | 972 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/urams_map.v` | 6890 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/xc3s_mult_map.v` | 265 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/xc3sda_dsp_map.v` | 559 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/xc4v_dsp_map.v` | 661 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/xc5v_dsp_map.v` | 784 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/xc6s_dsp_map.v` | 560 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/xc7_dsp_map.v` | 884 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/share/xilinx/xcu_dsp_map.v` | 881 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/smtbmc.py` | 75360 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys/witness.py` | 17399 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys-0.71.0.0.post1285.dist-info/entry_points.txt` | 220 | local or newly generated |
| `build/yosys-venv/Lib/site-packages/yowasp_yosys-0.71.0.0.post1285.dist-info/top_level.txt` | 13 | local or newly generated |
| `build/yosys-venv/Scripts/Activate.ps1` | 28473 | local or newly generated |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | 1388 | tracked |
| `conversation_log.md` | 87732 | local or newly generated |
| [dashboard/__init__.py](../dashboard/__init__.py) | 82 | tracked |
| [dashboard/analysis.html](../dashboard/analysis.html) | 15985 | tracked |
| [dashboard/assets/replay.json](../dashboard/assets/replay.json) | 336399 | tracked |
| [dashboard/build_data.py](../dashboard/build_data.py) | 1130 | tracked |
| [dashboard/guide.html](../dashboard/guide.html) | 3534 | tracked |
| [dashboard/index.html](../dashboard/index.html) | 11868 | tracked |
| [dashboard/README.md](../dashboard/README.md) | 9861 | tracked |
| [dashboard/screenshots/add-writeback-datapath.png](../dashboard/screenshots/add-writeback-datapath.png) | 122297 | tracked |
| [dashboard/screenshots/analysis-results-desktop.png](../dashboard/screenshots/analysis-results-desktop.png) | 605800 | tracked |
| [dashboard/screenshots/analysis-results-mobile.png](../dashboard/screenshots/analysis-results-mobile.png) | 428364 | tracked |
| [dashboard/screenshots/live-execution-edge.png](../dashboard/screenshots/live-execution-edge.png) | 119988 | tracked |
| [dashboard/screenshots/live-waveforms.png](../dashboard/screenshots/live-waveforms.png) | 253501 | tracked |
| [dashboard/screenshots/manifest.json](../dashboard/screenshots/manifest.json) | 53491 | tracked |
| [dashboard/screenshots/memory-io-desktop-full.png](../dashboard/screenshots/memory-io-desktop-full.png) | 324617 | tracked |
| [dashboard/screenshots/memory-io.png](../dashboard/screenshots/memory-io.png) | 121503 | tracked |
| [dashboard/screenshots/mobile-peripherals.png](../dashboard/screenshots/mobile-peripherals.png) | 43673 | tracked |
| [dashboard/screenshots/mobile.png](../dashboard/screenshots/mobile.png) | 39653 | tracked |
| [dashboard/screenshots/peripherals.png](../dashboard/screenshots/peripherals.png) | 121496 | tracked |
| [dashboard/screenshots/processor-add.png](../dashboard/screenshots/processor-add.png) | 119896 | tracked |
| [dashboard/screenshots/processor-mobile-full.png](../dashboard/screenshots/processor-mobile-full.png) | 148291 | tracked |
| [dashboard/screenshots/processor-overview-desktop.png](../dashboard/screenshots/processor-overview-desktop.png) | 116972 | tracked |
| [dashboard/screenshots/pwm-timer-uart-desktop-full.png](../dashboard/screenshots/pwm-timer-uart-desktop-full.png) | 211339 | tracked |
| [dashboard/screenshots/pwm-timer-uart-mobile-full.png](../dashboard/screenshots/pwm-timer-uart-mobile-full.png) | 156142 | tracked |
| [dashboard/screenshots/uart-timer-evidence.png](../dashboard/screenshots/uart-timer-evidence.png) | 160054 | tracked |
| [dashboard/screenshots/verification-synthesis-desktop-full.png](../dashboard/screenshots/verification-synthesis-desktop-full.png) | 180173 | tracked |
| [dashboard/screenshots/verification-synthesis.png](../dashboard/screenshots/verification-synthesis.png) | 177352 | tracked |
| [dashboard/server.py](../dashboard/server.py) | 13096 | tracked |
| [dashboard/static/dashboard.css](../dashboard/static/dashboard.css) | 11497 | tracked |
| [dashboard/static/favicon.svg](../dashboard/static/favicon.svg) | 366 | tracked |
| [dashboard/tests/browser.mjs](../dashboard/tests/browser.mjs) | 24621 | tracked |
| [dashboard/tests/test_server.py](../dashboard/tests/test_server.py) | 10820 | tracked |
| [DELIVERABLES_SUMMARY.md](../DELIVERABLES_SUMMARY.md) | 4367 | tracked |
| [doc/ASSESSMENT_EVIDENCE_PLAN.md](../doc/ASSESSMENT_EVIDENCE_PLAN.md) | 9775 | tracked |
| [doc/BUG_LOG.md](../doc/BUG_LOG.md) | 3857 | tracked |
| [doc/bug_log_template.md](../doc/bug_log_template.md) | 768 | tracked |
| [doc/DESIGN_REPORT.md](../doc/DESIGN_REPORT.md) | 18411 | tracked |
| [doc/design_report_template.md](../doc/design_report_template.md) | 1765 | tracked |
| [doc/ENGINEERING_REPORT.md](../doc/ENGINEERING_REPORT.md) | 95384 | tracked |
| [doc/ENGINEERING_REPORT_DRAFT_32_CHAPTERS.md](../doc/ENGINEERING_REPORT_DRAFT_32_CHAPTERS.md) | 77067 | tracked |
| [doc/interrupt_addon.md](../doc/interrupt_addon.md) | 9104 | tracked |
| [doc/VERIFICATION_REPORT.md](../doc/VERIFICATION_REPORT.md) | 13247 | tracked |
| [doc/verification_report_template.md](../doc/verification_report_template.md) | 1664 | tracked |
| [docs/assets/datapath.svg](../docs/assets/datapath.svg) | 3576 | tracked |
| [docs/assets/engineering/add-detail.png](../docs/assets/engineering/add-detail.png) | 29625 | tracked |
| [docs/assets/engineering/add-gtkw.png](../docs/assets/engineering/add-gtkw.png) | 33344 | tracked |
| [docs/assets/engineering/add.svg](../docs/assets/engineering/add.svg) | 7550 | tracked |
| [docs/assets/engineering/architecture-comparison.svg](../docs/assets/engineering/architecture-comparison.svg) | 6131 | tracked |
| [docs/assets/engineering/branch-detail.png](../docs/assets/engineering/branch-detail.png) | 31927 | tracked |
| [docs/assets/engineering/branch-gtkw.png](../docs/assets/engineering/branch-gtkw.png) | 35816 | tracked |
| [docs/assets/engineering/branch.svg](../docs/assets/engineering/branch.svg) | 25311 | tracked |
| [docs/assets/engineering/handshake-detail.png](../docs/assets/engineering/handshake-detail.png) | 32079 | tracked |
| [docs/assets/engineering/handshake-gtkw.png](../docs/assets/engineering/handshake-gtkw.png) | 35350 | tracked |
| [docs/assets/engineering/handshake.svg](../docs/assets/engineering/handshake.svg) | 19397 | tracked |
| [docs/assets/engineering/integration-log.svg](../docs/assets/engineering/integration-log.svg) | 1603 | tracked |
| [docs/assets/engineering/io-map.svg](../docs/assets/engineering/io-map.svg) | 1569 | tracked |
| [docs/assets/engineering/ldi-detail.png](../docs/assets/engineering/ldi-detail.png) | 27053 | tracked |
| [docs/assets/engineering/ldi-gtkw.png](../docs/assets/engineering/ldi-gtkw.png) | 31029 | tracked |
| [docs/assets/engineering/ldi.svg](../docs/assets/engineering/ldi.svg) | 7225 | tracked |
| [docs/assets/engineering/manifest.json](../docs/assets/engineering/manifest.json) | 17649 | tracked |
| [docs/assets/engineering/pwm-detail.png](../docs/assets/engineering/pwm-detail.png) | 30773 | tracked |
| [docs/assets/engineering/pwm-gtkw.png](../docs/assets/engineering/pwm-gtkw.png) | 34296 | tracked |
| [docs/assets/engineering/pwm-map.svg](../docs/assets/engineering/pwm-map.svg) | 1560 | tracked |
| [docs/assets/engineering/pwm-model.svg](../docs/assets/engineering/pwm-model.svg) | 3763 | tracked |
| [docs/assets/engineering/pwm.svg](../docs/assets/engineering/pwm.svg) | 16994 | tracked |
| [docs/assets/engineering/ram-detail.png](../docs/assets/engineering/ram-detail.png) | 33340 | tracked |
| [docs/assets/engineering/ram-gtkw.png](../docs/assets/engineering/ram-gtkw.png) | 36902 | tracked |
| [docs/assets/engineering/ram.svg](../docs/assets/engineering/ram.svg) | 10712 | tracked |
| [docs/assets/engineering/system.svg](../docs/assets/engineering/system.svg) | 3284 | tracked |
| [docs/assets/engineering/timeline.svg](../docs/assets/engineering/timeline.svg) | 2132 | tracked |
| [docs/assets/engineering/timer-detail.png](../docs/assets/engineering/timer-detail.png) | 26155 | tracked |
| [docs/assets/engineering/timer-gtkw.png](../docs/assets/engineering/timer-gtkw.png) | 30043 | tracked |
| [docs/assets/engineering/timer.svg](../docs/assets/engineering/timer.svg) | 9375 | tracked |
| [docs/assets/engineering/uart-detail.png](../docs/assets/engineering/uart-detail.png) | 26662 | tracked |
| [docs/assets/engineering/uart-gtkw.png](../docs/assets/engineering/uart-gtkw.png) | 30018 | tracked |
| [docs/assets/engineering/uart-map.svg](../docs/assets/engineering/uart-map.svg) | 1597 | tracked |
| [docs/assets/engineering/uart.svg](../docs/assets/engineering/uart.svg) | 71204 | tracked |
| [docs/assets/engineering.css](../docs/assets/engineering.css) | 4806 | tracked |
| [docs/assets/fsm/cpu-controller.svg](../docs/assets/fsm/cpu-controller.svg) | 3307 | tracked |
| [docs/assets/fsm/event-timers.svg](../docs/assets/fsm/event-timers.svg) | 2727 | tracked |
| [docs/assets/fsm/moore-mealy.svg](../docs/assets/fsm/moore-mealy.svg) | 2892 | tracked |
| [docs/assets/fsm/pwm-deadtime.svg](../docs/assets/fsm/pwm-deadtime.svg) | 2841 | tracked |
| [docs/assets/fsm/pwm-phase.svg](../docs/assets/fsm/pwm-phase.svg) | 2694 | tracked |
| [docs/assets/fsm/slow-echo.svg](../docs/assets/fsm/slow-echo.svg) | 2824 | tracked |
| [docs/assets/fsm/uart-rx.svg](../docs/assets/fsm/uart-rx.svg) | 3148 | tracked |
| [docs/assets/fsm/uart-tx.svg](../docs/assets/fsm/uart-tx.svg) | 2792 | tracked |
| [docs/assets/fsm.svg](../docs/assets/fsm.svg) | 1878 | tracked |
| [docs/assets/peripherals.svg](../docs/assets/peripherals.svg) | 2296 | tracked |
| [docs/assets/physical.svg](../docs/assets/physical.svg) | 985 | tracked |
| [docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx](../docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx) | 417474 | tracked |
| [docs/assets/report.css](../docs/assets/report.css) | 5632 | tracked |
| [docs/assets/results/integrated-pwm-periods.svg](../docs/assets/results/integrated-pwm-periods.svg) | 3844 | tracked |
| [docs/assets/results/processor-performance.svg](../docs/assets/results/processor-performance.svg) | 3395 | tracked |
| [docs/assets/results/pwm-duty-sweep.svg](../docs/assets/results/pwm-duty-sweep.svg) | 3525 | tracked |
| [docs/assets/results/yosys-generic-resources.svg](../docs/assets/results/yosys-generic-resources.svg) | 5552 | tracked |
| [docs/assets/schematics/alu.svg](../docs/assets/schematics/alu.svg) | 96889 | tracked |
| [docs/assets/schematics/dsd8_cpu.svg](../docs/assets/schematics/dsd8_cpu.svg) | 157615 | tracked |
| [docs/assets/schematics/dsd8_interrupt_top.svg](../docs/assets/schematics/dsd8_interrupt_top.svg) | 79561 | tracked |
| [docs/assets/schematics/interrupt_controller.svg](../docs/assets/schematics/interrupt_controller.svg) | 486323 | tracked |
| [docs/assets/schematics/manifest.json](../docs/assets/schematics/manifest.json) | 10406 | tracked |
| [docs/assets/schematics/print/alu-detail.png](../docs/assets/schematics/print/alu-detail.png) | 39036 | tracked |
| [docs/assets/schematics/print/dsd8_cpu-detail.png](../docs/assets/schematics/print/dsd8_cpu-detail.png) | 51009 | tracked |
| [docs/assets/schematics/print/manifest.json](../docs/assets/schematics/print/manifest.json) | 3476 | tracked |
| [docs/assets/schematics/print/pwm_controller-detail.png](../docs/assets/schematics/print/pwm_controller-detail.png) | 57698 | tracked |
| [docs/assets/schematics/print/register_file-detail.png](../docs/assets/schematics/print/register_file-detail.png) | 24070 | tracked |
| [docs/assets/schematics/print/uart-detail.png](../docs/assets/schematics/print/uart-detail.png) | 32860 | tracked |
| [docs/assets/schematics/pwm_channel.svg](../docs/assets/schematics/pwm_channel.svg) | 176320 | tracked |
| [docs/assets/schematics/pwm_controller.svg](../docs/assets/schematics/pwm_controller.svg) | 144819 | tracked |
| [docs/assets/schematics/register_file.svg](../docs/assets/schematics/register_file.svg) | 81308 | tracked |
| [docs/assets/schematics/uart.svg](../docs/assets/schematics/uart.svg) | 286758 | tracked |
| [docs/assets/screenshots/add-detail.png](../docs/assets/screenshots/add-detail.png) | 29625 | tracked |
| [docs/assets/screenshots/add-gtkw.png](../docs/assets/screenshots/add-gtkw.png) | 33344 | tracked |
| [docs/assets/screenshots/add.svg](../docs/assets/screenshots/add.svg) | 7550 | tracked |
| [docs/assets/screenshots/alu-detail.png](../docs/assets/screenshots/alu-detail.png) | 28891 | tracked |
| [docs/assets/screenshots/alu-gtkw.png](../docs/assets/screenshots/alu-gtkw.png) | 33170 | tracked |
| [docs/assets/screenshots/alu.svg](../docs/assets/screenshots/alu.svg) | 17354 | tracked |
| [docs/assets/screenshots/branch-detail.png](../docs/assets/screenshots/branch-detail.png) | 31927 | tracked |
| [docs/assets/screenshots/branch-gtkw.png](../docs/assets/screenshots/branch-gtkw.png) | 35816 | tracked |
| [docs/assets/screenshots/branch.svg](../docs/assets/screenshots/branch.svg) | 25311 | tracked |
| [docs/assets/screenshots/configure-detail.png](../docs/assets/screenshots/configure-detail.png) | 29706 | tracked |
| [docs/assets/screenshots/configure-gtkw.png](../docs/assets/screenshots/configure-gtkw.png) | 33243 | tracked |
| [docs/assets/screenshots/configure.svg](../docs/assets/screenshots/configure.svg) | 15048 | tracked |
| [docs/assets/screenshots/control-detail.png](../docs/assets/screenshots/control-detail.png) | 24777 | tracked |
| [docs/assets/screenshots/control-gtkw.png](../docs/assets/screenshots/control-gtkw.png) | 28619 | tracked |
| [docs/assets/screenshots/control.svg](../docs/assets/screenshots/control.svg) | 13769 | tracked |
| [docs/assets/screenshots/decode-detail.png](../docs/assets/screenshots/decode-detail.png) | 30267 | tracked |
| [docs/assets/screenshots/decode-gtkw.png](../docs/assets/screenshots/decode-gtkw.png) | 34282 | tracked |
| [docs/assets/screenshots/decode.svg](../docs/assets/screenshots/decode.svg) | 14661 | tracked |
| [docs/assets/screenshots/flags-detail.png](../docs/assets/screenshots/flags-detail.png) | 21047 | tracked |
| [docs/assets/screenshots/flags-gtkw.png](../docs/assets/screenshots/flags-gtkw.png) | 25630 | tracked |
| [docs/assets/screenshots/flags.svg](../docs/assets/screenshots/flags.svg) | 4505 | tracked |
| [docs/assets/screenshots/handshake-detail.png](../docs/assets/screenshots/handshake-detail.png) | 32079 | tracked |
| [docs/assets/screenshots/handshake-gtkw.png](../docs/assets/screenshots/handshake-gtkw.png) | 35350 | tracked |
| [docs/assets/screenshots/handshake.svg](../docs/assets/screenshots/handshake.svg) | 19397 | tracked |
| [docs/assets/screenshots/io-detail.png](../docs/assets/screenshots/io-detail.png) | 24152 | tracked |
| [docs/assets/screenshots/io-gtkw.png](../docs/assets/screenshots/io-gtkw.png) | 28163 | tracked |
| [docs/assets/screenshots/io.svg](../docs/assets/screenshots/io.svg) | 6955 | tracked |
| [docs/assets/screenshots/ldi-detail.png](../docs/assets/screenshots/ldi-detail.png) | 27053 | tracked |
| [docs/assets/screenshots/ldi-gtkw.png](../docs/assets/screenshots/ldi-gtkw.png) | 31029 | tracked |
| [docs/assets/screenshots/ldi.svg](../docs/assets/screenshots/ldi.svg) | 7225 | tracked |
| [docs/assets/screenshots/manifest.json](../docs/assets/screenshots/manifest.json) | 93183 | tracked |
| [docs/assets/screenshots/pc-detail.png](../docs/assets/screenshots/pc-detail.png) | 22194 | tracked |
| [docs/assets/screenshots/pc-gtkw.png](../docs/assets/screenshots/pc-gtkw.png) | 26655 | tracked |
| [docs/assets/screenshots/pc.svg](../docs/assets/screenshots/pc.svg) | 6030 | tracked |
| [docs/assets/screenshots/pwm-detail.png](../docs/assets/screenshots/pwm-detail.png) | 30773 | tracked |
| [docs/assets/screenshots/pwm-duty-0-detail.png](../docs/assets/screenshots/pwm-duty-0-detail.png) | 20925 | tracked |
| [docs/assets/screenshots/pwm-duty-0-gtkw.png](../docs/assets/screenshots/pwm-duty-0-gtkw.png) | 25312 | tracked |
| [docs/assets/screenshots/pwm-duty-0.svg](../docs/assets/screenshots/pwm-duty-0.svg) | 48235 | tracked |
| [docs/assets/screenshots/pwm-duty-128-detail.png](../docs/assets/screenshots/pwm-duty-128-detail.png) | 21055 | tracked |
| [docs/assets/screenshots/pwm-duty-128-gtkw.png](../docs/assets/screenshots/pwm-duty-128-gtkw.png) | 25448 | tracked |
| [docs/assets/screenshots/pwm-duty-128.svg](../docs/assets/screenshots/pwm-duty-128.svg) | 48425 | tracked |
| [docs/assets/screenshots/pwm-duty-191-detail.png](../docs/assets/screenshots/pwm-duty-191-detail.png) | 21222 | tracked |
| [docs/assets/screenshots/pwm-duty-191-gtkw.png](../docs/assets/screenshots/pwm-duty-191-gtkw.png) | 25637 | tracked |
| [docs/assets/screenshots/pwm-duty-191.svg](../docs/assets/screenshots/pwm-duty-191.svg) | 48427 | tracked |
| [docs/assets/screenshots/pwm-duty-255-detail.png](../docs/assets/screenshots/pwm-duty-255-detail.png) | 21153 | tracked |
| [docs/assets/screenshots/pwm-duty-255-gtkw.png](../docs/assets/screenshots/pwm-duty-255-gtkw.png) | 25559 | tracked |
| [docs/assets/screenshots/pwm-duty-255.svg](../docs/assets/screenshots/pwm-duty-255.svg) | 48251 | tracked |
| [docs/assets/screenshots/pwm-duty-64-detail.png](../docs/assets/screenshots/pwm-duty-64-detail.png) | 21274 | tracked |
| [docs/assets/screenshots/pwm-duty-64-gtkw.png](../docs/assets/screenshots/pwm-duty-64-gtkw.png) | 25677 | tracked |
| [docs/assets/screenshots/pwm-duty-64.svg](../docs/assets/screenshots/pwm-duty-64.svg) | 48423 | tracked |
| [docs/assets/screenshots/pwm-gtkw.png](../docs/assets/screenshots/pwm-gtkw.png) | 34296 | tracked |
| [docs/assets/screenshots/pwm.svg](../docs/assets/screenshots/pwm.svg) | 16994 | tracked |
| [docs/assets/screenshots/ram-detail.png](../docs/assets/screenshots/ram-detail.png) | 33340 | tracked |
| [docs/assets/screenshots/ram-gtkw.png](../docs/assets/screenshots/ram-gtkw.png) | 36902 | tracked |
| [docs/assets/screenshots/ram.svg](../docs/assets/screenshots/ram.svg) | 10712 | tracked |
| [docs/assets/screenshots/response-detail.png](../docs/assets/screenshots/response-detail.png) | 24589 | tracked |
| [docs/assets/screenshots/response-gtkw.png](../docs/assets/screenshots/response-gtkw.png) | 28601 | tracked |
| [docs/assets/screenshots/response.svg](../docs/assets/screenshots/response.svg) | 6771 | tracked |
| [docs/assets/screenshots/rf-detail.png](../docs/assets/screenshots/rf-detail.png) | 26388 | tracked |
| [docs/assets/screenshots/rf-gtkw.png](../docs/assets/screenshots/rf-gtkw.png) | 30448 | tracked |
| [docs/assets/screenshots/rf.svg](../docs/assets/screenshots/rf.svg) | 13752 | tracked |
| [docs/assets/screenshots/rom-detail.png](../docs/assets/screenshots/rom-detail.png) | 18213 | tracked |
| [docs/assets/screenshots/rom-gtkw.png](../docs/assets/screenshots/rom-gtkw.png) | 22987 | tracked |
| [docs/assets/screenshots/rom.svg](../docs/assets/screenshots/rom.svg) | 3277 | tracked |
| [docs/assets/screenshots/system-detail.png](../docs/assets/screenshots/system-detail.png) | 37734 | tracked |
| [docs/assets/screenshots/system-gtkw.png](../docs/assets/screenshots/system-gtkw.png) | 40120 | tracked |
| [docs/assets/screenshots/system.svg](../docs/assets/screenshots/system.svg) | 50628 | tracked |
| [docs/assets/screenshots/timer-detail.png](../docs/assets/screenshots/timer-detail.png) | 26155 | tracked |
| [docs/assets/screenshots/timer-gtkw.png](../docs/assets/screenshots/timer-gtkw.png) | 30043 | tracked |
| [docs/assets/screenshots/timer.svg](../docs/assets/screenshots/timer.svg) | 9375 | tracked |
| [docs/assets/screenshots/timers-detail.png](../docs/assets/screenshots/timers-detail.png) | 30664 | tracked |
| [docs/assets/screenshots/timers-gtkw.png](../docs/assets/screenshots/timers-gtkw.png) | 34382 | tracked |
| [docs/assets/screenshots/timers.svg](../docs/assets/screenshots/timers.svg) | 17213 | tracked |
| [docs/assets/screenshots/uart-detail.png](../docs/assets/screenshots/uart-detail.png) | 26662 | tracked |
| [docs/assets/screenshots/uart-gtkw.png](../docs/assets/screenshots/uart-gtkw.png) | 30018 | tracked |
| [docs/assets/screenshots/uart.svg](../docs/assets/screenshots/uart.svg) | 71204 | tracked |
| [docs/assets/screenshots/unit-ram-detail.png](../docs/assets/screenshots/unit-ram-detail.png) | 23326 | tracked |
| [docs/assets/screenshots/unit-ram-gtkw.png](../docs/assets/screenshots/unit-ram-gtkw.png) | 27782 | tracked |
| [docs/assets/screenshots/unit-ram.svg](../docs/assets/screenshots/unit-ram.svg) | 10911 | tracked |
| [docs/assets/synthesis/dsd8_cpu.svg](../docs/assets/synthesis/dsd8_cpu.svg) | 3102 | tracked |
| [docs/assets/synthesis/dsd8_interrupt_top.svg](../docs/assets/synthesis/dsd8_interrupt_top.svg) | 5793 | tracked |
| [docs/assets/synthesis/dsd8_uart_top.svg](../docs/assets/synthesis/dsd8_uart_top.svg) | 4455 | tracked |
| [docs/assets/synthesis/interrupt_controller.svg](../docs/assets/synthesis/interrupt_controller.svg) | 919 | tracked |
| [docs/assets/synthesis/io_bus.svg](../docs/assets/synthesis/io_bus.svg) | 1204 | tracked |
| [docs/assets/synthesis/pwm_controller.svg](../docs/assets/synthesis/pwm_controller.svg) | 1543 | tracked |
| [docs/assets/synthesis/system-gate.svg](../docs/assets/synthesis/system-gate.svg) | 18590 | tracked |
| [docs/assets/synthesis/uart.svg](../docs/assets/synthesis/uart.svg) | 855 | tracked |
| [docs/assets/waveforms/add.svg](../docs/assets/waveforms/add.svg) | 8346 | tracked |
| [docs/assets/waveforms/alu.svg](../docs/assets/waveforms/alu.svg) | 17354 | tracked |
| [docs/assets/waveforms/branch_loop.svg](../docs/assets/waveforms/branch_loop.svg) | 53156 | tracked |
| [docs/assets/waveforms/concurrent-pwm.svg](../docs/assets/waveforms/concurrent-pwm.svg) | 63054 | tracked |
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
| [docs/assets/waveforms/viva-add.svg](../docs/assets/waveforms/viva-add.svg) | 19263 | tracked |
| [docs/assets/waveforms/viva-add.vcd.gz](../docs/assets/waveforms/viva-add.vcd.gz) | 3364 | tracked |
| [docs/assets/waveforms/viva-loop.vcd.gz](../docs/assets/waveforms/viva-loop.vcd.gz) | 4567 | tracked |
| [docs/BUG_HISTORY.md](../docs/BUG_HISTORY.md) | 10497 | tracked |
| [docs/CLOCK_LEVEL_ENGINEERING.md](../docs/CLOCK_LEVEL_ENGINEERING.md) | 16424 | tracked |
| [docs/compliance.html](../docs/compliance.html) | 5999 | tracked |
| [docs/CONFORMANCE_REPORT.md](../docs/CONFORMANCE_REPORT.md) | 5131 | tracked |
| [docs/CROSS_TEAM.md](../docs/CROSS_TEAM.md) | 2958 | tracked |
| [docs/cycles.html](../docs/cycles.html) | 66666 | tracked |
| [docs/DEMONSTRATIONS.md](../docs/DEMONSTRATIONS.md) | 5309 | tracked |
| [docs/DOCUMENTATION_BUILD.md](../docs/DOCUMENTATION_BUILD.md) | 5761 | tracked |
| [docs/DOCUMENTATION_PLAN.md](../docs/DOCUMENTATION_PLAN.md) | 3883 | tracked |
| [docs/DOCUMENTATION_UPDATE_SUMMARY.md](../docs/DOCUMENTATION_UPDATE_SUMMARY.md) | 7268 | tracked |
| [docs/engineering.html](../docs/engineering.html) | 117561 | tracked |
| [docs/evidence/alu-coverage.txt](../docs/evidence/alu-coverage.txt) | 1043 | tracked |
| [docs/evidence/baseline-traces.zip](../docs/evidence/baseline-traces.zip) | 13426 | tracked |
| [docs/evidence/clock-cycles.md](../docs/evidence/clock-cycles.md) | 41214 | tracked |
| [docs/evidence/clock-level.json](../docs/evidence/clock-level.json) | 238422 | tracked |
| [docs/evidence/compare_loop-capture.log](../docs/evidence/compare_loop-capture.log) | 277 | tracked |
| [docs/evidence/compare_loop.reference.trace](../docs/evidence/compare_loop.reference.trace) | 544 | tracked |
| [docs/evidence/compare_loop.state.json](../docs/evidence/compare_loop.state.json) | 316 | tracked |
| [docs/evidence/compare_loop.trace](../docs/evidence/compare_loop.trace) | 544 | tracked |
| [docs/evidence/documentation/docs-assets-presentation-TriSync_DSD8_Final_Viva.md](../docs/evidence/documentation/docs-assets-presentation-TriSync_DSD8_Final_Viva.md) | 15591 | tracked |
| [docs/evidence/documentation/docs-reference-DSD-8_Processor_Interrupt_System.md](../docs/evidence/documentation/docs-reference-DSD-8_Processor_Interrupt_System.md) | 23052 | tracked |
| [docs/evidence/documentation/docs-reference-DSD8_Architecture_and_Toolchain_Guide.md](../docs/evidence/documentation/docs-reference-DSD8_Architecture_and_Toolchain_Guide.md) | 47833 | tracked |
| [docs/evidence/documentation/docs-reference-DSD8_PWM_Project_Presentation.md](../docs/evidence/documentation/docs-reference-DSD8_PWM_Project_Presentation.md) | 11578 | tracked |
| [docs/evidence/execution.json](../docs/evidence/execution.json) | 5232 | tracked |
| [docs/evidence/external-repositories.json](../docs/evidence/external-repositories.json) | 51843 | tracked |
| [docs/evidence/final-session/clock-level.json](../docs/evidence/final-session/clock-level.json) | 234130 | tracked |
| [docs/evidence/final-session/command-1.log](../docs/evidence/final-session/command-1.log) | 3373 | tracked |
| [docs/evidence/final-session/command-2.log](../docs/evidence/final-session/command-2.log) | 11 | tracked |
| [docs/evidence/final-session/command-3.log](../docs/evidence/final-session/command-3.log) | 2003 | tracked |
| [docs/evidence/final-session/command-4.log](../docs/evidence/final-session/command-4.log) | 923 | tracked |
| [docs/evidence/final-session/command-5.log](../docs/evidence/final-session/command-5.log) | 128 | tracked |
| [docs/evidence/final-session/command-6.log](../docs/evidence/final-session/command-6.log) | 131 | tracked |
| [docs/evidence/final-session/command-7.log](../docs/evidence/final-session/command-7.log) | 46 | tracked |
| [docs/evidence/final-session/dashboard-live-regression.log](../docs/evidence/final-session/dashboard-live-regression.log) | 3405 | tracked |
| [docs/evidence/final-session/final-review.json](../docs/evidence/final-session/final-review.json) | 8944 | tracked |
| [docs/evidence/final-session/gate-rerun.json](../docs/evidence/final-session/gate-rerun.json) | 9785 | tracked |
| [docs/evidence/final-session/measurements.json](../docs/evidence/final-session/measurements.json) | 6781 | tracked |
| [docs/evidence/final-session/report-figures.json](../docs/evidence/final-session/report-figures.json) | 14693 | tracked |
| [docs/evidence/final-session/review-check-1.log](../docs/evidence/final-session/review-check-1.log) | 3537 | tracked |
| [docs/evidence/final-session/review-check-2.log](../docs/evidence/final-session/review-check-2.log) | 842 | tracked |
| [docs/evidence/final-session/review-check-3.log](../docs/evidence/final-session/review-check-3.log) | 448 | tracked |
| [docs/evidence/final-session/review-check-4.log](../docs/evidence/final-session/review-check-4.log) | 116 | tracked |
| [docs/evidence/final-session/review-check-5.log](../docs/evidence/final-session/review-check-5.log) | 146 | tracked |
| [docs/evidence/final-session/review-check-6.log](../docs/evidence/final-session/review-check-6.log) | 2321 | tracked |
| [docs/evidence/final-session/review-check-7.log](../docs/evidence/final-session/review-check-7.log) | 0 | tracked |
| [docs/evidence/final-session/schematics/alu.json](../docs/evidence/final-session/schematics/alu.json) | 27837 | tracked |
| [docs/evidence/final-session/schematics/alu.log](../docs/evidence/final-session/schematics/alu.log) | 10972 | tracked |
| [docs/evidence/final-session/schematics/alu.ys](../docs/evidence/final-session/schematics/alu.ys) | 233 | tracked |
| [docs/evidence/final-session/schematics/dsd8_cpu.json](../docs/evidence/final-session/schematics/dsd8_cpu.json) | 489381 | tracked |
| [docs/evidence/final-session/schematics/dsd8_cpu.log](../docs/evidence/final-session/schematics/dsd8_cpu.log) | 217961 | tracked |
| [docs/evidence/final-session/schematics/dsd8_cpu.ys](../docs/evidence/final-session/schematics/dsd8_cpu.ys) | 253 | tracked |
| [docs/evidence/final-session/schematics/dsd8_interrupt_top.json](../docs/evidence/final-session/schematics/dsd8_interrupt_top.json) | 946501 | tracked |
| [docs/evidence/final-session/schematics/dsd8_interrupt_top.log](../docs/evidence/final-session/schematics/dsd8_interrupt_top.log) | 288183 | tracked |
| [docs/evidence/final-session/schematics/dsd8_interrupt_top.ys](../docs/evidence/final-session/schematics/dsd8_interrupt_top.ys) | 358 | tracked |
| [docs/evidence/final-session/schematics/interrupt_controller.json](../docs/evidence/final-session/schematics/interrupt_controller.json) | 129460 | tracked |
| [docs/evidence/final-session/schematics/interrupt_controller.log](../docs/evidence/final-session/schematics/interrupt_controller.log) | 19900 | tracked |
| [docs/evidence/final-session/schematics/interrupt_controller.ys](../docs/evidence/final-session/schematics/interrupt_controller.ys) | 301 | tracked |
| [docs/evidence/final-session/schematics/pwm_channel.json](../docs/evidence/final-session/schematics/pwm_channel.json) | 60367 | tracked |
| [docs/evidence/final-session/schematics/pwm_channel.log](../docs/evidence/final-session/schematics/pwm_channel.log) | 14565 | tracked |
| [docs/evidence/final-session/schematics/pwm_channel.ys](../docs/evidence/final-session/schematics/pwm_channel.ys) | 265 | tracked |
| [docs/evidence/final-session/schematics/pwm_controller.json](../docs/evidence/final-session/schematics/pwm_controller.json) | 99388 | tracked |
| [docs/evidence/final-session/schematics/pwm_controller.log](../docs/evidence/final-session/schematics/pwm_controller.log) | 23174 | tracked |
| [docs/evidence/final-session/schematics/pwm_controller.ys](../docs/evidence/final-session/schematics/pwm_controller.ys) | 277 | tracked |
| [docs/evidence/final-session/schematics/register_file.json](../docs/evidence/final-session/schematics/register_file.json) | 21410 | tracked |
| [docs/evidence/final-session/schematics/register_file.log](../docs/evidence/final-session/schematics/register_file.log) | 20789 | tracked |
| [docs/evidence/final-session/schematics/register_file.ys](../docs/evidence/final-session/schematics/register_file.ys) | 273 | tracked |
| [docs/evidence/final-session/schematics/uart.json](../docs/evidence/final-session/schematics/uart.json) | 78796 | tracked |
| [docs/evidence/final-session/schematics/uart.log](../docs/evidence/final-session/schematics/uart.log) | 19065 | tracked |
| [docs/evidence/final-session/schematics/uart.ys](../docs/evidence/final-session/schematics/uart.ys) | 237 | tracked |
| [docs/evidence/final-session/verification.json](../docs/evidence/final-session/verification.json) | 7796 | tracked |
| [docs/evidence/final-session/visual-audit.json](../docs/evidence/final-session/visual-audit.json) | 21507 | tracked |
| [docs/evidence/final-session/waves/tb_alu.log](../docs/evidence/final-session/waves/tb_alu.log) | 208 | tracked |
| [docs/evidence/final-session/waves/tb_alu.vcd.gz](../docs/evidence/final-session/waves/tb_alu.vcd.gz) | 1191 | tracked |
| [docs/evidence/final-session/waves/tb_control_unit.log](../docs/evidence/final-session/waves/tb_control_unit.log) | 233 | tracked |
| [docs/evidence/final-session/waves/tb_control_unit.vcd.gz](../docs/evidence/final-session/waves/tb_control_unit.vcd.gz) | 4244 | tracked |
| [docs/evidence/final-session/waves/tb_cpu_handshake.log](../docs/evidence/final-session/waves/tb_cpu_handshake.log) | 215 | tracked |
| [docs/evidence/final-session/waves/tb_cpu_handshake.vcd.gz](../docs/evidence/final-session/waves/tb_cpu_handshake.vcd.gz) | 2708 | tracked |
| [docs/evidence/final-session/waves/tb_data_memory.log](../docs/evidence/final-session/waves/tb_data_memory.log) | 229 | tracked |
| [docs/evidence/final-session/waves/tb_data_memory.vcd.gz](../docs/evidence/final-session/waves/tb_data_memory.vcd.gz) | 9446 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_interrupt_top.log](../docs/evidence/final-session/waves/tb_dsd8_interrupt_top.log) | 245 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz](../docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz) | 16727 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_bubblesort.log](../docs/evidence/final-session/waves/tb_dsd8_top_bubblesort.log) | 280 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_bubblesort.vcd.gz](../docs/evidence/final-session/waves/tb_dsd8_top_bubblesort.vcd.gz) | 43866 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_compare_loop.log](../docs/evidence/final-session/waves/tb_dsd8_top_compare_loop.log) | 277 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_compare_loop.vcd.gz](../docs/evidence/final-session/waves/tb_dsd8_top_compare_loop.vcd.gz) | 5218 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_ldi_add.log](../docs/evidence/final-session/waves/tb_dsd8_top_ldi_add.log) | 271 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_ldi_add.vcd.gz](../docs/evidence/final-session/waves/tb_dsd8_top_ldi_add.vcd.gz) | 3899 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_multiply.log](../docs/evidence/final-session/waves/tb_dsd8_top_multiply.log) | 275 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_multiply.vcd.gz](../docs/evidence/final-session/waves/tb_dsd8_top_multiply.vcd.gz) | 8138 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_popcount.log](../docs/evidence/final-session/waves/tb_dsd8_top_popcount.log) | 275 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_popcount.vcd.gz](../docs/evidence/final-session/waves/tb_dsd8_top_popcount.vcd.gz) | 7959 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_T34.log](../docs/evidence/final-session/waves/tb_dsd8_top_T34.log) | 267 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_T34.vcd.gz](../docs/evidence/final-session/waves/tb_dsd8_top_T34.vcd.gz) | 3943 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_walkthrough.log](../docs/evidence/final-session/waves/tb_dsd8_top_walkthrough.log) | 276 | tracked |
| [docs/evidence/final-session/waves/tb_dsd8_top_walkthrough.vcd.gz](../docs/evidence/final-session/waves/tb_dsd8_top_walkthrough.vcd.gz) | 5802 | tracked |
| [docs/evidence/final-session/waves/tb_flags_reg.log](../docs/evidence/final-session/waves/tb_flags_reg.log) | 221 | tracked |
| [docs/evidence/final-session/waves/tb_flags_reg.vcd.gz](../docs/evidence/final-session/waves/tb_flags_reg.vcd.gz) | 471 | tracked |
| [docs/evidence/final-session/waves/tb_instr_decoder.log](../docs/evidence/final-session/waves/tb_instr_decoder.log) | 232 | tracked |
| [docs/evidence/final-session/waves/tb_instr_decoder.vcd.gz](../docs/evidence/final-session/waves/tb_instr_decoder.vcd.gz) | 753 | tracked |
| [docs/evidence/final-session/waves/tb_instr_memory.log](../docs/evidence/final-session/waves/tb_instr_memory.log) | 211 | tracked |
| [docs/evidence/final-session/waves/tb_instr_memory.vcd.gz](../docs/evidence/final-session/waves/tb_instr_memory.vcd.gz) | 535 | tracked |
| [docs/evidence/final-session/waves/tb_interrupt_controller.log](../docs/evidence/final-session/waves/tb_interrupt_controller.log) | 237 | tracked |
| [docs/evidence/final-session/waves/tb_interrupt_controller.vcd.gz](../docs/evidence/final-session/waves/tb_interrupt_controller.vcd.gz) | 2725 | tracked |
| [docs/evidence/final-session/waves/tb_io_bus.log](../docs/evidence/final-session/waves/tb_io_bus.log) | 213 | tracked |
| [docs/evidence/final-session/waves/tb_io_bus.vcd.gz](../docs/evidence/final-session/waves/tb_io_bus.vcd.gz) | 1221 | tracked |
| [docs/evidence/final-session/waves/tb_prog_counter.log](../docs/evidence/final-session/waves/tb_prog_counter.log) | 231 | tracked |
| [docs/evidence/final-session/waves/tb_prog_counter.vcd.gz](../docs/evidence/final-session/waves/tb_prog_counter.vcd.gz) | 548 | tracked |
| [docs/evidence/final-session/waves/tb_pwm_demo.log](../docs/evidence/final-session/waves/tb_pwm_demo.log) | 201 | tracked |
| [docs/evidence/final-session/waves/tb_pwm_demo.vcd.gz](../docs/evidence/final-session/waves/tb_pwm_demo.vcd.gz) | 2099 | tracked |
| [docs/evidence/final-session/waves/tb_pwm_duty_sweep.log](../docs/evidence/final-session/waves/tb_pwm_duty_sweep.log) | 503 | tracked |
| [docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz](../docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz) | 20996 | tracked |
| [docs/evidence/final-session/waves/tb_register_file.log](../docs/evidence/final-session/waves/tb_register_file.log) | 235 | tracked |
| [docs/evidence/final-session/waves/tb_register_file.vcd.gz](../docs/evidence/final-session/waves/tb_register_file.vcd.gz) | 952 | tracked |
| [docs/evidence/final-session/waves/tb_standard_io.log](../docs/evidence/final-session/waves/tb_standard_io.log) | 441 | tracked |
| [docs/evidence/final-session/waves/tb_standard_io.vcd.gz](../docs/evidence/final-session/waves/tb_standard_io.vcd.gz) | 63985 | tracked |
| [docs/evidence/final-session/waves/tb_uart_echo.log](../docs/evidence/final-session/waves/tb_uart_echo.log) | 377 | tracked |
| [docs/evidence/final-session/waves/tb_uart_echo.vcd.gz](../docs/evidence/final-session/waves/tb_uart_echo.vcd.gz) | 17161 | tracked |
| [docs/evidence/ldi_add-capture.log](../docs/evidence/ldi_add-capture.log) | 271 | tracked |
| [docs/evidence/negative-controls.txt](../docs/evidence/negative-controls.txt) | 1789 | tracked |
| [docs/evidence/partner-haq-flags.json](../docs/evidence/partner-haq-flags.json) | 917 | tracked |
| [docs/evidence/partner-haq-flags.log](../docs/evidence/partner-haq-flags.log) | 81 | tracked |
| [docs/evidence/performance.json](../docs/evidence/performance.json) | 3063 | tracked |
| [docs/evidence/pwm-duty-sweep.json](../docs/evidence/pwm-duty-sweep.json) | 882 | tracked |
| [docs/evidence/pwm.json](../docs/evidence/pwm.json) | 1044 | tracked |
| [docs/evidence/regression.log](../docs/evidence/regression.log) | 3229 | tracked |
| [docs/evidence/results.json](../docs/evidence/results.json) | 10360 | tracked |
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
| [docs/evidence/spec/coexistence.svg](../docs/evidence/spec/coexistence.svg) | 47773 | tracked |
| [docs/evidence/spec/command-1.log](../docs/evidence/spec/command-1.log) | 3373 | tracked |
| [docs/evidence/spec/command-2.log](../docs/evidence/spec/command-2.log) | 11 | tracked |
| [docs/evidence/spec/command-3.log](../docs/evidence/spec/command-3.log) | 2003 | tracked |
| [docs/evidence/spec/command-4.log](../docs/evidence/spec/command-4.log) | 46 | tracked |
| [docs/evidence/spec/command-5.log](../docs/evidence/spec/command-5.log) | 103 | tracked |
| [docs/evidence/spec/command-6.log](../docs/evidence/spec/command-6.log) | 923 | tracked |
| [docs/evidence/spec/contracts.zip](../docs/evidence/spec/contracts.zip) | 115234 | tracked |
| [docs/evidence/spec/current-transfer.svg](../docs/evidence/spec/current-transfer.svg) | 18105 | tracked |
| [docs/evidence/spec/current.json](../docs/evidence/spec/current.json) | 78195 | tracked |
| [docs/evidence/spec/results.json](../docs/evidence/spec/results.json) | 21659 | tracked |
| [docs/evidence/spec/standard-io.svg](../docs/evidence/spec/standard-io.svg) | 294504 | tracked |
| [docs/evidence/spec/tb_dsd8_interrupt_top.log](../docs/evidence/spec/tb_dsd8_interrupt_top.log) | 245 | tracked |
| [docs/evidence/spec/tb_dsd8_interrupt_top.vcd.gz](../docs/evidence/spec/tb_dsd8_interrupt_top.vcd.gz) | 16727 | tracked |
| [docs/evidence/spec/tb_dsd8_top_bubblesort.log](../docs/evidence/spec/tb_dsd8_top_bubblesort.log) | 280 | tracked |
| [docs/evidence/spec/tb_dsd8_top_bubblesort.vcd.gz](../docs/evidence/spec/tb_dsd8_top_bubblesort.vcd.gz) | 43867 | tracked |
| [docs/evidence/spec/tb_dsd8_top_compare_loop.log](../docs/evidence/spec/tb_dsd8_top_compare_loop.log) | 277 | tracked |
| [docs/evidence/spec/tb_dsd8_top_compare_loop.vcd.gz](../docs/evidence/spec/tb_dsd8_top_compare_loop.vcd.gz) | 5219 | tracked |
| [docs/evidence/spec/tb_dsd8_top_ldi_add.log](../docs/evidence/spec/tb_dsd8_top_ldi_add.log) | 271 | tracked |
| [docs/evidence/spec/tb_dsd8_top_ldi_add.vcd.gz](../docs/evidence/spec/tb_dsd8_top_ldi_add.vcd.gz) | 3898 | tracked |
| [docs/evidence/spec/tb_dsd8_top_multiply.log](../docs/evidence/spec/tb_dsd8_top_multiply.log) | 275 | tracked |
| [docs/evidence/spec/tb_dsd8_top_multiply.vcd.gz](../docs/evidence/spec/tb_dsd8_top_multiply.vcd.gz) | 8138 | tracked |
| [docs/evidence/spec/tb_dsd8_top_popcount.log](../docs/evidence/spec/tb_dsd8_top_popcount.log) | 275 | tracked |
| [docs/evidence/spec/tb_dsd8_top_popcount.vcd.gz](../docs/evidence/spec/tb_dsd8_top_popcount.vcd.gz) | 7959 | tracked |
| [docs/evidence/spec/tb_dsd8_top_T34.log](../docs/evidence/spec/tb_dsd8_top_T34.log) | 267 | tracked |
| [docs/evidence/spec/tb_dsd8_top_T34.vcd.gz](../docs/evidence/spec/tb_dsd8_top_T34.vcd.gz) | 3948 | tracked |
| [docs/evidence/spec/tb_dsd8_top_walkthrough.log](../docs/evidence/spec/tb_dsd8_top_walkthrough.log) | 276 | tracked |
| [docs/evidence/spec/tb_dsd8_top_walkthrough.vcd.gz](../docs/evidence/spec/tb_dsd8_top_walkthrough.vcd.gz) | 5801 | tracked |
| [docs/evidence/spec/tb_pwm_demo.log](../docs/evidence/spec/tb_pwm_demo.log) | 201 | tracked |
| [docs/evidence/spec/tb_pwm_demo.vcd.gz](../docs/evidence/spec/tb_pwm_demo.vcd.gz) | 2100 | tracked |
| [docs/evidence/spec/tb_pwm_duty_sweep.log](../docs/evidence/spec/tb_pwm_duty_sweep.log) | 503 | tracked |
| [docs/evidence/spec/tb_pwm_duty_sweep.vcd.gz](../docs/evidence/spec/tb_pwm_duty_sweep.vcd.gz) | 20997 | tracked |
| [docs/evidence/spec/tb_standard_io.log](../docs/evidence/spec/tb_standard_io.log) | 441 | tracked |
| [docs/evidence/spec/tb_standard_io.vcd.gz](../docs/evidence/spec/tb_standard_io.vcd.gz) | 63985 | tracked |
| [docs/evidence/spec/tb_standard_optional.log](../docs/evidence/spec/tb_standard_optional.log) | 285 | tracked |
| [docs/evidence/spec/tb_standard_optional.vcd.gz](../docs/evidence/spec/tb_standard_optional.vcd.gz) | 8124 | tracked |
| [docs/evidence/spec/tb_uart.log](../docs/evidence/spec/tb_uart.log) | 260 | tracked |
| [docs/evidence/spec/tb_uart.vcd.gz](../docs/evidence/spec/tb_uart.vcd.gz) | 153596 | tracked |
| [docs/evidence/spec/tb_uart_echo.log](../docs/evidence/spec/tb_uart_echo.log) | 377 | tracked |
| [docs/evidence/spec/tb_uart_echo.vcd.gz](../docs/evidence/spec/tb_uart_echo.vcd.gz) | 17162 | tracked |
| [docs/evidence/spec/uart-echo.svg](../docs/evidence/spec/uart-echo.svg) | 117218 | tracked |
| [docs/evidence/spec/unit-tb_alu.log](../docs/evidence/spec/unit-tb_alu.log) | 86 | tracked |
| [docs/evidence/spec/unit-tb_alu_example.log](../docs/evidence/spec/unit-tb_alu_example.log) | 74 | tracked |
| [docs/evidence/spec/unit-tb_alu_random.log](../docs/evidence/spec/unit-tb_alu_random.log) | 1116 | tracked |
| [docs/evidence/spec/unit-tb_control_unit.log](../docs/evidence/spec/unit-tb_control_unit.log) | 102 | tracked |
| [docs/evidence/spec/unit-tb_cpu_handshake.log](../docs/evidence/spec/unit-tb_cpu_handshake.log) | 83 | tracked |
| [docs/evidence/spec/unit-tb_data_memory.log](../docs/evidence/spec/unit-tb_data_memory.log) | 99 | tracked |
| [docs/evidence/spec/unit-tb_dsd8_interrupt_top.log](../docs/evidence/spec/unit-tb_dsd8_interrupt_top.log) | 108 | tracked |
| [docs/evidence/spec/unit-tb_dsd8_top.log](../docs/evidence/spec/unit-tb_dsd8_top.log) | 137 | tracked |
| [docs/evidence/spec/unit-tb_flags_reg.log](../docs/evidence/spec/unit-tb_flags_reg.log) | 93 | tracked |
| [docs/evidence/spec/unit-tb_instr_decoder.log](../docs/evidence/spec/unit-tb_instr_decoder.log) | 100 | tracked |
| [docs/evidence/spec/unit-tb_instr_memory.log](../docs/evidence/spec/unit-tb_instr_memory.log) | 80 | tracked |
| [docs/evidence/spec/unit-tb_interrupt_controller.log](../docs/evidence/spec/unit-tb_interrupt_controller.log) | 98 | tracked |
| [docs/evidence/spec/unit-tb_io_bus.log](../docs/evidence/spec/unit-tb_io_bus.log) | 88 | tracked |
| [docs/evidence/spec/unit-tb_prog_counter.log](../docs/evidence/spec/unit-tb_prog_counter.log) | 100 | tracked |
| [docs/evidence/spec/unit-tb_pwm_controller.log](../docs/evidence/spec/unit-tb_pwm_controller.log) | 89 | tracked |
| [docs/evidence/spec/unit-tb_pwm_demo.log](../docs/evidence/spec/unit-tb_pwm_demo.log) | 74 | tracked |
| [docs/evidence/spec/unit-tb_pwm_duty_sweep.log](../docs/evidence/spec/unit-tb_pwm_duty_sweep.log) | 506 | tracked |
| [docs/evidence/spec/unit-tb_register_file.log](../docs/evidence/spec/unit-tb_register_file.log) | 103 | tracked |
| [docs/evidence/spec/unit-tb_standard_io.log](../docs/evidence/spec/unit-tb_standard_io.log) | 311 | tracked |
| [docs/evidence/spec/unit-tb_standard_optional.log](../docs/evidence/spec/unit-tb_standard_optional.log) | 149 | tracked |
| [docs/evidence/spec/unit-tb_uart.log](../docs/evidence/spec/unit-tb_uart.log) | 137 | tracked |
| [docs/evidence/spec/unit-tb_uart_echo.log](../docs/evidence/spec/unit-tb_uart_echo.log) | 249 | tracked |
| [docs/evidence/synthesis/dsd8_cpu-stat.json](../docs/evidence/synthesis/dsd8_cpu-stat.json) | 5836 | tracked |
| [docs/evidence/synthesis/dsd8_cpu.json.gz](../docs/evidence/synthesis/dsd8_cpu.json.gz) | 99852 | tracked |
| [docs/evidence/synthesis/dsd8_cpu.log.gz](../docs/evidence/synthesis/dsd8_cpu.log.gz) | 32812 | tracked |
| [docs/evidence/synthesis/dsd8_cpu.v.gz](../docs/evidence/synthesis/dsd8_cpu.v.gz) | 49746 | tracked |
| [docs/evidence/synthesis/dsd8_interrupt_top-stat.json](../docs/evidence/synthesis/dsd8_interrupt_top-stat.json) | 10763 | tracked |
| [docs/evidence/synthesis/dsd8_interrupt_top.json.gz](../docs/evidence/synthesis/dsd8_interrupt_top.json.gz) | 165711 | tracked |
| [docs/evidence/synthesis/dsd8_interrupt_top.log.gz](../docs/evidence/synthesis/dsd8_interrupt_top.log.gz) | 51093 | tracked |
| [docs/evidence/synthesis/dsd8_interrupt_top.v.gz](../docs/evidence/synthesis/dsd8_interrupt_top.v.gz) | 78658 | tracked |
| [docs/evidence/synthesis/dsd8_uart_top-stat.json](../docs/evidence/synthesis/dsd8_uart_top-stat.json) | 8661 | tracked |
| [docs/evidence/synthesis/dsd8_uart_top.json.gz](../docs/evidence/synthesis/dsd8_uart_top.json.gz) | 117863 | tracked |
| [docs/evidence/synthesis/dsd8_uart_top.log.gz](../docs/evidence/synthesis/dsd8_uart_top.log.gz) | 40935 | tracked |
| [docs/evidence/synthesis/dsd8_uart_top.v.gz](../docs/evidence/synthesis/dsd8_uart_top.v.gz) | 59047 | tracked |
| [docs/evidence/synthesis/gate-traces.zip](../docs/evidence/synthesis/gate-traces.zip) | 13277 | tracked |
| [docs/evidence/synthesis/interrupt_controller-stat.json](../docs/evidence/synthesis/interrupt_controller-stat.json) | 1510 | tracked |
| [docs/evidence/synthesis/interrupt_controller.json.gz](../docs/evidence/synthesis/interrupt_controller.json.gz) | 21418 | tracked |
| [docs/evidence/synthesis/interrupt_controller.log.gz](../docs/evidence/synthesis/interrupt_controller.log.gz) | 5418 | tracked |
| [docs/evidence/synthesis/interrupt_controller.v.gz](../docs/evidence/synthesis/interrupt_controller.v.gz) | 9879 | tracked |
| [docs/evidence/synthesis/io_bus-stat.json](../docs/evidence/synthesis/io_bus-stat.json) | 2575 | tracked |
| [docs/evidence/synthesis/io_bus.json.gz](../docs/evidence/synthesis/io_bus.json.gz) | 17679 | tracked |
| [docs/evidence/synthesis/io_bus.log.gz](../docs/evidence/synthesis/io_bus.log.gz) | 9069 | tracked |
| [docs/evidence/synthesis/io_bus.v.gz](../docs/evidence/synthesis/io_bus.v.gz) | 7587 | tracked |
| [docs/evidence/synthesis/pwm_controller-stat.json](../docs/evidence/synthesis/pwm_controller-stat.json) | 2219 | tracked |
| [docs/evidence/synthesis/pwm_controller.json.gz](../docs/evidence/synthesis/pwm_controller.json.gz) | 19698 | tracked |
| [docs/evidence/synthesis/pwm_controller.log.gz](../docs/evidence/synthesis/pwm_controller.log.gz) | 5966 | tracked |
| [docs/evidence/synthesis/pwm_controller.v.gz](../docs/evidence/synthesis/pwm_controller.v.gz) | 8339 | tracked |
| [docs/evidence/synthesis/rom-before.json](../docs/evidence/synthesis/rom-before.json) | 264 | tracked |
| [docs/evidence/synthesis/rom-before.log](../docs/evidence/synthesis/rom-before.log) | 4859 | tracked |
| [docs/evidence/synthesis/rom-zero-init.log](../docs/evidence/synthesis/rom-zero-init.log) | 271 | tracked |
| [docs/evidence/synthesis/summary.json](../docs/evidence/synthesis/summary.json) | 27281 | tracked |
| [docs/evidence/synthesis/system-gate.vcd.gz](../docs/evidence/synthesis/system-gate.vcd.gz) | 89561 | tracked |
| [docs/evidence/synthesis/uart-stat.json](../docs/evidence/synthesis/uart-stat.json) | 1608 | tracked |
| [docs/evidence/synthesis/uart.json.gz](../docs/evidence/synthesis/uart.json.gz) | 6953 | tracked |
| [docs/evidence/synthesis/uart.log.gz](../docs/evidence/synthesis/uart.log.gz) | 5548 | tracked |
| [docs/evidence/synthesis/uart.v.gz](../docs/evidence/synthesis/uart.v.gz) | 3147 | tracked |
| [docs/evidence/visual-evidence.json](../docs/evidence/visual-evidence.json) | 14162 | tracked |
| [docs/evidence/walkthrough.trace](../docs/evidence/walkthrough.trace) | 476 | tracked |
| [docs/execution.html](../docs/execution.html) | 11656 | tracked |
| [docs/FINAL_FIGURE_INVENTORY.md](../docs/FINAL_FIGURE_INVENTORY.md) | 13267 | tracked |
| [docs/FINAL_HANDOFF.md](../docs/FINAL_HANDOFF.md) | 8860 | tracked |
| [docs/FINAL_MASTER_AUDIT.md](../docs/FINAL_MASTER_AUDIT.md) | 3843 | tracked |
| [docs/FINAL_PRESENTATION_NOTES.md](../docs/FINAL_PRESENTATION_NOTES.md) | 17154 | tracked |
| [docs/FINAL_PROJECT_AUDIT.md](../docs/FINAL_PROJECT_AUDIT.md) | 12928 | tracked |
| [docs/FINAL_SPEC_COMPLIANCE_MATRIX.md](../docs/FINAL_SPEC_COMPLIANCE_MATRIX.md) | 26229 | tracked |
| [docs/FINAL_SUBMISSION_CHECKLIST.md](../docs/FINAL_SUBMISSION_CHECKLIST.md) | 5683 | tracked |
| [docs/FINAL_VISUAL_VERIFICATION.md](../docs/FINAL_VISUAL_VERIFICATION.md) | 10541 | tracked |
| [docs/GROUP_COMPARISON.md](../docs/GROUP_COMPARISON.md) | 6522 | tracked |
| [docs/handoff.html](../docs/handoff.html) | 15641 | tracked |
| [docs/IMPLEMENTATION_AUDIT.md](../docs/IMPLEMENTATION_AUDIT.md) | 15569 | tracked |
| [docs/index.html](../docs/index.html) | 22588 | tracked |
| [docs/JANUARY_01_FINAL_REVIEW.md](../docs/JANUARY_01_FINAL_REVIEW.md) | 10508 | tracked |
| [docs/modules.html](../docs/modules.html) | 28543 | tracked |
| [docs/PARTNER_REVIEW_PACKET.md](../docs/PARTNER_REVIEW_PACKET.md) | 2475 | tracked |
| [docs/PROFESSOR_AUDIO_REQUIREMENTS.md](../docs/PROFESSOR_AUDIO_REQUIREMENTS.md) | 3579 | tracked |
| [docs/PROFESSOR_FEEDBACK_COMPLIANCE.md](../docs/PROFESSOR_FEEDBACK_COMPLIANCE.md) | 6044 | tracked |
| [docs/PUBLICATION.md](../docs/PUBLICATION.md) | 10097 | tracked |
| [docs/PULL_REQUEST_BODY.md](../docs/PULL_REQUEST_BODY.md) | 4394 | tracked |
| [docs/reference/DSD-8_Processor_Interrupt_System.pptx](../docs/reference/DSD-8_Processor_Interrupt_System.pptx) | 138635 | tracked |
| [docs/reference/DSD8_Architecture_and_Toolchain_Guide.pptx](../docs/reference/DSD8_Architecture_and_Toolchain_Guide.pptx) | 310515 | tracked |
| [docs/reference/DSD8_PWM_Project_Presentation.pptx](../docs/reference/DSD8_PWM_Project_Presentation.pptx) | 69837 | tracked |
| [docs/reference/DSD8_TECHNICAL_VIVA_GUIDE.md](../docs/reference/DSD8_TECHNICAL_VIVA_GUIDE.md) | 26112 | tracked |
| [docs/reference/FACULTY_README_2026-12-03.md](../docs/reference/FACULTY_README_2026-12-03.md) | 43524 | tracked |
| [docs/reference/FINAL_PRESENTATION_GUIDE.md](../docs/reference/FINAL_PRESENTATION_GUIDE.md) | 8809 | tracked |
| [docs/reference/FINAL_PROJECT_COMPLETION_REPORT.md](../docs/reference/FINAL_PROJECT_COMPLETION_REPORT.md) | 9639 | tracked |
| `docs/reference/guide_ppt_text.txt` | 48354 | local or newly generated |
| [docs/reference/Interrupt_Implementation_Roadmap.md](../docs/reference/Interrupt_Implementation_Roadmap.md) | 22453 | tracked |
| `docs/reference/interrupt_ppt_text.txt` | 23258 | local or newly generated |
| [docs/reference/Interrupt_Quick_Reference.md](../docs/reference/Interrupt_Quick_Reference.md) | 14774 | tracked |
| `docs/reference/kickoff_text.txt` | 22056 | local or newly generated |
| [docs/reference/PWM_TECHNICAL_DEFENCE_GUIDE.md](../docs/reference/PWM_TECHNICAL_DEFENCE_GUIDE.md) | 17460 | tracked |
| `docs/reference/spec_text.txt` | 59179 | local or newly generated |
| [docs/reference/START_HERE_Interrupt_Addon.md](../docs/reference/START_HERE_Interrupt_Addon.md) | 11468 | tracked |
| [docs/reference/Timer_Counter_Interrupt_Specification.md](../docs/reference/Timer_Counter_Interrupt_Specification.md) | 42081 | tracked |
| [docs/reports/engineering-validation.json](../docs/reports/engineering-validation.json) | 11161 | tracked |
| [docs/reports/TrySync_Design_Report.pdf](../docs/reports/TrySync_Design_Report.pdf) | 283774 | tracked |
| [docs/reports/TrySync_Engineering_Report.pdf](../docs/reports/TrySync_Engineering_Report.pdf) | 2321148 | tracked |
| [docs/reports/TrySync_Verification_Report.pdf](../docs/reports/TrySync_Verification_Report.pdf) | 15595 | tracked |
| [docs/reports/validation.json](../docs/reports/validation.json) | 2532 | tracked |
| [docs/results.html](../docs/results.html) | 16686 | tracked |
| [docs/review.html](../docs/review.html) | 6909 | tracked |
| [docs/STANDARD_IO.md](../docs/STANDARD_IO.md) | 5807 | tracked |
| [docs/SYNTHESIS.md](../docs/SYNTHESIS.md) | 9416 | tracked |
| [docs/TEAM.md](../docs/TEAM.md) | 4446 | tracked |
| [docs/TESTBENCH_STRATEGY.md](../docs/TESTBENCH_STRATEGY.md) | 3887 | tracked |
| [docs/VIDEO.md](../docs/VIDEO.md) | 8170 | tracked |
| [docs/viva/ABDUL_WASIA.md](../docs/viva/ABDUL_WASIA.md) | 2453 | tracked |
| [docs/viva/FAROOQ_AHMED.md](../docs/viva/FAROOQ_AHMED.md) | 2182 | tracked |
| [docs/viva/MUHAMMAD_ZUHAIB.md](../docs/viva/MUHAMMAD_ZUHAIB.md) | 2216 | tracked |
| [docs/viva/SYSTEM_ANSWERS.md](../docs/viva/SYSTEM_ANSWERS.md) | 6475 | tracked |
| [DSD-8 Processor Project Kickoff.pdf](../DSD-8%20Processor%20Project%20Kickoff.pdf) | 10801519 | tracked |
| [DSD8-Processor-Project-Specification.pdf](../DSD8-Processor-Project-Specification.pdf) | 296252 | tracked |
| [DSD8_Interactive_Processor_Simulator.html](../DSD8_Interactive_Processor_Simulator.html) | 81190 | tracked |
| [dsd8asm.py](../dsd8asm.py) | 6367 | tracked |
| [dsd8sim.py](../dsd8sim.py) | 7712 | tracked |
| [extract_pdfs.py](../extract_pdfs.py) | 1028 | tracked |
| [final.md](../final.md) | 47765 | tracked |
| [README.md](../README.md) | 25848 | tracked |
| [rtl/alu.v](../rtl/alu.v) | 3113 | tracked |
| [rtl/control_unit.v](../rtl/control_unit.v) | 7425 | tracked |
| [rtl/data_memory.v](../rtl/data_memory.v) | 988 | tracked |
| [rtl/dsd8_cpu.v](../rtl/dsd8_cpu.v) | 8962 | tracked |
| [rtl/dsd8_interrupt_top.v](../rtl/dsd8_interrupt_top.v) | 3897 | tracked |
| [rtl/dsd8_top.v](../rtl/dsd8_top.v) | 3166 | tracked |
| [rtl/dsd8_uart_top.v](../rtl/dsd8_uart_top.v) | 1376 | tracked |
| [rtl/flags_reg.v](../rtl/flags_reg.v) | 949 | tracked |
| [rtl/instr_decoder.v](../rtl/instr_decoder.v) | 1387 | tracked |
| [rtl/instr_memory.v](../rtl/instr_memory.v) | 1344 | tracked |
| [rtl/interrupt_controller.v](../rtl/interrupt_controller.v) | 6915 | tracked |
| [rtl/io_bus.v](../rtl/io_bus.v) | 4765 | tracked |
| [rtl/prog_counter.v](../rtl/prog_counter.v) | 1013 | tracked |
| [rtl/pwm_controller.v](../rtl/pwm_controller.v) | 5870 | tracked |
| [rtl/register_file.v](../rtl/register_file.v) | 1358 | tracked |
| [rtl/uart.v](../rtl/uart.v) | 2726 | tracked |
| [run_dashboard.py](../run_dashboard.py) | 179 | tracked |
| [run_interrupt_tests.py](../run_interrupt_tests.py) | 1005 | tracked |
| [scripts/audit_external.py](../scripts/audit_external.py) | 3323 | tracked |
| [scripts/build_academic_reports.py](../scripts/build_academic_reports.py) | 9065 | tracked |
| [scripts/build_clock_evidence.py](../scripts/build_clock_evidence.py) | 12194 | tracked |
| [scripts/build_documentation_assets.py](../scripts/build_documentation_assets.py) | 24056 | tracked |
| [scripts/build_engineering_report.py](../scripts/build_engineering_report.py) | 23901 | tracked |
| [scripts/build_evidence.py](../scripts/build_evidence.py) | 15137 | tracked |
| [scripts/build_final_evidence.py](../scripts/build_final_evidence.py) | 11922 | tracked |
| [scripts/build_schematic_details.py](../scripts/build_schematic_details.py) | 2115 | tracked |
| [scripts/build_spec_evidence.py](../scripts/build_spec_evidence.py) | 7831 | tracked |
| [scripts/build_visual_evidence.py](../scripts/build_visual_evidence.py) | 26747 | tracked |
| [scripts/build_viva_presentation.py](../scripts/build_viva_presentation.py) | 57015 | tracked |
| [scripts/capture_gtkw.py](../scripts/capture_gtkw.py) | 2979 | tracked |
| [scripts/check_browser.mjs](../scripts/check_browser.mjs) | 4621 | tracked |
| [scripts/check_documentation_browser.mjs](../scripts/check_documentation_browser.mjs) | 5313 | tracked |
| [scripts/compose_final_report.py](../scripts/compose_final_report.py) | 77497 | tracked |
| [scripts/generate_conformance.py](../scripts/generate_conformance.py) | 9380 | tracked |
| [scripts/install_hooks.sh](../scripts/install_hooks.sh) | 620 | tracked |
| [scripts/lint.sh](../scripts/lint.sh) | 811 | tracked |
| [scripts/module_notes.py](../scripts/module_notes.py) | 9508 | tracked |
| [scripts/render_compliance.py](../scripts/render_compliance.py) | 5977 | tracked |
| [scripts/render_report.py](../scripts/render_report.py) | 24844 | tracked |
| [scripts/render_yosys_dot.mjs](../scripts/render_yosys_dot.mjs) | 425 | tracked |
| [scripts/replay_bugs.py](../scripts/replay_bugs.py) | 2535 | tracked |
| [scripts/run_all.py](../scripts/run_all.py) | 8503 | tracked |
| [scripts/run_conformance.py](../scripts/run_conformance.py) | 12116 | tracked |
| [scripts/run_live_dashboard.py](../scripts/run_live_dashboard.py) | 8404 | tracked |
| [scripts/run_partner.py](../scripts/run_partner.py) | 1889 | tracked |
| [scripts/run_spec_contracts.py](../scripts/run_spec_contracts.py) | 13497 | tracked |
| [scripts/run_synthesis.py](../scripts/run_synthesis.py) | 14550 | tracked |
| [scripts/run_unit_tests.py](../scripts/run_unit_tests.py) | 4328 | tracked |
| [scripts/run_wave.py](../scripts/run_wave.py) | 4142 | tracked |
| [scripts/validate_documentation.py](../scripts/validate_documentation.py) | 11604 | tracked |
| [scripts/validate_final_review.py](../scripts/validate_final_review.py) | 4012 | tracked |
| [scripts/validate_report.py](../scripts/validate_report.py) | 11289 | tracked |
| [scripts/validate_spec.py](../scripts/validate_spec.py) | 3496 | tracked |
| [scripts/vcd.py](../scripts/vcd.py) | 3408 | tracked |
| [scripts/verify_visual_evidence.py](../scripts/verify_visual_evidence.py) | 7898 | tracked |
| [scripts/wave_views.py](../scripts/wave_views.py) | 10466 | tracked |
| [scripts/windows_path.py](../scripts/windows_path.py) | 1049 | tracked |
| [sim/bubblesort.asm](../sim/bubblesort.asm) | 1697 | tracked |
| [sim/bubblesort.hex](../sim/bubblesort.hex) | 2560 | tracked |
| `sim/bubblesort_dut.trace` | 16252 | local or newly generated |
| `sim/bubblesort_gold.trace` | 16252 | local or newly generated |
| [sim/compare_loop.asm](../sim/compare_loop.asm) | 233 | tracked |
| [sim/compare_loop.hex](../sim/compare_loop.hex) | 2560 | tracked |
| `sim/dut.trace` | 16252 | local or newly generated |
| [sim/interrupt_smoke.asm](../sim/interrupt_smoke.asm) | 1112 | tracked |
| [sim/interrupt_smoke.hex](../sim/interrupt_smoke.hex) | 2560 | tracked |
| [sim/ldi_add.asm](../sim/ldi_add.asm) | 99 | tracked |
| [sim/ldi_add.hex](../sim/ldi_add.hex) | 2560 | tracked |
| [sim/multiply.asm](../sim/multiply.asm) | 764 | tracked |
| [sim/multiply.hex](../sim/multiply.hex) | 2560 | tracked |
| [sim/peripherals.v](../sim/peripherals.v) | 4293 | tracked |
| [sim/popcount.asm](../sim/popcount.asm) | 638 | tracked |
| [sim/popcount.hex](../sim/popcount.hex) | 2560 | tracked |
| [sim/standard_optional.asm](../sim/standard_optional.asm) | 370 | tracked |
| [sim/standard_optional.hex](../sim/standard_optional.hex) | 2560 | tracked |
| `sim/T01_dut.trace` | 306 | local or newly generated |
| `sim/T02_dut.trace` | 204 | local or newly generated |
| `sim/T03_dut.trace` | 306 | local or newly generated |
| `sim/T04_dut.trace` | 238 | local or newly generated |
| `sim/T05_dut.trace` | 170 | local or newly generated |
| `sim/T06_dut.trace` | 170 | local or newly generated |
| `sim/T07_dut.trace` | 102 | local or newly generated |
| `sim/T08_dut.trace` | 102 | local or newly generated |
| `sim/T09_dut.trace` | 238 | local or newly generated |
| `sim/T10_dut.trace` | 306 | local or newly generated |
| `sim/T11_dut.trace` | 204 | local or newly generated |
| `sim/T12_dut.trace` | 136 | local or newly generated |
| `sim/T13_dut.trace` | 714 | local or newly generated |
| `sim/T14_dut.trace` | 272 | local or newly generated |
| `sim/T15_dut.trace` | 340 | local or newly generated |
| `sim/T16_dut.trace` | 238 | local or newly generated |
| `sim/T17_dut.trace` | 238 | local or newly generated |
| `sim/T18_dut.trace` | 340 | local or newly generated |
| `sim/T19_dut.trace` | 170 | local or newly generated |
| `sim/T20_dut.trace` | 102 | local or newly generated |
| `sim/T21_dut.trace` | 238 | local or newly generated |
| `sim/T22_dut.trace` | 170 | local or newly generated |
| `sim/T23_dut.trace` | 170 | local or newly generated |
| `sim/T24_dut.trace` | 374 | local or newly generated |
| `sim/T25_dut.trace` | 238 | local or newly generated |
| `sim/T26_dut.trace` | 340 | local or newly generated |
| `sim/T27_dut.trace` | 238 | local or newly generated |
| `sim/T28_dut.trace` | 204 | local or newly generated |
| `sim/T29_dut.trace` | 204 | local or newly generated |
| `sim/T30_dut.trace` | 26248 | local or newly generated |
| `sim/T31_dut.trace` | 136 | local or newly generated |
| `sim/T32_dut.trace` | 136 | local or newly generated |
| `sim/T33_dut.trace` | 204 | local or newly generated |
| `sim/T34_dut.trace` | 136 | local or newly generated |
| `sim/T35_dut.trace` | 272 | local or newly generated |
| `sim/T36_dut.trace` | 1734 | local or newly generated |
| `sim/T37_dut.trace` | 1496 | local or newly generated |
| `sim/T38_dut.trace` | 16252 | local or newly generated |
| `sim/T39_dut.trace` | 714 | local or newly generated |
| `sim/T40_dut.trace` | 170 | local or newly generated |
| [sim/tb_spec_contract.v](../sim/tb_spec_contract.v) | 1991 | tracked |
| [sim/tb_synth_system.v](../sim/tb_synth_system.v) | 2007 | tracked |
| [sim/tb_uart_gate.v](../sim/tb_uart_gate.v) | 1642 | tracked |
| [sim/tests/T01.asm](../sim/tests/T01.asm) | 160 | tracked |
| [sim/tests/T01.hex](../sim/tests/T01.hex) | 2560 | tracked |
| [sim/tests/T01_gold.trace](../sim/tests/T01_gold.trace) | 306 | tracked |
| [sim/tests/T02.asm](../sim/tests/T02.asm) | 130 | tracked |
| [sim/tests/T02.hex](../sim/tests/T02.hex) | 2560 | tracked |
| [sim/tests/T02_gold.trace](../sim/tests/T02_gold.trace) | 204 | tracked |
| [sim/tests/T03.asm](../sim/tests/T03.asm) | 139 | tracked |
| [sim/tests/T03.hex](../sim/tests/T03.hex) | 2560 | tracked |
| [sim/tests/T03_gold.trace](../sim/tests/T03_gold.trace) | 306 | tracked |
| [sim/tests/T04.asm](../sim/tests/T04.asm) | 216 | tracked |
| [sim/tests/T04.hex](../sim/tests/T04.hex) | 2560 | tracked |
| [sim/tests/T04_gold.trace](../sim/tests/T04_gold.trace) | 238 | tracked |
| [sim/tests/T05.asm](../sim/tests/T05.asm) | 54 | tracked |
| [sim/tests/T05.hex](../sim/tests/T05.hex) | 2560 | tracked |
| [sim/tests/T05_gold.trace](../sim/tests/T05_gold.trace) | 170 | tracked |
| [sim/tests/T06.asm](../sim/tests/T06.asm) | 124 | tracked |
| [sim/tests/T06.hex](../sim/tests/T06.hex) | 2560 | tracked |
| [sim/tests/T06_gold.trace](../sim/tests/T06_gold.trace) | 170 | tracked |
| [sim/tests/T07.asm](../sim/tests/T07.asm) | 89 | tracked |
| [sim/tests/T07.hex](../sim/tests/T07.hex) | 2560 | tracked |
| [sim/tests/T07_gold.trace](../sim/tests/T07_gold.trace) | 102 | tracked |
| [sim/tests/T08.asm](../sim/tests/T08.asm) | 68 | tracked |
| [sim/tests/T08.hex](../sim/tests/T08.hex) | 2560 | tracked |
| [sim/tests/T08_gold.trace](../sim/tests/T08_gold.trace) | 102 | tracked |
| [sim/tests/T09.asm](../sim/tests/T09.asm) | 148 | tracked |
| [sim/tests/T09.hex](../sim/tests/T09.hex) | 2560 | tracked |
| [sim/tests/T09_gold.trace](../sim/tests/T09_gold.trace) | 238 | tracked |
| [sim/tests/T10.asm](../sim/tests/T10.asm) | 161 | tracked |
| [sim/tests/T10.hex](../sim/tests/T10.hex) | 2560 | tracked |
| [sim/tests/T10_gold.trace](../sim/tests/T10_gold.trace) | 306 | tracked |
| [sim/tests/T11.asm](../sim/tests/T11.asm) | 176 | tracked |
| [sim/tests/T11.hex](../sim/tests/T11.hex) | 2560 | tracked |
| [sim/tests/T11_gold.trace](../sim/tests/T11_gold.trace) | 204 | tracked |
| [sim/tests/T12.asm](../sim/tests/T12.asm) | 105 | tracked |
| [sim/tests/T12.hex](../sim/tests/T12.hex) | 2560 | tracked |
| [sim/tests/T12_gold.trace](../sim/tests/T12_gold.trace) | 136 | tracked |
| [sim/tests/T13.asm](../sim/tests/T13.asm) | 320 | tracked |
| [sim/tests/T13.hex](../sim/tests/T13.hex) | 2560 | tracked |
| [sim/tests/T13_gold.trace](../sim/tests/T13_gold.trace) | 714 | tracked |
| [sim/tests/T14.asm](../sim/tests/T14.asm) | 199 | tracked |
| [sim/tests/T14.hex](../sim/tests/T14.hex) | 2560 | tracked |
| [sim/tests/T14_gold.trace](../sim/tests/T14_gold.trace) | 272 | tracked |
| [sim/tests/T15.asm](../sim/tests/T15.asm) | 252 | tracked |
| [sim/tests/T15.hex](../sim/tests/T15.hex) | 2560 | tracked |
| [sim/tests/T15_gold.trace](../sim/tests/T15_gold.trace) | 340 | tracked |
| [sim/tests/T16.asm](../sim/tests/T16.asm) | 201 | tracked |
| [sim/tests/T16.hex](../sim/tests/T16.hex) | 2560 | tracked |
| [sim/tests/T16_gold.trace](../sim/tests/T16_gold.trace) | 238 | tracked |
| [sim/tests/T17.asm](../sim/tests/T17.asm) | 165 | tracked |
| [sim/tests/T17.hex](../sim/tests/T17.hex) | 2560 | tracked |
| [sim/tests/T17_gold.trace](../sim/tests/T17_gold.trace) | 238 | tracked |
| [sim/tests/T18.asm](../sim/tests/T18.asm) | 237 | tracked |
| [sim/tests/T18.hex](../sim/tests/T18.hex) | 2560 | tracked |
| [sim/tests/T18_gold.trace](../sim/tests/T18_gold.trace) | 340 | tracked |
| [sim/tests/T19.asm](../sim/tests/T19.asm) | 142 | tracked |
| [sim/tests/T19.hex](../sim/tests/T19.hex) | 2560 | tracked |
| [sim/tests/T19_gold.trace](../sim/tests/T19_gold.trace) | 170 | tracked |
| [sim/tests/T20.asm](../sim/tests/T20.asm) | 115 | tracked |
| [sim/tests/T20.hex](../sim/tests/T20.hex) | 2560 | tracked |
| [sim/tests/T20_gold.trace](../sim/tests/T20_gold.trace) | 102 | tracked |
| [sim/tests/T21.asm](../sim/tests/T21.asm) | 193 | tracked |
| [sim/tests/T21.hex](../sim/tests/T21.hex) | 2560 | tracked |
| [sim/tests/T21_gold.trace](../sim/tests/T21_gold.trace) | 238 | tracked |
| [sim/tests/T22.asm](../sim/tests/T22.asm) | 230 | tracked |
| [sim/tests/T22.hex](../sim/tests/T22.hex) | 2560 | tracked |
| [sim/tests/T22_gold.trace](../sim/tests/T22_gold.trace) | 170 | tracked |
| [sim/tests/T23.asm](../sim/tests/T23.asm) | 146 | tracked |
| [sim/tests/T23.hex](../sim/tests/T23.hex) | 2560 | tracked |
| [sim/tests/T23_gold.trace](../sim/tests/T23_gold.trace) | 170 | tracked |
| [sim/tests/T24.asm](../sim/tests/T24.asm) | 165 | tracked |
| [sim/tests/T24.hex](../sim/tests/T24.hex) | 2560 | tracked |
| [sim/tests/T24_gold.trace](../sim/tests/T24_gold.trace) | 374 | tracked |
| [sim/tests/T25.asm](../sim/tests/T25.asm) | 147 | tracked |
| [sim/tests/T25.hex](../sim/tests/T25.hex) | 2560 | tracked |
| [sim/tests/T25_gold.trace](../sim/tests/T25_gold.trace) | 238 | tracked |
| [sim/tests/T26.asm](../sim/tests/T26.asm) | 109 | tracked |
| [sim/tests/T26.hex](../sim/tests/T26.hex) | 2560 | tracked |
| [sim/tests/T26_gold.trace](../sim/tests/T26_gold.trace) | 340 | tracked |
| [sim/tests/T27.asm](../sim/tests/T27.asm) | 180 | tracked |
| [sim/tests/T27.hex](../sim/tests/T27.hex) | 2560 | tracked |
| [sim/tests/T27_gold.trace](../sim/tests/T27_gold.trace) | 238 | tracked |
| [sim/tests/T28.asm](../sim/tests/T28.asm) | 184 | tracked |
| [sim/tests/T28.hex](../sim/tests/T28.hex) | 2560 | tracked |
| [sim/tests/T28_gold.trace](../sim/tests/T28_gold.trace) | 204 | tracked |
| [sim/tests/T29.asm](../sim/tests/T29.asm) | 142 | tracked |
| [sim/tests/T29.hex](../sim/tests/T29.hex) | 2560 | tracked |
| [sim/tests/T29_gold.trace](../sim/tests/T29_gold.trace) | 204 | tracked |
| [sim/tests/T30.asm](../sim/tests/T30.asm) | 182 | tracked |
| [sim/tests/T30.hex](../sim/tests/T30.hex) | 2560 | tracked |
| [sim/tests/T30_gold.trace](../sim/tests/T30_gold.trace) | 26248 | tracked |
| [sim/tests/T31.asm](../sim/tests/T31.asm) | 83 | tracked |
| [sim/tests/T31.hex](../sim/tests/T31.hex) | 2560 | tracked |
| [sim/tests/T31_gold.trace](../sim/tests/T31_gold.trace) | 136 | tracked |
| [sim/tests/T32.asm](../sim/tests/T32.asm) | 144 | tracked |
| [sim/tests/T32.hex](../sim/tests/T32.hex) | 2560 | tracked |
| [sim/tests/T32_gold.trace](../sim/tests/T32_gold.trace) | 136 | tracked |
| [sim/tests/T33.asm](../sim/tests/T33.asm) | 158 | tracked |
| [sim/tests/T33.hex](../sim/tests/T33.hex) | 2560 | tracked |
| [sim/tests/T33_gold.trace](../sim/tests/T33_gold.trace) | 204 | tracked |
| [sim/tests/T34.asm](../sim/tests/T34.asm) | 79 | tracked |
| [sim/tests/T34.hex](../sim/tests/T34.hex) | 2560 | tracked |
| [sim/tests/T34_gold.trace](../sim/tests/T34_gold.trace) | 136 | tracked |
| [sim/tests/T35.asm](../sim/tests/T35.asm) | 203 | tracked |
| [sim/tests/T35.hex](../sim/tests/T35.hex) | 2560 | tracked |
| [sim/tests/T35_gold.trace](../sim/tests/T35_gold.trace) | 272 | tracked |
| [sim/tests/T36.asm](../sim/tests/T36.asm) | 188 | tracked |
| [sim/tests/T36.hex](../sim/tests/T36.hex) | 2560 | tracked |
| [sim/tests/T36_gold.trace](../sim/tests/T36_gold.trace) | 1734 | tracked |
| [sim/tests/T37.asm](../sim/tests/T37.asm) | 181 | tracked |
| [sim/tests/T37.hex](../sim/tests/T37.hex) | 2560 | tracked |
| [sim/tests/T37_gold.trace](../sim/tests/T37_gold.trace) | 1496 | tracked |
| [sim/tests/T38.asm](../sim/tests/T38.asm) | 686 | tracked |
| [sim/tests/T38.hex](../sim/tests/T38.hex) | 2560 | tracked |
| [sim/tests/T38_gold.trace](../sim/tests/T38_gold.trace) | 16252 | tracked |
| [sim/tests/T39.asm](../sim/tests/T39.asm) | 336 | tracked |
| [sim/tests/T39.hex](../sim/tests/T39.hex) | 2560 | tracked |
| [sim/tests/T39_gold.trace](../sim/tests/T39_gold.trace) | 714 | tracked |
| [sim/tests/T40.asm](../sim/tests/T40.asm) | 85 | tracked |
| [sim/tests/T40.hex](../sim/tests/T40.hex) | 2560 | tracked |
| [sim/tests/T40_gold.trace](../sim/tests/T40_gold.trace) | 170 | tracked |
| [sim/uart_echo.asm](../sim/uart_echo.asm) | 164 | tracked |
| [sim/uart_echo.hex](../sim/uart_echo.hex) | 2560 | tracked |
| [sim/walkthrough.asm](../sim/walkthrough.asm) | 328 | tracked |
| [sim/walkthrough.hex](../sim/walkthrough.hex) | 2560 | tracked |
| `sim/waves/DSD8_Demo_ALU.gtkw` | 212 | tracked |
| `sim/waves/DSD8_Demo_CPU_T36.gtkw` | 330 | tracked |
| `sim/waves/DSD8_Demo_Polling_Integration.gtkw` | 579 | tracked |
| `sim/waves/DSD8_Demo_Timer_Controller.gtkw` | 578 | tracked |
| `sim/waves/GTKwave.gtkw` | 716 | local or newly generated |
| `sim/waves/GTKwave.vcd` | 23932 | local or newly generated |
| `sim/waves/GTKwave_interrupt_controller.gtkw` | 756 | local or newly generated |
| `sim/waves/GTKwave_interrupt_controller.vcd` | 10952 | local or newly generated |
| `sim/waves/PWM_Basic.gtkw` | 279 | tracked |
| `sim/waves/PWM_Complementary_Deadtime.gtkw` | 392 | tracked |
| `sim/waves/PWM_CPU_Configuration.gtkw` | 560 | tracked |
| `sim/waves/PWM_Two_Channel.gtkw` | 350 | tracked |
| `sim/waves/sample_bubblesort.gtkw` | 1067 | local or newly generated |
| `sim/waves/sample_bubblesort.vcd` | 445008 | local or newly generated |
| `sim/waves/sample_multiply.gtkw` | 1062 | local or newly generated |
| `sim/waves/sample_multiply.vcd` | 54286 | local or newly generated |
| `sim/waves/sample_popcount.gtkw` | 1062 | local or newly generated |
| `sim/waves/sample_popcount.vcd` | 49539 | local or newly generated |
| `sim/waves/T01.gtkw` | 1038 | local or newly generated |
| `sim/waves/T01.vcd` | 34549 | local or newly generated |
| `sim/waves/T02.gtkw` | 1038 | local or newly generated |
| `sim/waves/T02.vcd` | 31208 | local or newly generated |
| `sim/waves/T03.gtkw` | 1038 | local or newly generated |
| `sim/waves/T03.vcd` | 34051 | local or newly generated |
| `sim/waves/T04.gtkw` | 1038 | local or newly generated |
| `sim/waves/T04.vcd` | 32419 | local or newly generated |
| `sim/waves/T05.gtkw` | 1038 | local or newly generated |
| `sim/waves/T05.vcd` | 28239 | local or newly generated |
| `sim/waves/T06.gtkw` | 1038 | local or newly generated |
| `sim/waves/T06.vcd` | 31141 | local or newly generated |
| `sim/waves/T07.gtkw` | 1038 | local or newly generated |
| `sim/waves/T07.vcd` | 29362 | local or newly generated |
| `sim/waves/T08.gtkw` | 1038 | local or newly generated |
| `sim/waves/T08.vcd` | 29489 | local or newly generated |
| `sim/waves/T09.gtkw` | 1038 | local or newly generated |
| `sim/waves/T09.vcd` | 31842 | local or newly generated |
| `sim/waves/T10.gtkw` | 1038 | local or newly generated |
| `sim/waves/T10.vcd` | 33999 | local or newly generated |
| `sim/waves/T11.gtkw` | 1038 | local or newly generated |
| `sim/waves/T11.vcd` | 31628 | local or newly generated |
| `sim/waves/T12.gtkw` | 1038 | local or newly generated |
| `sim/waves/T12.vcd` | 29644 | local or newly generated |
| `sim/waves/T13.gtkw` | 1038 | local or newly generated |
| `sim/waves/T13.vcd` | 42309 | local or newly generated |
| `sim/waves/T14.gtkw` | 1038 | local or newly generated |
| `sim/waves/T14.vcd` | 32324 | local or newly generated |
| `sim/waves/T15.gtkw` | 1038 | local or newly generated |
| `sim/waves/T15.vcd` | 35565 | local or newly generated |
| `sim/waves/T16.gtkw` | 1038 | local or newly generated |
| `sim/waves/T16.vcd` | 32744 | local or newly generated |
| `sim/waves/T17.gtkw` | 1038 | local or newly generated |
| `sim/waves/T17.vcd` | 32900 | local or newly generated |
| `sim/waves/T18.gtkw` | 1038 | local or newly generated |
| `sim/waves/T18.vcd` | 35451 | local or newly generated |
| `sim/waves/T19.gtkw` | 1038 | local or newly generated |
| `sim/waves/T19.vcd` | 30399 | local or newly generated |
| `sim/waves/T20.gtkw` | 1038 | local or newly generated |
| `sim/waves/T20.vcd` | 29007 | local or newly generated |
| `sim/waves/T21.gtkw` | 1038 | local or newly generated |
| `sim/waves/T21.vcd` | 32669 | local or newly generated |
| `sim/waves/T22.gtkw` | 1038 | local or newly generated |
| `sim/waves/T22.vcd` | 31436 | local or newly generated |
| `sim/waves/T23.gtkw` | 1038 | local or newly generated |
| `sim/waves/T23.vcd` | 29849 | local or newly generated |
| `sim/waves/T24.gtkw` | 1038 | local or newly generated |
| `sim/waves/T24.vcd` | 34753 | local or newly generated |
| `sim/waves/T25.gtkw` | 1038 | local or newly generated |
| `sim/waves/T25.vcd` | 32176 | local or newly generated |
| `sim/waves/T26.gtkw` | 1038 | local or newly generated |
| `sim/waves/T26.vcd` | 35089 | local or newly generated |
| `sim/waves/T27.gtkw` | 1038 | local or newly generated |
| `sim/waves/T27.vcd` | 31700 | local or newly generated |
| `sim/waves/T28.gtkw` | 1038 | local or newly generated |
| `sim/waves/T28.vcd` | 32191 | local or newly generated |
| `sim/waves/T29.gtkw` | 1038 | local or newly generated |
| `sim/waves/T29.vcd` | 31122 | local or newly generated |
| `sim/waves/T30.gtkw` | 1039 | local or newly generated |
| `sim/waves/T30.vcd` | 809084 | local or newly generated |
| `sim/waves/T31.gtkw` | 1038 | local or newly generated |
| `sim/waves/T31.vcd` | 29642 | local or newly generated |
| `sim/waves/T32.gtkw` | 1038 | local or newly generated |
| `sim/waves/T32.vcd` | 30012 | local or newly generated |
| `sim/waves/T33.gtkw` | 1038 | local or newly generated |
| `sim/waves/T33.vcd` | 31316 | local or newly generated |
| `sim/waves/T34.gtkw` | 1038 | local or newly generated |
| `sim/waves/T34.vcd` | 29822 | local or newly generated |
| `sim/waves/T35.gtkw` | 1038 | local or newly generated |
| `sim/waves/T35.vcd` | 33186 | local or newly generated |
| `sim/waves/T36.gtkw` | 1038 | local or newly generated |
| `sim/waves/T36.vcd` | 72635 | local or newly generated |
| `sim/waves/T37.gtkw` | 1038 | local or newly generated |
| `sim/waves/T37.vcd` | 67629 | local or newly generated |
| `sim/waves/T38.gtkw` | 1039 | local or newly generated |
| `sim/waves/T38.vcd` | 485113 | local or newly generated |
| `sim/waves/T39.gtkw` | 1038 | local or newly generated |
| `sim/waves/T39.vcd` | 44604 | local or newly generated |
| `sim/waves/T40.gtkw` | 1038 | local or newly generated |
| `sim/waves/T40.vcd` | 30294 | local or newly generated |
| `sim/waves/tb_alu.gtkw` | 152 | local or newly generated |
| `sim/waves/tb_alu.log` | 208 | local or newly generated |
| `sim/waves/tb_alu.vcd` | 4490 | local or newly generated |
| `sim/waves/tb_alu_random.gtkw` | 1045 | local or newly generated |
| `sim/waves/tb_alu_random.vcd` | 2230027 | local or newly generated |
| `sim/waves/tb_control_unit.gtkw` | 467 | local or newly generated |
| `sim/waves/tb_control_unit.log` | 233 | local or newly generated |
| `sim/waves/tb_control_unit.vcd` | 26694 | local or newly generated |
| `sim/waves/tb_cpu_handshake.gtkw` | 450 | local or newly generated |
| `sim/waves/tb_cpu_handshake.log` | 215 | local or newly generated |
| `sim/waves/tb_cpu_handshake.vcd` | 10086 | local or newly generated |
| `sim/waves/tb_data_memory.gtkw` | 169 | local or newly generated |
| `sim/waves/tb_data_memory.log` | 229 | local or newly generated |
| `sim/waves/tb_data_memory.vcd` | 59196 | local or newly generated |
| `sim/waves/tb_dsd8_bubblesort.gtkw` | 1069 | local or newly generated |
| `sim/waves/tb_dsd8_bubblesort.vcd` | 476949 | local or newly generated |
| `sim/waves/tb_dsd8_compare_loop.gtkw` | 722 | local or newly generated |
| `sim/waves/tb_dsd8_compare_loop.log` | 247 | local or newly generated |
| `sim/waves/tb_dsd8_compare_loop.trace` | 544 | local or newly generated |
| `sim/waves/tb_dsd8_compare_loop.vcd` | 22247 | local or newly generated |
| `sim/waves/tb_dsd8_interrupt_top.gtkw` | 818 | local or newly generated |
| `sim/waves/tb_dsd8_interrupt_top.log` | 245 | local or newly generated |
| `sim/waves/tb_dsd8_interrupt_top.vcd` | 95855 | local or newly generated |
| `sim/waves/tb_dsd8_T26.gtkw` | 722 | local or newly generated |
| `sim/waves/tb_dsd8_T26.log` | 238 | local or newly generated |
| `sim/waves/tb_dsd8_T26.trace` | 340 | local or newly generated |
| `sim/waves/tb_dsd8_T26.vcd` | 17118 | local or newly generated |
| `sim/waves/tb_dsd8_T36.gtkw` | 722 | local or newly generated |
| `sim/waves/tb_dsd8_T36.log` | 240 | local or newly generated |
| `sim/waves/tb_dsd8_T36.trace` | 1734 | local or newly generated |
| `sim/waves/tb_dsd8_T36.vcd` | 51959 | local or newly generated |
| `sim/waves/tb_dsd8_top.gtkw` | 328 | local or newly generated |
| `sim/waves/tb_dsd8_top.log` | 264 | local or newly generated |
| `sim/waves/tb_dsd8_top.vcd` | 22138 | local or newly generated |
| `sim/waves/tb_dsd8_top_bubblesort.gtkw` | 328 | local or newly generated |
| `sim/waves/tb_dsd8_top_bubblesort.log` | 280 | local or newly generated |
| `sim/waves/tb_dsd8_top_bubblesort.vcd` | 482835 | local or newly generated |
| `sim/waves/tb_dsd8_top_compare_loop.gtkw` | 328 | local or newly generated |
| `sim/waves/tb_dsd8_top_compare_loop.log` | 277 | local or newly generated |
| `sim/waves/tb_dsd8_top_compare_loop.vcd` | 26024 | local or newly generated |
| `sim/waves/tb_dsd8_top_ldi_add.gtkw` | 328 | local or newly generated |
| `sim/waves/tb_dsd8_top_ldi_add.log` | 271 | local or newly generated |
| `sim/waves/tb_dsd8_top_ldi_add.vcd` | 15307 | local or newly generated |
| `sim/waves/tb_dsd8_top_multiply.gtkw` | 328 | local or newly generated |
| `sim/waves/tb_dsd8_top_multiply.log` | 275 | local or newly generated |
| `sim/waves/tb_dsd8_top_multiply.vcd` | 58585 | local or newly generated |
| `sim/waves/tb_dsd8_top_popcount.gtkw` | 328 | local or newly generated |
| `sim/waves/tb_dsd8_top_popcount.log` | 275 | local or newly generated |
| `sim/waves/tb_dsd8_top_popcount.vcd` | 53388 | local or newly generated |
| `sim/waves/tb_dsd8_top_T34.gtkw` | 328 | local or newly generated |
| `sim/waves/tb_dsd8_top_T34.log` | 267 | local or newly generated |
| `sim/waves/tb_dsd8_top_T34.vcd` | 15372 | local or newly generated |
| `sim/waves/tb_dsd8_top_walkthrough.gtkw` | 328 | local or newly generated |
| `sim/waves/tb_dsd8_top_walkthrough.log` | 276 | local or newly generated |
| `sim/waves/tb_dsd8_top_walkthrough.vcd` | 24670 | local or newly generated |
| `sim/waves/tb_flags_reg.gtkw` | 147 | local or newly generated |
| `sim/waves/tb_flags_reg.log` | 221 | local or newly generated |
| `sim/waves/tb_flags_reg.vcd` | 1202 | local or newly generated |
| `sim/waves/tb_instr_decoder.gtkw` | 302 | local or newly generated |
| `sim/waves/tb_instr_decoder.log` | 232 | local or newly generated |
| `sim/waves/tb_instr_decoder.vcd` | 2466 | local or newly generated |
| `sim/waves/tb_instr_memory.gtkw` | 107 | local or newly generated |
| `sim/waves/tb_instr_memory.log` | 211 | local or newly generated |
| `sim/waves/tb_instr_memory.vcd` | 1491 | local or newly generated |
| `sim/waves/tb_interrupt_controller.gtkw` | 298 | local or newly generated |
| `sim/waves/tb_interrupt_controller.log` | 237 | local or newly generated |
| `sim/waves/tb_interrupt_controller.vcd` | 14391 | local or newly generated |
| `sim/waves/tb_io_bus.gtkw` | 290 | local or newly generated |
| `sim/waves/tb_io_bus.log` | 213 | local or newly generated |
| `sim/waves/tb_io_bus.vcd` | 3713 | local or newly generated |
| `sim/waves/tb_prog_counter.gtkw` | 179 | local or newly generated |
| `sim/waves/tb_prog_counter.log` | 231 | local or newly generated |
| `sim/waves/tb_prog_counter.vcd` | 1512 | local or newly generated |
| `sim/waves/tb_pwm_controller.gtkw` | 766 | local or newly generated |
| `sim/waves/tb_pwm_controller.log` | 222 | local or newly generated |
| `sim/waves/tb_pwm_controller.vcd` | 5522981 | local or newly generated |
| `sim/waves/tb_pwm_demo.gtkw` | 459 | local or newly generated |
| `sim/waves/tb_pwm_demo.log` | 201 | local or newly generated |
| `sim/waves/tb_pwm_demo.vcd` | 8627 | local or newly generated |
| `sim/waves/tb_pwm_duty_sweep.gtkw` | 650 | local or newly generated |
| `sim/waves/tb_pwm_duty_sweep.log` | 503 | local or newly generated |
| `sim/waves/tb_pwm_duty_sweep.vcd` | 114909 | local or newly generated |
| `sim/waves/tb_register_file.gtkw` | 252 | local or newly generated |
| `sim/waves/tb_register_file.log` | 235 | local or newly generated |
| `sim/waves/tb_register_file.vcd` | 3251 | local or newly generated |
| `sim/waves/tb_standard_io.gtkw` | 399 | local or newly generated |
| `sim/waves/tb_standard_io.log` | 441 | local or newly generated |
| `sim/waves/tb_standard_io.vcd` | 551166 | local or newly generated |
| `sim/waves/tb_standard_optional.gtkw` | 333 | local or newly generated |
| `sim/waves/tb_standard_optional.log` | 285 | local or newly generated |
| `sim/waves/tb_standard_optional.vcd` | 39346 | local or newly generated |
| `sim/waves/tb_uart.gtkw` | 206 | local or newly generated |
| `sim/waves/tb_uart.log` | 260 | local or newly generated |
| `sim/waves/tb_uart.vcd` | 1092844 | local or newly generated |
| `sim/waves/tb_uart_echo.gtkw` | 369 | local or newly generated |
| `sim/waves/tb_uart_echo.log` | 377 | local or newly generated |
| `sim/waves/tb_uart_echo.vcd` | 212482 | local or newly generated |
| `sim/waves/verified_dsd8_interrupt_top.gtkw` | 756 | local or newly generated |
| `sim/waves/verified_dsd8_interrupt_top.vcd` | 24092 | local or newly generated |
| `sim/waves/verified_interrupt_controller.gtkw` | 758 | local or newly generated |
| `sim/waves/verified_interrupt_controller.vcd` | 10960 | local or newly generated |
| [tb/dashboard_live.v](../tb/dashboard_live.v) | 7361 | tracked |
| [tb/README.md](../tb/README.md) | 2485 | tracked |
| [tb/rom_edges.hex](../tb/rom_edges.hex) | 20 | tracked |
| [tb/tb_alu.v](../tb/tb_alu.v) | 3543 | tracked |
| [tb/tb_alu_example.v](../tb/tb_alu_example.v) | 5846 | tracked |
| [tb/tb_alu_random.v](../tb/tb_alu_random.v) | 8667 | tracked |
| [tb/tb_control_unit.v](../tb/tb_control_unit.v) | 4546 | tracked |
| [tb/tb_cpu_handshake.v](../tb/tb_cpu_handshake.v) | 2151 | tracked |
| [tb/tb_data_memory.v](../tb/tb_data_memory.v) | 2201 | tracked |
| [tb/tb_dsd8.v](../tb/tb_dsd8.v) | 4680 | tracked |
| [tb/tb_dsd8_interrupt_top.v](../tb/tb_dsd8_interrupt_top.v) | 3976 | tracked |
| [tb/tb_dsd8_top.v](../tb/tb_dsd8_top.v) | 2333 | tracked |
| [tb/tb_flags_reg.v](../tb/tb_flags_reg.v) | 2003 | tracked |
| [tb/tb_instr_decoder.v](../tb/tb_instr_decoder.v) | 2954 | tracked |
| [tb/tb_instr_memory.v](../tb/tb_instr_memory.v) | 655 | tracked |
| [tb/tb_interrupt_controller.v](../tb/tb_interrupt_controller.v) | 5353 | tracked |
| [tb/tb_io_bus.v](../tb/tb_io_bus.v) | 2997 | tracked |
| [tb/tb_prog_counter.v](../tb/tb_prog_counter.v) | 2844 | tracked |
| [tb/tb_pwm_controller.v](../tb/tb_pwm_controller.v) | 17048 | tracked |
| [tb/tb_pwm_demo.v](../tb/tb_pwm_demo.v) | 4685 | tracked |
| [tb/tb_pwm_duty_sweep.v](../tb/tb_pwm_duty_sweep.v) | 3947 | tracked |
| [tb/tb_register_file.v](../tb/tb_register_file.v) | 3562 | tracked |
| [tb/tb_standard_io.v](../tb/tb_standard_io.v) | 5971 | tracked |
| [tb/tb_standard_optional.v](../tb/tb_standard_optional.v) | 1272 | tracked |
| [tb/tb_uart.v](../tb/tb_uart.v) | 1563 | tracked |
| [tb/tb_uart_echo.v](../tb/tb_uart_echo.v) | 3263 | tracked |
| [TESTING_REPORT.md](../TESTING_REPORT.md) | 9171 | tracked |
| [tests/conformance/README.md](../tests/conformance/README.md) | 986 | tracked |
| [tests/conformance/sample01_multiply.asm](../tests/conformance/sample01_multiply.asm) | 792 | tracked |
| [tests/conformance/sample02_popcount.asm](../tests/conformance/sample02_popcount.asm) | 661 | tracked |
| [tests/partner/haq_flags.v](../tests/partner/haq_flags.v) | 2158 | tracked |
| [tools/CHANGELOG.txt](../tools/CHANGELOG.txt) | 8170 | tracked |
| [tools/doc/innoextract.txt](../tools/doc/innoextract.txt) | 26128 | tracked |
| [tools/dsd8asm.py](../tools/dsd8asm.py) | 10619 | tracked |
| [tools/dsd8sim.py](../tools/dsd8sim.py) | 11277 | tracked |
| [tools/license/Boost.LICENSE_1_0.txt](../tools/license/Boost.LICENSE_1_0.txt) | 1338 | tracked |
| [tools/license/innoextract.LICENSE.txt](../tools/license/innoextract.LICENSE.txt) | 886 | tracked |
| [tools/license/liblzma.COPYING.txt](../tools/license/liblzma.COPYING.txt) | 2774 | tracked |
| [tools/license/libstdc++.COPYING.RUNTIME.txt](../tools/license/libstdc++.COPYING.RUNTIME.txt) | 3324 | tracked |
| [tools/license/libstdc++.COPYING3.txt](../tools/license/libstdc++.COPYING3.txt) | 35147 | tracked |
| [tools/README.txt](../tools/README.txt) | 2152 | tracked |
| [tools/VERSION.txt](../tools/VERSION.txt) | 134 | tracked |
| [web/index.html](../web/index.html) | 18261 | tracked |
| [web/style.css](../web/style.css) | 21983 | tracked |
