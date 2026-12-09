# Repository asset inventory

Generated from the actual checkout by `python scripts/build_documentation_assets.py --inventory`. SHA-256, sizes, VCD signal counts, image dimensions, PDF page counts and PowerPoint slide/note counts are in the [JSON inventory](evidence/documentation/asset-inventory.json).

Complete project tree except Git internals, caches and bundled third-party tool distribution. Local build/sim assets are listed but are not assumed published.

## Artifact counts

| Type | Files |
| --- | ---: |
| `.asm` | 51 |
| `.css` | 4 |
| `.gtkw` | 118 |
| `.hex` | 93 |
| `.html` | 13 |
| `.json` | 67 |
| `.json.gz` | 7 |
| `.log` | 168 |
| `.log.gz` | 7 |
| `.md` | 65 |
| `.mjs` | 4 |
| `.pdf` | 5 |
| `.png` | 174 |
| `.pptx` | 4 |
| `.py` | 43 |
| `.sh` | 2 |
| `.svg` | 97 |
| `.tcl` | 32 |
| `.trace` | 253 |
| `.tsv` | 1 |
| `.txt` | 15 |
| `.v` | 63 |
| `.v.gz` | 7 |
| `.vcd` | 151 |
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
| `build/documentation-browser/engineering-1440.png` | 116644 | local or newly generated |
| `build/documentation-browser/engineering-390.png` | 40644 | local or newly generated |
| `build/documentation-browser/results.json` | 837 | local or newly generated |
| `build/documentation-browser/review-1440.png` | 95365 | local or newly generated |
| `build/documentation-browser/review-390.png` | 43539 | local or newly generated |
| `build/documentation-browser/waveforms-1440.png` | 174680 | local or newly generated |
| `build/documentation-browser/waveforms-390.png` | 55073 | local or newly generated |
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
| `build/engineering-preview/contact-1.png` | 614810 | local or newly generated |
| `build/engineering-preview/contact-2.png` | 651353 | local or newly generated |
| `build/engineering-preview/contact-3.png` | 604408 | local or newly generated |
| `build/engineering-preview/contact-4.png` | 124231 | local or newly generated |
| `build/engineering-preview/page-01.png` | 88076 | local or newly generated |
| `build/engineering-preview/page-02.png` | 84527 | local or newly generated |
| `build/engineering-preview/page-03.png` | 91547 | local or newly generated |
| `build/engineering-preview/page-04.png` | 114573 | local or newly generated |
| `build/engineering-preview/page-05.png` | 104552 | local or newly generated |
| `build/engineering-preview/page-06.png` | 110390 | local or newly generated |
| `build/engineering-preview/page-07.png` | 87262 | local or newly generated |
| `build/engineering-preview/page-08.png` | 112470 | local or newly generated |
| `build/engineering-preview/page-09.png` | 129132 | local or newly generated |
| `build/engineering-preview/page-10.png` | 117287 | local or newly generated |
| `build/engineering-preview/page-11.png` | 108618 | local or newly generated |
| `build/engineering-preview/page-12.png` | 115466 | local or newly generated |
| `build/engineering-preview/page-13.png` | 113713 | local or newly generated |
| `build/engineering-preview/page-14.png` | 111792 | local or newly generated |
| `build/engineering-preview/page-15.png` | 111791 | local or newly generated |
| `build/engineering-preview/page-16.png` | 129943 | local or newly generated |
| `build/engineering-preview/page-17.png` | 107656 | local or newly generated |
| `build/engineering-preview/page-18.png` | 113683 | local or newly generated |
| `build/engineering-preview/page-19.png` | 100224 | local or newly generated |
| `build/engineering-preview/page-20.png` | 116462 | local or newly generated |
| `build/engineering-preview/page-21.png` | 105601 | local or newly generated |
| `build/engineering-preview/page-22.png` | 92775 | local or newly generated |
| `build/engineering-preview/page-23.png` | 90198 | local or newly generated |
| `build/engineering-preview/page-24.png` | 154403 | local or newly generated |
| `build/engineering-preview/page-25.png` | 140395 | local or newly generated |
| `build/engineering-preview/page-26.png` | 110346 | local or newly generated |
| `build/engineering-preview/page-27.png` | 133790 | local or newly generated |
| `build/engineering-preview/page-28.png` | 156718 | local or newly generated |
| `build/engineering-preview/page-29.png` | 80845 | local or newly generated |
| `build/engineering-preview/page-30.png` | 102105 | local or newly generated |
| `build/engineering-preview/page-31.png` | 80965 | local or newly generated |
| `build/engineering-preview/page-32.png` | 93344 | local or newly generated |
| `build/engineering-preview/page-33.png` | 95002 | local or newly generated |
| `build/engineering-preview/page-34.png` | 85135 | local or newly generated |
| `build/engineering-preview/page-35.png` | 69675 | local or newly generated |
| `build/engineering-preview/page-36.png` | 76136 | local or newly generated |
| `build/engineering-preview/page-37.png` | 67158 | local or newly generated |
| `build/engineering-preview/page-38.png` | 84056 | local or newly generated |
| `build/engineering-preview/page-39.png` | 83413 | local or newly generated |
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
| `build/spec-ci/C25.vcd.gz` | 7962 | local or newly generated |
| `build/spec-ci/C29.vcd.gz` | 26528 | local or newly generated |
| `build/spec-ci/C34.vcd.gz` | 136948 | local or newly generated |
| `build/spec-ci/C35.vcd.gz` | 5382 | local or newly generated |
| `build/spec-ci/C36.vcd.gz` | 8135 | local or newly generated |
| `build/spec-ci/C37.vcd.gz` | 7956 | local or newly generated |
| `build/spec-ci/C39.vcd.gz` | 14534 | local or newly generated |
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
| `build/visual-review/dashboard-1.png` | 515351 | local or newly generated |
| `build/visual-review/dashboard-2.png` | 557851 | local or newly generated |
| `build/visual-review/dashboard-3.png` | 90971 | local or newly generated |
| `build/visual-review/waveforms-1.png` | 392692 | local or newly generated |
| `build/visual-review/waveforms-2.png` | 338694 | local or newly generated |
| `build/visual-review/waveforms-3.png` | 260751 | local or newly generated |
| `build/visual-review/waveforms-4.png` | 223689 | local or newly generated |
| `build/visual-review/waveforms-5.png` | 160587 | local or newly generated |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | 1388 | tracked |
| `conversation_log.md` | 87732 | local or newly generated |
| [dashboard/__init__.py](../dashboard/__init__.py) | 82 | tracked |
| [dashboard/assets/replay.json](../dashboard/assets/replay.json) | 336399 | tracked |
| [dashboard/build_data.py](../dashboard/build_data.py) | 1130 | tracked |
| [dashboard/guide.html](../dashboard/guide.html) | 3165 | tracked |
| [dashboard/index.html](../dashboard/index.html) | 9685 | tracked |
| [dashboard/README.md](../dashboard/README.md) | 7881 | tracked |
| [dashboard/screenshots/add-writeback-datapath.png](../dashboard/screenshots/add-writeback-datapath.png) | 112701 | tracked |
| [dashboard/screenshots/manifest.json](../dashboard/screenshots/manifest.json) | 38126 | tracked |
| [dashboard/screenshots/memory-io-desktop-full.png](../dashboard/screenshots/memory-io-desktop-full.png) | 177275 | tracked |
| [dashboard/screenshots/memory-io.png](../dashboard/screenshots/memory-io.png) | 120966 | tracked |
| [dashboard/screenshots/mobile-peripherals.png](../dashboard/screenshots/mobile-peripherals.png) | 42397 | tracked |
| [dashboard/screenshots/mobile.png](../dashboard/screenshots/mobile.png) | 35369 | tracked |
| [dashboard/screenshots/peripherals.png](../dashboard/screenshots/peripherals.png) | 124822 | tracked |
| [dashboard/screenshots/processor-add.png](../dashboard/screenshots/processor-add.png) | 109921 | tracked |
| [dashboard/screenshots/processor-mobile-full.png](../dashboard/screenshots/processor-mobile-full.png) | 122478 | tracked |
| [dashboard/screenshots/processor-overview-desktop.png](../dashboard/screenshots/processor-overview-desktop.png) | 100498 | tracked |
| [dashboard/screenshots/pwm-timer-uart-desktop-full.png](../dashboard/screenshots/pwm-timer-uart-desktop-full.png) | 197219 | tracked |
| [dashboard/screenshots/pwm-timer-uart-mobile-full.png](../dashboard/screenshots/pwm-timer-uart-mobile-full.png) | 140787 | tracked |
| [dashboard/screenshots/uart-timer-evidence.png](../dashboard/screenshots/uart-timer-evidence.png) | 160761 | tracked |
| [dashboard/screenshots/verification-synthesis-desktop-full.png](../dashboard/screenshots/verification-synthesis-desktop-full.png) | 168135 | tracked |
| [dashboard/screenshots/verification-synthesis.png](../dashboard/screenshots/verification-synthesis.png) | 169072 | tracked |
| [dashboard/server.py](../dashboard/server.py) | 5576 | tracked |
| [dashboard/static/dashboard.css](../dashboard/static/dashboard.css) | 8198 | tracked |
| [dashboard/static/favicon.svg](../dashboard/static/favicon.svg) | 366 | tracked |
| [dashboard/tests/browser.mjs](../dashboard/tests/browser.mjs) | 15291 | tracked |
| [dashboard/tests/test_server.py](../dashboard/tests/test_server.py) | 6060 | tracked |
| [DELIVERABLES_SUMMARY.md](../DELIVERABLES_SUMMARY.md) | 4367 | tracked |
| [doc/ASSESSMENT_EVIDENCE_PLAN.md](../doc/ASSESSMENT_EVIDENCE_PLAN.md) | 9639 | tracked |
| [doc/BUG_LOG.md](../doc/BUG_LOG.md) | 3857 | tracked |
| [doc/bug_log_template.md](../doc/bug_log_template.md) | 768 | tracked |
| [doc/DESIGN_REPORT.md](../doc/DESIGN_REPORT.md) | 18411 | tracked |
| [doc/design_report_template.md](../doc/design_report_template.md) | 1765 | tracked |
| [doc/ENGINEERING_REPORT.md](../doc/ENGINEERING_REPORT.md) | 83366 | tracked |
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
| [docs/assets/engineering/manifest.json](../docs/assets/engineering/manifest.json) | 17462 | tracked |
| [docs/assets/engineering/pwm-detail.png](../docs/assets/engineering/pwm-detail.png) | 30773 | tracked |
| [docs/assets/engineering/pwm-gtkw.png](../docs/assets/engineering/pwm-gtkw.png) | 34296 | tracked |
| [docs/assets/engineering/pwm-map.svg](../docs/assets/engineering/pwm-map.svg) | 1560 | tracked |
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
| [docs/assets/engineering.css](../docs/assets/engineering.css) | 4600 | tracked |
| [docs/assets/fsm.svg](../docs/assets/fsm.svg) | 1878 | tracked |
| [docs/assets/peripherals.svg](../docs/assets/peripherals.svg) | 2296 | tracked |
| [docs/assets/physical.svg](../docs/assets/physical.svg) | 985 | tracked |
| [docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx](../docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx) | 417202 | tracked |
| [docs/assets/report.css](../docs/assets/report.css) | 5632 | tracked |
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
| [docs/DEMONSTRATIONS.md](../docs/DEMONSTRATIONS.md) | 3551 | tracked |
| [docs/DOCUMENTATION_BUILD.md](../docs/DOCUMENTATION_BUILD.md) | 5734 | tracked |
| [docs/DOCUMENTATION_PLAN.md](../docs/DOCUMENTATION_PLAN.md) | 3753 | tracked |
| [docs/DOCUMENTATION_UPDATE_SUMMARY.md](../docs/DOCUMENTATION_UPDATE_SUMMARY.md) | 7228 | tracked |
| [docs/engineering.html](../docs/engineering.html) | 106741 | tracked |
| [docs/evidence/alu-coverage.txt](../docs/evidence/alu-coverage.txt) | 1043 | tracked |
| [docs/evidence/baseline-traces.zip](../docs/evidence/baseline-traces.zip) | 13426 | tracked |
| [docs/evidence/clock-cycles.md](../docs/evidence/clock-cycles.md) | 41214 | tracked |
| [docs/evidence/clock-level.json](../docs/evidence/clock-level.json) | 238422 | tracked |
| [docs/evidence/compare_loop-capture.log](../docs/evidence/compare_loop-capture.log) | 277 | tracked |
| [docs/evidence/compare_loop.reference.trace](../docs/evidence/compare_loop.reference.trace) | 544 | tracked |
| [docs/evidence/compare_loop.state.json](../docs/evidence/compare_loop.state.json) | 316 | tracked |
| [docs/evidence/compare_loop.trace](../docs/evidence/compare_loop.trace) | 544 | tracked |
| [docs/evidence/documentation/docs-assets-presentation-TriSync_DSD8_Final_Viva.md](../docs/evidence/documentation/docs-assets-presentation-TriSync_DSD8_Final_Viva.md) | 15489 | tracked |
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
| [docs/evidence/final-session/final-review.json](../docs/evidence/final-session/final-review.json) | 10957 | tracked |
| [docs/evidence/final-session/gate-rerun.json](../docs/evidence/final-session/gate-rerun.json) | 9785 | tracked |
| [docs/evidence/final-session/measurements.json](../docs/evidence/final-session/measurements.json) | 6781 | tracked |
| [docs/evidence/final-session/report-figures.json](../docs/evidence/final-session/report-figures.json) | 13433 | tracked |
| [docs/evidence/final-session/review-check-1.log](../docs/evidence/final-session/review-check-1.log) | 2373 | tracked |
| [docs/evidence/final-session/review-check-2.log](../docs/evidence/final-session/review-check-2.log) | 842 | tracked |
| [docs/evidence/final-session/review-check-3.log](../docs/evidence/final-session/review-check-3.log) | 349 | tracked |
| [docs/evidence/final-session/review-check-4.log](../docs/evidence/final-session/review-check-4.log) | 116 | tracked |
| [docs/evidence/final-session/review-check-5.log](../docs/evidence/final-session/review-check-5.log) | 125 | tracked |
| [docs/evidence/final-session/review-check-6.log](../docs/evidence/final-session/review-check-6.log) | 971 | tracked |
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
| [docs/evidence/final-session/visual-audit.json](../docs/evidence/final-session/visual-audit.json) | 20892 | tracked |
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
| [docs/evidence/spec/current.json](../docs/evidence/spec/current.json) | 77013 | tracked |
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
| [docs/evidence/walkthrough.trace](../docs/evidence/walkthrough.trace) | 476 | tracked |
| [docs/execution.html](../docs/execution.html) | 11656 | tracked |
| [docs/FINAL_FIGURE_INVENTORY.md](../docs/FINAL_FIGURE_INVENTORY.md) | 12157 | tracked |
| [docs/FINAL_HANDOFF.md](../docs/FINAL_HANDOFF.md) | 7912 | tracked |
| [docs/FINAL_MASTER_AUDIT.md](../docs/FINAL_MASTER_AUDIT.md) | 3843 | tracked |
| [docs/FINAL_PRESENTATION_NOTES.md](../docs/FINAL_PRESENTATION_NOTES.md) | 16987 | tracked |
| [docs/FINAL_PROJECT_AUDIT.md](../docs/FINAL_PROJECT_AUDIT.md) | 12928 | tracked |
| [docs/FINAL_SPEC_COMPLIANCE_MATRIX.md](../docs/FINAL_SPEC_COMPLIANCE_MATRIX.md) | 25830 | tracked |
| [docs/FINAL_SUBMISSION_CHECKLIST.md](../docs/FINAL_SUBMISSION_CHECKLIST.md) | 5485 | tracked |
| [docs/FINAL_VISUAL_VERIFICATION.md](../docs/FINAL_VISUAL_VERIFICATION.md) | 9142 | tracked |
| [docs/GROUP_COMPARISON.md](../docs/GROUP_COMPARISON.md) | 6522 | tracked |
| [docs/handoff.html](../docs/handoff.html) | 13729 | tracked |
| [docs/IMPLEMENTATION_AUDIT.md](../docs/IMPLEMENTATION_AUDIT.md) | 15297 | tracked |
| [docs/index.html](../docs/index.html) | 22588 | tracked |
| [docs/modules.html](../docs/modules.html) | 28543 | tracked |
| [docs/PARTNER_REVIEW_PACKET.md](../docs/PARTNER_REVIEW_PACKET.md) | 2475 | tracked |
| [docs/PROFESSOR_AUDIO_REQUIREMENTS.md](../docs/PROFESSOR_AUDIO_REQUIREMENTS.md) | 3516 | tracked |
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
| [docs/reports/engineering-validation.json](../docs/reports/engineering-validation.json) | 10180 | tracked |
| [docs/reports/TrySync_Design_Report.pdf](../docs/reports/TrySync_Design_Report.pdf) | 283774 | tracked |
| [docs/reports/TrySync_Engineering_Report.pdf](../docs/reports/TrySync_Engineering_Report.pdf) | 1801633 | tracked |
| [docs/reports/TrySync_Verification_Report.pdf](../docs/reports/TrySync_Verification_Report.pdf) | 15595 | tracked |
| [docs/reports/validation.json](../docs/reports/validation.json) | 2532 | tracked |
| [docs/results.html](../docs/results.html) | 16686 | tracked |
| [docs/review.html](../docs/review.html) | 6698 | tracked |
| [docs/STANDARD_IO.md](../docs/STANDARD_IO.md) | 5807 | tracked |
| [docs/SYNTHESIS.md](../docs/SYNTHESIS.md) | 8663 | tracked |
| [docs/TEAM.md](../docs/TEAM.md) | 3784 | tracked |
| [docs/TESTBENCH_STRATEGY.md](../docs/TESTBENCH_STRATEGY.md) | 3887 | tracked |
| [docs/VIDEO.md](../docs/VIDEO.md) | 9158 | tracked |
| [docs/viva/ABDUL_WASIA.md](../docs/viva/ABDUL_WASIA.md) | 1692 | tracked |
| [docs/viva/FAROOQ_AHMED.md](../docs/viva/FAROOQ_AHMED.md) | 1492 | tracked |
| [docs/viva/MUHAMMAD_ZUHAIB.md](../docs/viva/MUHAMMAD_ZUHAIB.md) | 1569 | tracked |
| [docs/viva/SYSTEM_ANSWERS.md](../docs/viva/SYSTEM_ANSWERS.md) | 5422 | tracked |
| [DSD-8 Processor Project Kickoff.pdf](../DSD-8%20Processor%20Project%20Kickoff.pdf) | 10801519 | tracked |
| [DSD8-Processor-Project-Specification.pdf](../DSD8-Processor-Project-Specification.pdf) | 296252 | tracked |
| [DSD8_Interactive_Processor_Simulator.html](../DSD8_Interactive_Processor_Simulator.html) | 81190 | tracked |
| [dsd8asm.py](../dsd8asm.py) | 6367 | tracked |
| [dsd8sim.py](../dsd8sim.py) | 7712 | tracked |
| [extract_pdfs.py](../extract_pdfs.py) | 1028 | tracked |
| [final.md](../final.md) | 47765 | tracked |
| [README.md](../README.md) | 19736 | tracked |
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
| [scripts/build_documentation_assets.py](../scripts/build_documentation_assets.py) | 22805 | tracked |
| [scripts/build_engineering_report.py](../scripts/build_engineering_report.py) | 18648 | tracked |
| [scripts/build_evidence.py](../scripts/build_evidence.py) | 13647 | tracked |
| [scripts/build_final_evidence.py](../scripts/build_final_evidence.py) | 11922 | tracked |
| [scripts/build_schematic_details.py](../scripts/build_schematic_details.py) | 2115 | tracked |
| [scripts/build_spec_evidence.py](../scripts/build_spec_evidence.py) | 7831 | tracked |
| [scripts/build_viva_presentation.py](../scripts/build_viva_presentation.py) | 56550 | tracked |
| [scripts/capture_gtkw.py](../scripts/capture_gtkw.py) | 2979 | tracked |
| [scripts/check_browser.mjs](../scripts/check_browser.mjs) | 4621 | tracked |
| [scripts/check_documentation_browser.mjs](../scripts/check_documentation_browser.mjs) | 4694 | tracked |
| [scripts/compose_final_report.py](../scripts/compose_final_report.py) | 68124 | tracked |
| [scripts/generate_conformance.py](../scripts/generate_conformance.py) | 9380 | tracked |
| [scripts/install_hooks.sh](../scripts/install_hooks.sh) | 620 | tracked |
| [scripts/lint.sh](../scripts/lint.sh) | 811 | tracked |
| [scripts/module_notes.py](../scripts/module_notes.py) | 9508 | tracked |
| [scripts/render_compliance.py](../scripts/render_compliance.py) | 5977 | tracked |
| [scripts/render_report.py](../scripts/render_report.py) | 24527 | tracked |
| [scripts/render_yosys_dot.mjs](../scripts/render_yosys_dot.mjs) | 425 | tracked |
| [scripts/replay_bugs.py](../scripts/replay_bugs.py) | 2535 | tracked |
| [scripts/run_all.py](../scripts/run_all.py) | 8503 | tracked |
| [scripts/run_conformance.py](../scripts/run_conformance.py) | 12116 | tracked |
| [scripts/run_partner.py](../scripts/run_partner.py) | 1889 | tracked |
| [scripts/run_spec_contracts.py](../scripts/run_spec_contracts.py) | 13445 | tracked |
| [scripts/run_synthesis.py](../scripts/run_synthesis.py) | 14550 | tracked |
| [scripts/run_unit_tests.py](../scripts/run_unit_tests.py) | 4328 | tracked |
| [scripts/run_wave.py](../scripts/run_wave.py) | 4142 | tracked |
| [scripts/validate_documentation.py](../scripts/validate_documentation.py) | 8701 | tracked |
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
