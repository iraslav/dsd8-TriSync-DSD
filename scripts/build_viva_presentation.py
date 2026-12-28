#!/usr/bin/env python3
"""Build the editable viva deck and matching slide-by-slide notes.

Optional presentation-generation dependencies: python-pptx and Pillow.
"""
from bisect import bisect_right
from pathlib import Path
import json
import math
import sys

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from vcd import VCD

DOCS = ROOT / 'docs'
WAVES = DOCS / 'assets' / 'waveforms'
OUTPUT = DOCS / 'assets' / 'presentation' / 'TriSync_DSD8_Final_Viva.pptx'
NOTES = DOCS / 'FINAL_PRESENTATION_NOTES.md'
RASTER = ROOT / 'build' / 'presentation_assets'

SWEEP_WINDOWS = {
    0: (116, 2656), 64: (2746, 5286), 128: (5376, 7916),
    191: (8006, 10546), 255: (10636, 13176),
}

NAVY = '0B1524'
PANEL = '14283A'
PANEL2 = '1B3548'
TEAL = '51D7B5'
GOLD = 'F2C866'
WHITE = 'F2F6FA'
MUTED = 'A9BDCA'
RED = 'F08D82'
FONT = 'Aptos'
MONO = 'Cascadia Mono'


def color(value):
    return RGBColor.from_string(value)


def font(path, size):
    candidates = [
        Path('C:/Windows/Fonts/consola.ttf') if path == 'mono' else Path('C:/Windows/Fonts/arial.ttf'),
        Path('C:/Windows/Fonts/lucon.ttf'),
    ]
    for candidate in candidates:
        if candidate.is_file():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def ns_tick(vcd, ns):
    return round(ns * 1000 / vcd.tick_ps)


def scope_for(capture):
    return 'tb_dsd8' if capture.startswith('tb_dsd8_T') or capture == 'tb_dsd8_compare_loop' else capture


def draw_vcd_cut(capture, start_ns, end_ns, signal_names, title, output, source_dir=None):
    vcd = VCD((source_dir or WAVES) / (capture + '.vcd.gz'))
    width, row_height, top = 1700, 48, 132
    height = top + row_height * len(signal_names) + 52
    image = Image.new('RGB', (width, height), '#' + NAVY)
    draw = ImageDraw.Draw(image)
    title_font, label_font, small_font = font('regular', 31), font('mono', 20), font('regular', 17)
    draw.text((34, 20), title, fill='#' + WHITE, font=title_font)
    draw.text((34, 68), f'VCD-DERIVED  |  {capture}.vcd.gz  |  {start_ns:g}-{end_ns:g} ns',
              fill='#' + MUTED, font=small_font)
    left, right = 360, width - 36
    start, end = ns_tick(vcd, start_ns), ns_tick(vcd, end_ns)
    x_at = lambda t: left + (t - start) * (right - left) / (end - start)
    for i in range(6):
        x = left + (right-left) * i / 5
        draw.line((x, 111, x, height - 33), fill='#294153', width=1)
        draw.text((x - 28, 94), f'{start_ns + (end_ns-start_ns)*i/5:g}',
                  fill='#' + MUTED, font=small_font)
    scope = scope_for(capture) + '.'
    for index, name in enumerate(signal_names):
        full = scope + name
        bits = vcd.signals[full][1]
        times, values = vcd.events(full)
        first, last = bisect_right(times, start), bisect_right(times, end)
        changes = [(start, vcd.value(full, start)), *zip(times[first:last], values[first:last])]
        y = top + index * row_height + row_height // 2
        draw.text((34, y - 13), name.split('.')[-1], fill='#' + WHITE, font=label_font)
        for j, (tick, value) in enumerate(changes):
            x1 = max(left, x_at(tick))
            x2 = min(right, x_at(changes[j+1][0] if j+1 < len(changes) else end))
            if x2 <= x1:
                continue
            unknown = 'x' in value or 'z' in value
            stroke = '#' + (GOLD if unknown else TEAL)
            if bits == 1 and not unknown:
                yv = y + 9 if value == '0' else y - 9
                draw.line((x1, yv, x2, yv), fill=stroke, width=3)
                if j and changes[j-1][1] in ('0', '1') and value != changes[j-1][1]:
                    previous_y = y - 9 if changes[j-1][1] == '1' else y + 9
                    draw.line((x1, previous_y, x1, yv), fill=stroke, width=3)
            else:
                draw.rounded_rectangle((x1, y-15, x2, y+15), radius=5,
                                       fill='#' + PANEL, outline=stroke, width=2)
                label = value if unknown else f'{int(value, 2):0{math.ceil(bits/4)}X}'
                if x2 - x1 > 32:
                    draw.text(((x1+x2)/2, y), label, fill='#' + GOLD,
                              font=small_font, anchor='mm')
    image.save(output)
    return output


def draw_duty_sweep(output):
    capture = 'tb_pwm_duty_sweep'
    vcd = VCD(WAVES / (capture + '.vcd.gz'))
    width, panel_h, header = 1700, 190, 110
    height = header + panel_h * len(SWEEP_WINDOWS) + 30
    image = Image.new('RGB', (width, height), '#' + NAVY)
    draw = ImageDraw.Draw(image)
    title_font, label_font, small_font = font('regular', 31), font('mono', 21), font('regular', 17)
    draw.text((34, 19), 'Period 255, dead-time 0: measured PWM output pins',
              fill='#' + WHITE, font=title_font)
    draw.text((34, 68), 'VCD-DERIVED  |  tb_pwm_duty_sweep.vcd.gz  |  10 ns clock  |  one full period per row',
              fill='#' + MUTED, font=small_font)
    left, right = 345, width - 34
    for row, (duty, (start_ns, end_ns)) in enumerate(SWEEP_WINDOWS.items()):
        panel_top = header + row * panel_h
        draw.rounded_rectangle((24, panel_top, width-24, panel_top+panel_h-10),
                              radius=10, fill='#' + PANEL)
        draw.text((40, panel_top+23), f'D = {duty}', fill='#' + WHITE, font=label_font)
        draw.text((40, panel_top+58),
                  f'{duty*100/255:.1f}%  |  H={duty}  L={0 if duty == 0 else 255-duty}',
                  fill='#' + MUTED, font=small_font)
        start, end = ns_tick(vcd, start_ns), ns_tick(vcd, end_ns)
        x_at = lambda t: left + (t-start)*(right-left)/(end-start)
        for i in range(6):
            x = left + (right-left)*i/5
            draw.line((x, panel_top+13, x, panel_top+panel_h-24), fill='#294153', width=1)
        for signal_index, signal in enumerate(('pwm_a_high', 'pwm_a_low')):
            path = capture + '.' + signal
            y = panel_top + 62 + signal_index * 53
            draw.text((220, y-11), 'HIGH' if signal_index == 0 else 'LOW',
                      fill='#' + (TEAL if signal_index == 0 else GOLD), font=small_font)
            times, values = vcd.events(path)
            first, last = bisect_right(times, start), bisect_right(times, end)
            changes = [(start, vcd.value(path, start)), *zip(times[first:last], values[first:last])]
            for j, (tick, value) in enumerate(changes):
                x1 = max(left, x_at(tick))
                x2 = min(right, x_at(changes[j+1][0] if j+1 < len(changes) else end))
                if x2 <= x1:
                    continue
                yv = y + 8 if value == '0' else y - 8
                stroke = '#' + (TEAL if signal_index == 0 else GOLD)
                draw.line((x1, yv, x2, yv), fill=stroke, width=3)
                if j and changes[j-1][1] in ('0', '1') and value != changes[j-1][1]:
                    previous_y = y - 8 if changes[j-1][1] == '1' else y + 8
                    draw.line((x1, previous_y, x1, yv), fill=stroke, width=3)
    image.save(output)
    return output


def textbox(slide, x, y, w, h, text, size=18, fill=WHITE, bold=False,
            face=FONT, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(.05)
    frame.margin_right = Inches(.05)
    frame.margin_top = Inches(.02)
    frame.margin_bottom = Inches(.02)
    frame.vertical_anchor = valign
    p = frame.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.name = face
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color(fill)
    return shape


def card(slide, x, y, w, h, fill=PANEL, outline=None, radius=True):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    shape.line.color.rgb = color(outline or fill)
    return shape


def line(slide, x1, y1, x2, y2, stroke=TEAL, width=2):
    shape = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
                                       Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    shape.line.color.rgb = color(stroke)
    shape.line.width = Pt(width)
    return shape


def bullet_list(slide, bullets, x=.8, y=1.65, w=5.5, size=19, gap=.79):
    for i, item in enumerate(bullets):
        yy = y + i * gap
        textbox(slide, x, yy, .28, .36, '•', size=size+3, fill=TEAL, bold=True)
        textbox(slide, x+.34, yy, w-.34, gap-.06, item, size=size, fill=WHITE)


def add_picture(slide, path, x, y, w, h):
    path = Path(path)
    with Image.open(path) as image:
        aspect = image.width / image.height
    box_aspect = w / h
    if aspect > box_aspect:
        actual_w, actual_h = w, w / aspect
    else:
        actual_w, actual_h = h * aspect, h
    return slide.shapes.add_picture(str(path), Inches(x+(w-actual_w)/2),
                                    Inches(y+(h-actual_h)/2),
                                    width=Inches(actual_w), height=Inches(actual_h))


def add_header(slide, spec, number):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color(NAVY)
    card(slide, 0, 0, .13, 7.5, TEAL, TEAL, False)
    textbox(slide, .65, .25, 11.8, .25, spec['section'].upper(), 10, TEAL, True)
    textbox(slide, .65, .55, 12.0, .58, spec['title'], 28, WHITE, True)
    line(slide, .65, 1.25, 12.7, 1.25, '284255', 1)
    line(slide, .65, 7.05, 12.7, 7.05, '284255', 1)
    textbox(slide, .7, 7.12, 9.8, .2, spec.get('source', 'TrySync DSD-8 · Digital System Design'),
            8, MUTED)
    textbox(slide, 12.0, 7.1, .6, .22, f'{number:02}', 9, TEAL, True,
            align=PP_ALIGN.RIGHT)


def diagram_architecture(slide):
    items = [
        (7.0, 1.7, 2.15, .85, 'Instruction ROM\\n512 × 16', PANEL2),
        (9.55, 1.7, 2.4, .85, 'DSD-8 CPU\\n8-bit datapath', '1C4050'),
        (7.0, 3.15, 2.15, .85, 'Data RAM\\n256 × 8', PANEL2),
        (9.55, 3.15, 2.4, .85, 'Base I/O bus\\nswitches · LEDs', PANEL2),
        (7.0, 4.65, 2.15, .85, 'Timer/event\\n0x50–0x5F', PANEL2),
        (9.55, 4.65, 2.4, .85, 'PWM A/B\\n0x60–0x6A', '1B4B49'),
    ]
    for x, y, w, h, label, fill in items:
        card(slide, x, y, w, h, fill)
        textbox(slide, x+.08, y+.1, w-.16, h-.2, label, 15, WHITE, True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    line(slide, 9.15, 2.12, 9.55, 2.12, TEAL)
    line(slide, 10.75, 2.55, 10.75, 3.12, GOLD)
    line(slide, 10.75, 4.0, 10.75, 4.6, GOLD)
    line(slide, 9.15, 5.08, 9.5, 5.08, TEAL)
    textbox(slide, 7.05, 5.85, 5.0, .65,
            'The optional wrapper adds peripherals on existing IN/OUT ports. No new opcode or CPU interrupt input.',
            14, MUTED)


def diagram_datapath(slide):
    boxes = [
        (6.85, 1.7, 1.45, .68, 'PC', '9-bit'),
        (8.65, 1.7, 1.65, .68, 'ROM', '16-bit word'),
        (10.65, 1.7, 1.65, .68, 'IR + Decode', 'fields'),
        (8.15, 3.05, 1.8, .75, 'Register File', '2 read / 1 write'),
        (10.4, 3.05, 1.65, .75, 'ALU', '8-bit + ZNCV'),
        (8.95, 4.55, 1.8, .75, 'Writeback', 'ALU / RAM / I/O'),
        (6.75, 4.55, 1.75, .75, 'Data RAM', '256 × 8'),
    ]
    for x, y, w, h, title, sub in boxes:
        card(slide, x, y, w, h)
        textbox(slide, x+.05, y+.1, w-.1, .25, title, 13, WHITE, True,
                align=PP_ALIGN.CENTER)
        textbox(slide, x+.05, y+.39, w-.1, .2, sub, 9, MUTED, False,
                align=PP_ALIGN.CENTER)
    line(slide, 8.3, 2.04, 8.65, 2.04)
    line(slide, 10.3, 2.04, 10.65, 2.04)
    line(slide, 11.45, 2.42, 11.2, 3.0)
    line(slide, 9.95, 3.42, 10.4, 3.42)
    line(slide, 10.85, 3.83, 10.0, 4.5)
    line(slide, 8.5, 4.9, 8.9, 4.9)
    line(slide, 9.85, 5.3, 9.0, 3.85, GOLD)
    card(slide, 6.75, 5.75, 5.3, .48, '213343')
    textbox(slide, 6.9, 5.86, 5.0, .25,
            'FSM drives enables, mux selects, PC loads and I/O requests.',
            12, MUTED, False, align=PP_ALIGN.CENTER)


def diagram_fsm(slide):
    labels = [('FETCH', 6.85), ('EXECUTE', 8.75), ('WRITEBACK', 10.85)]
    for text, x in labels:
        card(slide, x, 2.1, 1.65, .8, PANEL2 if text != 'WRITEBACK' else '1B4B49')
        textbox(slide, x+.05, 2.33, 1.55, .28, text, 14, WHITE, True,
                align=PP_ALIGN.CENTER)
    line(slide, 8.5, 2.5, 8.72, 2.5)
    line(slide, 10.4, 2.5, 10.82, 2.5)
    card(slide, 8.75, 3.65, 2.0, .75, '493B22')
    textbox(slide, 8.85, 3.86, 1.8, .3, 'IO_WAIT', 14, GOLD, True,
            align=PP_ALIGN.CENTER)
    line(slide, 9.55, 2.92, 9.55, 3.62, GOLD)
    textbox(slide, 6.9, 4.85, 5.6, .55,
            'Ready returns the request to WRITEBACK. Without a stall, execution is FETCH → EXECUTE → WRITEBACK.',
            14, MUTED)
    textbox(slide, 6.9, 5.6, 5.5, .45,
            'HLT retires once and holds the PC until reset.',
            14, TEAL, True)


def diagram_pwm(slide):
    positions = [
        (6.85, 1.78, 1.8, .78, 'CPU I/O', 'OUT / IN'),
        (9.05, 1.78, 1.8, .78, 'Registers', '60–6A'),
        (7.2, 3.35, 1.8, .86, 'Channel A', 'phase + compare'),
        (10.05, 3.35, 1.8, .86, 'Channel B', 'phase + compare'),
        (7.2, 5.12, 1.8, .7, 'A high / low', 'complementary'),
        (10.05, 5.12, 1.8, .7, 'B high / low', 'complementary'),
    ]
    for x, y, w, h, title, sub in positions:
        card(slide, x, y, w, h, '1B4B49' if 'Channel' in title else PANEL2)
        textbox(slide, x+.05, y+.1, w-.1, .25, title, 13, WHITE, True,
                align=PP_ALIGN.CENTER)
        textbox(slide, x+.05, y+.42, w-.1, .2, sub, 10, MUTED,
                align=PP_ALIGN.CENTER)
    line(slide, 8.65, 2.17, 9.02, 2.17)
    line(slide, 9.9, 2.57, 8.1, 3.32)
    line(slide, 9.9, 2.57, 10.9, 3.32)
    line(slide, 8.1, 4.22, 8.1, 5.08)
    line(slide, 10.9, 4.22, 10.9, 5.08)
    textbox(slide, 8.65, 4.52, 2.0, .4, 'shared clk / reset', 10, MUTED,
            align=PP_ALIGN.CENTER)
    textbox(slide, 6.85, 6.05, 5.4, .48,
            'RTL logic outputs only; no inverter, load or voltage measurement.',
            12, GOLD, True, align=PP_ALIGN.CENTER)


def add_bars(slide, profiles):
    max_value = max(r['execution'] for r in profiles)
    for i, row in enumerate(profiles):
        y = 1.75 + i*.72
        textbox(slide, 6.8, y, 2.1, .25, row['program'], 12, WHITE, True)
        x, w = 9.0, 2.45
        card(slide, x, y+.03, w, .22, '243B4A', radius=False)
        fill_width = w * row['cpi'] / 3.6
        card(slide, x, y+.03, fill_width, .22, TEAL if row['stalls'] == 0 else GOLD,
             radius=False)
        textbox(slide, 11.65, y-.02, .7, .3, f"{row['cpi']:.2f}", 12, WHITE, True)
        textbox(slide, 12.25, y-.02, .55, .3, f"{row['stalls']} st", 9, MUTED)
    textbox(slide, 6.85, 6.25, 5.7, .45,
            'The bars show CPI (not total runtime); amber marks a workload with I/O stalls.',
            12, MUTED)


SLIDES = [
    dict(section='Final viva · Digital System Design',
         title='TriSync DSD-8 Processor',
         simple='A small processor, shown through real simulation evidence.',
         notes='Introduce the Sukkur IBA University team in order: Abdul Wasia (Department of Computer Systems Engineering, Group Leader), Farooq Ahmed (Department of Computer Systems Engineering), and Muhammad Zuhaib (Department of Electrical Engineering). Explain that the results come from digital simulation. The group leader confirmed signed-out YouTube playback; independent technical-content review remains pending.',
         source='Team members named in README.md; video status in docs/VIDEO.md; measured evidence in docs/evidence/'),
    dict(section='01 · Roadmap', title='What we will demonstrate',
         bullets=['The specified CPU and its instruction path',
                   'Real LDI, ADD and compare/branch waveforms',
                   'CPU-programmed dual PWM and software-polled timer',
                   'Verification, measured CPI and honest boundaries'],
         simple='We will follow the processor from its design rules to measured outputs.',
         notes='Preview the flow. Emphasize that the examples are tied to the checked-in assembly, HEX, VCD and test results, not just block diagrams.',
         source='docs/index.html · docs/execution.html · docs/results.html'),
    dict(section='02 · Motivation', title='Why build a small processor?',
         bullets=['Make instruction execution visible, not abstract',
                   'Separate instruction, data and port address spaces',
                   'Verify both individual modules and whole programs',
                   'Add a useful peripheral without changing the ISA'],
         callouts=['One instruction word = 16 bits', 'One data byte = 8 bits',
                   'One shared clock edge is the commit boundary'],
         simple='A small CPU lets us explain every signal and every result.',
         notes='Describe the course goal as understanding the contracts between PC, instruction memory, decoder, datapath and I/O. The add-on demonstrates that existing IN/OUT instructions can control a new peripheral.',
         source='DSD-8 specification · docs/IMPLEMENTATION_AUDIT.md'),
    dict(section='03 · Requirements', title='Baseline specification and project scope',
         bullets=['8-bit data path; 16-bit instructions; 16 opcode values',
                   '9-bit word PC → 512 × 16 instruction ROM',
                   'Eight 8-bit registers; separate 256 × 8 data RAM',
                   'The course bus and retirement trace are the compatibility boundary'],
         callouts=['Baseline CPU', 'Polled timer/event add-on', 'Two-channel PWM add-on'],
         simple='The core stays compatible with its fixed instruction and bus rules.',
         notes='Point out that the add-ons are optional at the system boundary. The baseline interface and instruction encoding remain unchanged; this is not a claim that every optional item in the professor’s specification is implemented.',
         source='DSD8-Processor-Project-Specification.pdf §§2–8'),
    dict(section='04 · Team record', title='Group-leader-confirmed contributions',
         bullets=['Abdul Wasia — coordination, integration, PWM, verification and publication',
                   'Farooq Ahmed — PWM and timer analysis, waveforms and duty calculations',
                   'Muhammad Zuhaib — baseline architecture, datapath, ALU and control FSM analysis'],
         callouts=['Instructor credit: baseline CPU architecture',
                   'Individual signatures remain pending'],
         simple='These contribution summaries reflect group-leader confirmation.',
         notes='Use the contribution and reflection summaries in docs/TEAM.md. Distinguish them from individual signatures and from exclusive authorship. Speaking order is separate from project ownership.',
         source='docs/TEAM.md · docs/index.html#team'),
    dict(section='05 · Milestones', title='Dated repository milestones, not invented durations',
         bullets=['Oct 20 — starter interfaces and public samples',
                   'Oct 27 — core, conformance artifacts and timer/event add-on',
                   'Nov 3 / Nov 19 — test runner and case accounting',
                   'Dec 1 — PWM, evidence audit and presentation preparation'],
         callouts=['Dates come from Git author dates',
                   'No original calendar schedule or time log was found',
                   'Supplied video link awaits access/content review; member sign-off pending'],
         simple='The timeline shows when work was committed, not how long it took.',
         notes='Explain that the Gantt-style timeline is a verified commit chronology. The course schedule uses relative W11–W16 milestones; without an original team plan, no date compliance or individual durations are claimed.',
         source='docs/TEAM.md · docs/index.html#team'),
    dict(section='06 · Tools', title='Tools chosen for reproducible RTL evidence',
         bullets=['Icarus Verilog + vvp — compile and execute the Verilog benches',
                   'Python — assembler, reference model, regression and VCD evidence pipeline',
                   'GTKWave — inspect original VCD captures and signal timing',
                   'Git/GitHub — review source changes and preserve traceable results'],
          callouts=['Seven generic Yosys targets; no FPGA timing closure',
                   'No extra Python package is needed for the RTL regression'],
         simple='Each tool has a specific job in the verification workflow.',
         notes='Explain that Icarus provides simulation and syntax/elaboration checking; it does not prove synthesis or FPGA timing. Python compares all retirement fields. GTKWave screenshots are genuine captures, while the SVGs are generated directly from VCD values.',
         source='README.md · docs/VIDEO.md · .github/workflows/regression.yml'),
    dict(section='07 · Architecture', title='One CPU, two optional peripheral extensions',
         kind='architecture',
         bullets=['Harvard instruction and data memories',
                   'Port I/O remains separate from LD/ST data memory',
                   'Timer uses 0x50–0x5F; PWM uses 0x60–0x6A',
                   'The CPU has no interrupt input or automatic vector entry'],
         simple='The add-ons attach to existing port I/O in a separate wrapper.',
         notes='Walk from the ROM to the CPU, then explain that data RAM is inside the core. The extended wrapper selects base I/O, timer/event or PWM read data by port range. It does not inject an interrupt into the CPU.',
         source='rtl/dsd8_top.v · rtl/dsd8_interrupt_top.v'),
    dict(section='08 · Datapath and control', title='Where values move and where state changes',
         kind='datapath',
         bullets=['PC selects a word from ROM; IR holds the fetched instruction',
                   'The register file supplies two operands to the ALU',
                   'Writeback selects ALU, RAM, immediate or sampled I/O data',
                   'The FSM controls enables, muxes and branch loads'],
         simple='The datapath computes; the controller decides when values commit.',
         notes='Describe combinational paths separately from clocked state. The register file, flags, PC and RAM update at clock edges. HLT holds the PC; the retirement interface records committed effects.',
         source='rtl/dsd8_cpu.v · docs/assets/datapath.svg · docs/assets/fsm.svg'),
    dict(section='09 · ISA', title='Instruction encoding: fields have fixed jobs',
         bullets=['R: opcode[15:12], rd[11:9], rs1[8:6], rs2[5:3], reserved[2:0]',
                   'I: opcode, destination, reserved bit, immediate[7:0]',
                   'J: opcode, condition[11:9], absolute address[8:0]',
                   'P: opcode, register, direction, port[7:0]'],
         code='ADD R3,R1,R2  →  4650\nLDI R1,5       →  1205\nBEQ 0x00A      →  D00A',
         simple='The assembler turns readable instructions into fixed 16-bit words.',
         notes='Show the R-format field boundaries and explain that reserved fields are emitted as zero. HEX values are from the actual walkthrough listing. CMP updates flags only; it does not write a register.',
         source='docs/execution.html · docs/evidence/walkthrough.lst'),
    dict(section='10 · Instruction timing', title='FETCH → EXECUTE → WRITEBACK',
         kind='fsm',
         bullets=['FETCH captures the instruction and its address',
                   'EXECUTE performs the selected operation or issues I/O',
                   'WRITEBACK commits register, flag, memory and PC effects',
                   'IO_WAIT repeats only while a requested transfer is not ready'],
         simple='A normal instruction uses three active rising edges; I/O may stall.',
         notes='Be precise with terms. A clock cycle is an active edge interval; an instruction is the work that retires once. A normal instruction touches FETCH, EXECUTE and WRITEBACK edges. CPI is total active edges divided by retired instructions; stalls add edges for waiting I/O.',
         source='rtl/control_unit.v · docs/assets/fsm.svg · docs/results.html#performance'),
    dict(section='11 · CPU demonstration', title='LDI R1,5 · immediate to register',
         kind='wave',
         image='ldi',
         bullets=['PC 001 fetches HEX 1205',
                   'Decoder selects destination R1 and immediate 05',
                   'The 85 ns retiring edge writes R1 = 05',
                   'Three active edges belong to this normal instruction'],
         code='001: 1205  LDI R1,5\nrf_we = 1\nrf_addr = 1\nrf_data = 05',
         simple='R1 changes to 5 at the writeback/retire edge.',
         notes='Point at PC, IR, FSM state, write enable, write address and data in the VCD-derived plot. The fetch sample is at 65 ns and the write commits at the 85 ns edge; those displayed times alone are not a cycle count. Include the fetch, execute and commit edges.',
         source='docs/assets/waveforms/ldi.svg · docs/assets/waveforms/tb_dsd8_top.vcd.gz · docs/evidence/execution.json'),
    dict(section='12 · CPU demonstration', title='ADD R3,R1,R2 · operands to writeback',
         kind='wave',
         image='add',
         bullets=['PC 003 fetches HEX 4650',
                   'R1 = 05; R2 = 03; ALU result = 08',
                   'R3 changes only on the 145 ns retiring edge',
                   'ZNCV = 0000 for this result'],
         code='001: 1205  LDI R1,5\n002: 1403  LDI R2,3\n003: 4650  ADD R3,R1,R2',
         simple='The actual ALU result is 8, written into R3 at commit.',
         notes='Trace the two register-file reads into the ALU and then the writeback data to R3. At 125 ns the instruction is fetched, at 135 ns the FSM is in WRITEBACK setup, and at 145 ns the edge commits R3=08. The trace matches the course model.',
         source='docs/assets/waveforms/add.svg · docs/assets/waveforms/tb_dsd8_top.vcd.gz · docs/execution.html'),
    dict(section='13 · Branch and loop', title='CMP + BNE loop · verified count-down',
         kind='wave',
         image='branch_loop',
         bullets=['SUB decrements R1; CMP compares it with reset-zero R0',
                   'BNE returns to PC 003 while Z = 0',
                   'The loop retires 16 instructions, including two taken branches',
                   'Final state: R1 = 00, R2 = 03; RTL trace matches reference'],
         code='003: 4498  ADD R2,R2,R3\n004: 5258  SUB R1,R1,R3\n005: B040  CMP R1,R0\n006: D203  BNE LOOP',
         simple='The loop exits after adding three ones and reaching zero.',
         notes='Explain that the test program is a supplementary demonstration, not one of the forty baseline cases. The assembled eight-word program retires sixteen instructions because the loop repeats. The BNE branch is taken twice; the final CMP sets Z, the last BNE falls through, and the course model and RTL traces match.',
         source='sim/compare_loop.asm · sim/compare_loop.hex · docs/evidence/compare_loop.trace · docs/assets/waveforms/branch_loop.svg'),
    dict(section='14 · Datapath details', title='Register file, ALU and flags',
         bullets=['Eight 8-bit registers; two combinational reads and one synchronous write',
                   'ADD/SUB/logic/shift operations return one 8-bit result',
                   'Z, N, C and V are updated by arithmetic, logic and compare operations',
                   'CMP discards the byte result and changes flags only'],
         callouts=['SUB/CMP: C=1 means no unsigned borrow',
                   'CMP R1,R0 → Z=1 when R1 is zero',
                   'Branches test selected flag predicates'],
         simple='The flags connect ALU results to later conditional branches.',
         notes='Use the T26 compare loop to connect Z to BNE, and contrast with the walkthrough CMP/BEQ. Remind the examiner that MOV and NOT are assembler conveniences rather than ISA opcodes.',
         source='rtl/alu.v · rtl/flags_reg.v · docs/assets/waveforms/flags.svg'),
    dict(section='15 · Standard I/O', title='Real UART echo, timer and hexadecimal display',
          kind='wave', image='uart-current',
          bullets=['UART 20/21/22: TX busy, RX read-to-clear, status polling',
                    'Actual RX stimulus H, i, !; independent TX decode verifies Hi!',
                    'Standard timer 30/31 is separate from optional 50–5F',
                    'Hex display 10/11; all glyphs, masks and echo waits tested'],
          simple='Complete synthesizable standard I/O is checked beyond the CPU trace.',
          notes='Use dsd8_uart_top for real serial pins; the frozen original top has no UART pins and holds RX idle. The displayed view is a fresh RTL capture, not the historical GTKWave transfer image. Show RX-valid polling at22, read21 clearing valid, captured input and OUT20 starting TX. The independent bench decodes Hi! and verifies unchanged RAM and I/O flags. The standard byte counter and hexadecimal scanner are implemented in io_bus; optional events/PWM retain their own disjoint ports. The current echo waits before acknowledgment,0–7edges,without blocking other ports.',
          source='docs/STANDARD_IO.md · docs/evidence/spec/uart-echo.svg · tb/tb_uart_echo.v'),
    dict(section='16 · PWM contribution', title='PWM goals and honest scope',
         bullets=['Two independently programmed complementary channels',
                   '16-bit period and duty; 8-bit dead-time per channel',
                   'Memory-mapped through existing I/O ports, no new opcode',
                   'Verified as digital RTL output signals only'],
         callouts=['Not a power stage', 'No analog voltage was measured',
                   'No FPGA board or pin constraint is verified'],
         simple='PWM adds independently controlled digital outputs to the processor system.',
         notes='State exactly what is implemented and measured: digital waveforms, register readback, dead-time and reset behavior. Do not claim motor control, inverter safety, voltage, PCB or board validation.',
         source='rtl/pwm_controller.v · docs/evidence/pwm.json'),
    dict(section='17 · PWM architecture', title='Two independent phase engines',
         kind='pwm',
         bullets=['CPU writes the register bank through ports 0x60–0x6A',
                   'Each channel has its own phase and dead-time counters',
                   'Comparator requests high when phase_count < duty',
                   'The registered output logic inserts both-off transition windows'],
         code='desired_high = duty != 0 &&\n    (duty >= period || phase_count < duty);',
         simple='Each output pair uses its own phase and complementary-output logic.',
         notes='Describe the shared clock and separate channel state. The phase visits zero through period minus one. The comparator requests a side; the registered dead-time state machine ensures the two outputs are not high together.',
         source='rtl/pwm_controller.v · rtl/dsd8_interrupt_top.v'),
    dict(section='18 · PWM configuration', title='CPU programming and register map',
         bullets=['0x60: enable A bit 0, B bit 1',
                   'A: period 61/62, duty 63/64, dead-time 65',
                   'B: period 66/67, duty 68/69, dead-time 6A',
                   'Writes are byte-wise; configure with channel disabled'],
         code='LDI R0,16\nOUT 0x61,R0   ; period A low\n...\nLDI R6,3\nOUT 0x60,R6   ; enable A+B\nIN R4,0x61    ; read back',
         simple='The CPU configures PWM using ordinary LDI, OUT and IN instructions.',
         notes='Use the register map and then point to the real CPU integration capture. The CPU writes the enable register, continues retiring instructions and reads back the period bytes; the phase engines operate independently of instruction execution.',
         source='rtl/pwm_controller.v · docs/assets/waveforms/configure.svg · docs/evidence/smoke-io.tsv'),
    dict(section='19 · PWM measurement', title='Period 255 · measured duty sweep',
         kind='wave',
         image='pwm-duty-sweep',
         bullets=['Period = 255 clocks; dead-time = 0',
                   'D=0: both outputs off; high=0',
                   'D=64/128/191: 64/128/191 high clocks per period',
                   'D=255: 255 high clocks; one complete 100% digital high'],
         simple='Duty values were simulated and counted over full periods.',
         notes='Read the five VCD-derived rows. For D=64, the measured high/low counts are 64/191; D=128 gives 128/127; D=191 gives 191/64. At D=0 this RTL holds both outputs low. These are logic-level counts, not measured analog voltage.',
         source='docs/assets/waveforms/pwm-duty-*.svg · docs/evidence/pwm-duty-sweep.json'),
    dict(section='20 · PWM safety behavior', title='Complementary outputs and dead-time',
         kind='image',
         image='pwm-gtkw.png',
         bullets=['Each A/B channel has a separate period and duty',
                   'Dead-time T inserts T clocks with both outputs low at each switch',
                   'The bench checks non-overlap, reset, enable/disable and long dead-time',
                   'A long T can suppress a short pulse'],
         simple='The two outputs are not simple Boolean inverses during dead-time.',
         notes='Point at the B-channel blanking counter and both-off interval. The unit demo measures B as period 12, duty 5, dead-time 2: 3 high, 5 low and 4 both-off clocks. Never claim physical switching-device safety from this digital simulation.',
         source='docs/assets/waveforms/pwm-gtkw.png · docs/evidence/pwm.json · tb/tb_pwm_controller.v'),
    dict(section='21 · CPU integration', title='PWM keeps running while the CPU continues',
         kind='wave',
         image='concurrent',
         bullets=['OUT 0x60 enables the channels after register programming',
                    '1665–2175 ns: 52 edges, 17 retirements, zero PWM writes',
                    'A repeats every 160 ns; B every 240 ns while CPU polls Timer A',
                    'Measured blank gaps: A one clock; B two clocks; no overlap'],
         simple='The peripheral produces pulses independently of the instruction sequence.',
         notes='This is one integrated RTL capture showing CPU retirement, status reads, timer count and both PWM engines together. The displayed cut is 1500–2020 ns; the full measured interval is 1665–2175 ns. Seventeen instructions retire during 52 active edges, with no writes to PWM configuration. A high rises at 1755, 1915 and 2075 ns; B at 1845 and 2085 ns. The parser verifies phase advance every edge, the actual periods, one/two-clock both-off gaps and no recorded output overlap after reset. Polling is software execution, not a hardware ISR.',
         source='docs/assets/waveforms/concurrent-pwm.svg · docs/evidence/clock-level.json · docs/CLOCK_LEVEL_ENGINEERING.md'),
    dict(section='22 · Timer/event add-on', title='Software polling, not automatic interrupts',
         kind='image',
         image='timers-gtkw.png',
         bullets=['Two 16-bit timer/event blocks are exposed on 0x50–0x5F',
                   'CPU reads status at 0x58, writes one-to-clear at 0x59',
                   'Smoke program polls, reports LEDs=A5 and clears the flag',
                   'No CPU IRQ input, ISR entry or vector dispatch exists'],
         simple='A status flag is polled by software; the CPU is never preempted.',
         notes='Correct the common misunderstanding: the project add-on is a timer/event peripheral with software polling, not a hardware interrupt controller that automatically enters an ISR. Its vector field is storage only.',
         source='rtl/interrupt_controller.v · docs/assets/waveforms/poll.svg · docs/IMPLEMENTATION_AUDIT.md'),
    dict(section='23 · Verification strategy', title='Small tests, whole-program traces, evidence',
         kind='verification',
         bullets=['Self-checking unit benches cover modules and boundaries',
                   'Forty baseline images are compared retirement-by-retirement',
                   'Two sample pipelines pass but duplicate T36/T37',
                   'VCD values are re-counted and checked against evidence records'],
         simple='The verification flow checks both components and complete programs.',
         notes='Explain that the reported unit total and baseline total are distinct. The sample pipelines are not counted as unique cases. Report links, source hashes and measured edge data are validated by the report checker.',
         source='scripts/run_all.py · scripts/build_evidence.py · scripts/validate_report.py'),
    dict(section='24 · Results', title='62 local baseline cases passed',
         kind='results',
          bullets=['22 self-checking benches + 40 repository golden traces = 62',
                   'Two additional sample pipelines passed, but duplicate T36/T37',
                   'Zero failed or blocked; Icarus syntax/elaboration PASS',
                    'Separately: public HAQ flags bench PASS, 3000 random cycles'],
           simple='Sixty-two baseline cases pass; public contracts and peer stimulus are separate.',
           notes='Twenty-two benches plus forty unchanged legacy traces produce62local baseline PASS. Forty public C01–C40 contract executions pass their bounded checks and strengthen missing coverage; they overlap legacy cases and are not added as40independent cases. C26 self-loop escape remains an interpretation caveat; private stimulus remains unavailable. Two samples duplicate T36/T37. The unchanged public HAQ flags bench also passes five directed plus3000random cycles; this is not signed reciprocal review or a private grade.',
           source='docs/evidence/spec/current.json · docs/CONFORMANCE_REPORT.md · docs/CROSS_TEAM.md'),
    dict(section='25 · Performance', title='CPI is measured, not guessed',
         kind='performance',
         bullets=['CPI = active rising edges / retired instructions',
                   'Reset and post-HLT drain are excluded; I/O wait edges are measured',
                   'Five baseline profiles compare with the course model',
                   'The extended smoke is measured against its integration scoreboard'],
         simple='Programs with stalls or different instruction mixes have different CPI.',
          notes='Multiply is153/51=3.00CPI. Corrected pre-ack echo T34 is15/4=3.750 with3stalls; walkthrough45/14=3.214286 with3stalls. Six profiles are freshly recounted; the older47/14 and14/4figures are historical. Reset and drain are excluded,retiringHLT included. Current values come from source-hashed VCDs.',
          source='docs/evidence/spec/current.json · docs/compliance.html#performance'),
    dict(section='26 · Engineering lessons', title='Bugs found because edges were measured',
         kind='bugs',
         bullets=['IN accepted A6 but WB wrote DE: capture data on rd && ready',
                   'Idle base bus acknowledged without a request: qualify ready',
                   'Random opcode bins summed to 6,718, not 12,000',
                   'Bounded stimulus and accounting assertions make omissions fail'],
         simple='A passing-looking output can hide a timing or measurement bug.',
         notes='Explain each before/after result from the bug ledger. The input bug required a volatile responder that changed data after acceptance. The coverage bug was not a DUT failure; it was invalid stimulus accounting, corrected by bounded random generation and a sum assertion.',
         source='docs/BUG_HISTORY.md · docs/assets/waveforms/response.svg'),
    dict(section='27 · Limits and conclusion', title='What is proven—and what remains open',
         bullets=['Verified here: RTL simulation for included tests and measured examples',
                    'Open: private grader, partner system test / signed review, formal proof',
                    'Generic synthesis complete; FPGA mapping/timing/PCB remain open',
                    'Signed-out YouTube playback confirmed by group leader; content review pending'],
           callouts=['Engineering PDF: 41 pages',
                   'Timer software-polls; it does not vector the CPU',
                   'Digital PWM only; no analog output claim'],
         simple='We can defend the simulation evidence, not claim unperformed hardware work.',
           notes='Seven generic Yosys targets and 46 netlist executions passed, including serial Hi!. The engineering report is 41 pages; the design and verification PDFs are 8 and 5 pages. The optional Basys 3 LED wrapper passed RTL simulation. See docs/ARTIX7_FPGA.md for the Vivado and JTAG steps, which have not been run. The group leader confirmed signed-out YouTube playback. Independent video content review, member signatures, reciprocal review and the individual ten-minute no-notes defence remain open. RAM reset, serial pins, self-loop escape and private grading remain qualified.',
          source='docs/IMPLEMENTATION_AUDIT.md · docs/FINAL_SUBMISSION_CHECKLIST.md · docs/SYNTHESIS.md'),
    dict(section='Backup A · Trace', title='Walkthrough HEX at the important edges',
         kind='backup-table',
         bullets=['LDI R1,5 commits 05 at 85 ns',
                   'ADD R3,R1,R2 commits 08 at 145 ns',
                   'CMP R5,R1 sets Z; BEQ at PC 008 loads PC 00A',
                   'The walkthrough later stalls on port 0x40'],
          simple='This backup retains the historical 3-Dec walkthrough timing; current echo differs.',
         notes='Use this slide if an examiner asks for exact instruction words, flags or times. The fetch/retire times are listed in docs/evidence/execution.json; the full instruction-by-instruction ledger is docs/execution.html.',
         source='docs/evidence/execution.json · docs/evidence/walkthrough.trace'),
    dict(section='Backup B · PWM data', title='Measured PWM cases and edge behavior',
         kind='backup-sweep',
         bullets=['D=0 turns both pins off in this RTL',
                   'For 0 < D < P, dead-time subtracts from active pin widths',
                   'D≥P requests continuous high after startup behavior',
                   'A long dead-time may suppress a pulse'],
         simple='Programmed duty and measured pin-high time differ when dead-time is enabled.',
         notes='Use the exact measured table. The period-255 sweep has zero dead-time, so nonzero duty counts match the high pin counts. Other experiments show dead-time reduces active high and low durations. No analog voltage measurement exists.',
         source='docs/evidence/pwm-duty-sweep.json · docs/evidence/pwm.json'),
    dict(section='Backup C · Generic synthesis', title='Real netlists and measured generic resources',
          bullets=[],
           callouts=['Seven tops: zero inferred latch cells',
                     '40 CPU traces + six netlist benches PASS',
                    'Generic bit cells, not FPGA LUTs or timing closure'],
          simple='Synthesis builds a real generic circuit, and netlist simulation checks its behavior.',
          notes='These measured counts come from Yosys 0.71 synth -noabc and are inserted directly from the checked source-hashed manifest. Count module instances, including both PWM engines. Generic RAM mapping contributes 2048 FF bits to the CPU. The image-bound full system passes in 225 active clocks with LED A5. The first synthesis attempt failed on fopen; a first correction loaded zeros and failed at 300 clocks. Separate synthesis-only padded-image loading fixes both issues. Retained logs show the failures and the passing netlist. No vendor mapping, place/route, SDF, physical frequency or timing closure is claimed. Reproduce with python scripts/run_synthesis.py --yosys yowasp-yosys; verify archived evidence with --check.',
          source='docs/SYNTHESIS.md · docs/evidence/synthesis/summary.json · scripts/run_synthesis.py'),
]


def draw_slide_diagram(slide, kind):
    if kind == 'architecture':
        diagram_architecture(slide)
    elif kind == 'datapath':
        diagram_datapath(slide)
    elif kind == 'fsm':
        diagram_fsm(slide)
    elif kind == 'pwm':
        diagram_pwm(slide)


def side_callouts(slide, spec):
    items = spec.get('callouts', [])
    for i, text in enumerate(items[:3]):
        x = 6.9 + (i % 2) * 2.85
        y = 2.0 + (i // 2) * 1.35
        card(slide, x, y, 2.55, 1.0, PANEL2 if i % 2 == 0 else '1B4B49')
        textbox(slide, x+.15, y+.18, 2.25, .66, text, 13, WHITE, True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)


def draw_bars(slide):
    profiles = json.loads((DOCS/'evidence/spec/current.json').read_text(encoding='utf-8'))['performance']
    add_bars(slide, profiles)


def draw_result_badges(slide):
    badges = [('62', 'baseline cases'), ('22', 'self-checking benches'),
              ('40', 'baseline traces'), ('2', 'duplicate pipelines')]
    for i, (value, label) in enumerate(badges):
        x = 6.85 + (i % 2) * 2.95
        y = 1.85 + (i // 2) * 1.55
        card(slide, x, y, 2.55, 1.2, '1B4B49' if i == 0 else PANEL2)
        textbox(slide, x+.12, y+.12, 2.3, .48, value, 30, TEAL if i == 0 else WHITE,
                True, align=PP_ALIGN.CENTER)
        textbox(slide, x+.12, y+.68, 2.3, .3, label, 12, MUTED, False,
                align=PP_ALIGN.CENTER)
    textbox(slide, 6.95, 5.45, 5.0, .45,
            '62 baseline PASS; public contracts counted separately.',
            14, TEAL, True)


def draw_bug_cards(slide):
    issues = [
        ('Volatile IN', 'Capture on rd && ready; avoid sampling the later idle bus.', TEAL),
        ('Idle ready', 'Qualify acknowledge by an active request.', GOLD),
        ('Coverage bins', 'Use bounded random values and assert all trials were counted.', RED),
    ]
    for i, (title, body, accent) in enumerate(issues):
        x = .9 + i * 4.08
        card(slide, x, 2.0, 3.6, 2.55)
        textbox(slide, x+.2, 2.25, 3.2, .4, title, 19, accent, True)
        textbox(slide, x+.2, 2.9, 3.2, 1.3, body, 15, WHITE)
    textbox(slide, 1.0, 5.15, 11.0, .65,
            'Evidence: before/after tests and failure observations are recorded in docs/BUG_HISTORY.md.',
            15, MUTED)


def draw_verification_flow(slide):
    labels = [
        ('1', 'Directed benches', 'module contracts'),
        ('2', '40 baseline images', 'course trace compare'),
        ('3', 'VCD recount', 'edges and outputs'),
        ('4', 'Report validator', 'links + provenance'),
    ]
    for i, (number, title, detail) in enumerate(labels):
        x = 6.8 + i * 1.42
        card(slide, x, 2.2, 1.25, 1.6, PANEL2 if i != 2 else '1B4B49')
        textbox(slide, x+.08, 2.38, 1.1, .35, number, 20, TEAL, True,
                align=PP_ALIGN.CENTER)
        textbox(slide, x+.08, 2.86, 1.1, .48, title, 11, WHITE, True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        textbox(slide, x+.08, 3.42, 1.1, .24, detail, 8, MUTED,
                align=PP_ALIGN.CENTER)
        if i < len(labels)-1:
            line(slide, x+1.25, 3.0, x+1.39, 3.0, TEAL, 1.5)
    textbox(slide, 6.85, 4.55, 5.7, .8,
            'Regression cases, unique program traces, supplementary pipelines and evidence artifacts are reported as separate counts.',
            14, MUTED)


def draw_cover(slide):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color(NAVY)
    card(slide, 0, 0, .18, 7.5, TEAL, TEAL, False)
    card(slide, 8.3, .8, 4.2, 5.8, PANEL)
    textbox(slide, .85, 1.0, 6.9, .35, 'DIGITAL SYSTEM DESIGN · FINAL VIVA', 13, TEAL, True)
    textbox(slide, .85, 1.7, 7.2, 1.5, 'TriSync\nDSD-8 Processor', 34, WHITE, True)
    textbox(slide, .9, 3.65, 6.7, .7,
            'RTL execution, dual PWM and reproducible verification',
            20, MUTED)
    textbox(slide, .9, 4.45, 7.15, .25, 'Sukkur IBA University', 14, TEAL, True)
    for i, member in enumerate((
        'Abdul Wasia — Department of Computer Systems Engineering — Group Leader',
        'Farooq Ahmed — Department of Computer Systems Engineering',
        'Muhammad Zuhaib — Department of Electrical Engineering',
    )):
        textbox(slide, .9, 4.9 + i*.39, 7.15, .35, member, 12, WHITE, True)
    textbox(slide, .9, 6.25, 6.9, .25,
            'Simulation evidence only · no FPGA board claim',
            11, GOLD, True)
    textbox(slide, 8.75, 1.25, 3.2, .35, 'ONE REAL EXECUTION', 12, GOLD, True)
    textbox(slide, 8.75, 1.9, 3.2, .7, '1205', 34, TEAL, True, face=MONO)
    textbox(slide, 8.75, 2.75, 3.2, .4, 'LDI R1, 5', 19, WHITE, True)
    line(slide, 8.8, 3.45, 11.9, 3.45, '36586B', 1)
    textbox(slide, 8.75, 3.8, 3.25, .4, 'R1 = 05 at commit', 17, WHITE)
    textbox(slide, 8.75, 4.45, 3.2, .35, 'REAL VCD · EXACT HEX · PASS LOG', 10, MUTED, True)
    textbox(slide, 8.75, 5.5, 3.1, .55, '28 main slides\n+ 3 backup slides', 15, WHITE, True)
    demo = textbox(slide, .9, 6.65, 6.9, .35,
                   'Team-provided demo: youtu.be/VkzEDX9iVrg (review pending)',
                   11, TEAL, True)
    demo.text_frame.paragraphs[0].runs[0].hyperlink.address = 'https://youtu.be/VkzEDX9iVrg'


def render(slide, spec, number, raster):
    if number == 1:
        draw_cover(slide)
    else:
        add_header(slide, spec, number)
        kind = spec.get('kind', 'content')
        if kind in ('wave', 'image'):
            bullet_list(slide, spec.get('bullets', []), w=5.3, size=17, gap=.72)
            if spec.get('code'):
                card(slide, .8, 5.25, 5.45, 1.25, '14283A')
                textbox(slide, 1.0, 5.38, 5.05, 1.0, spec['code'], 12, TEAL, False, MONO)
            image = raster[spec['image']] if kind == 'wave' else WAVES/spec['image']
            card(slide, 6.35, 1.55, 6.15, 4.95, PANEL)
            add_picture(slide, image, 6.5, 1.75, 5.85, 4.55)
        elif kind == 'image-pair':
            bullet_list(slide, spec.get('bullets', []), x=.85, y=1.52, w=11.4,
                        size=15, gap=.52)
            card(slide, .85, 4.0, 5.7, 2.72, PANEL)
            card(slide, 6.8, 4.0, 5.7, 2.72, PANEL)
            add_picture(slide, WAVES/spec['image'], 1.0, 4.1, 5.4, 2.5)
            add_picture(slide, WAVES/'pwm-gtkw.png', 6.95, 4.1, 5.4, 2.5)
        elif kind in ('architecture', 'datapath', 'fsm', 'pwm'):
            bullet_list(slide, spec.get('bullets', []), x=.82, y=1.68, w=5.45,
                        size=16, gap=.76)
            draw_slide_diagram(slide, kind)
            if spec.get('code'):
                card(slide, .85, 5.65, 5.45, .78, '14283A')
                textbox(slide, 1.02, 5.8, 5.1, .48, spec['code'], 11, TEAL, False, MONO)
        elif kind == 'performance':
            bullet_list(slide, spec.get('bullets', []), x=.82, y=1.68, w=5.55,
                        size=16, gap=.8)
            draw_bars(slide)
        elif kind == 'results':
            bullet_list(slide, spec.get('bullets', []), x=.82, y=1.75, w=5.6,
                        size=16, gap=.78)
            draw_result_badges(slide)
        elif kind == 'bugs':
            draw_bug_cards(slide)
        elif kind == 'verification':
            bullet_list(slide, spec.get('bullets', []), x=.82, y=1.72, w=5.45,
                        size=15, gap=.75)
            draw_verification_flow(slide)
        elif kind == 'backup-table':
            bullet_list(slide, spec.get('bullets', []), x=.82, y=1.6, w=5.4,
                        size=15, gap=.68)
            card(slide, 6.7, 1.65, 5.6, 4.8)
            textbox(slide, 6.95, 1.95, 5.1, 4.1,
                    '001  1205  LDI R1,5     65→85 ns\n'
                    '002  1403  LDI R2,3     95→115 ns\n'
                    '003  4650  ADD R3,R1,R2 125→145 ns\n'
                    '007  B148  CMP R5,R1   245→265 ns\n'
                    '008  D00A  BEQ 0x00A   275→295 ns\n'
                    '00A  EB40  OUT 0x40,R5 305→325 ns\n'
                    '00B  EC40  IN R6,0x40 335→395 ns',
                    14, TEAL, False, MONO)
        elif kind == 'backup-sweep':
            bullet_list(slide, spec.get('bullets', []), x=.82, y=1.55, w=5.1,
                        size=15, gap=.72)
            add_picture(slide, raster['pwm-duty-sweep'], 6.35, 1.65, 6.0, 4.95)
        else:
            many=len(spec.get('bullets', []))>4
            bullet_list(slide, spec.get('bullets', []), w=5.9, size=13 if many else 17, gap=.52 if many else .78)
            if spec.get('code'):
                card(slide, 6.8, 1.85, 5.4, 2.5)
                textbox(slide, 7.05, 2.08, 4.9, 2.05, spec['code'], 14, TEAL,
                        False, MONO)
            if spec.get('callouts'):
                side_callouts(slide, spec)
            elif spec.get('code'):
                textbox(slide, 6.95, 5.0, 5.2, .75,
                        spec.get('simple', ''), 15, MUTED, True)
    notes = f"Plain-English explanation: {spec['simple']}\n\nSpeaker notes: {spec['notes']}\n\nEvidence: {spec.get('source', 'See repository evidence.')}"
    slide.notes_slide.notes_text_frame.text = notes


def write_notes():
    lines = [
        '# Final viva presentation · slide-by-slide notes',
        '',
        '**Deck:** [TriSync DSD-8 Final Viva](assets/presentation/TriSync_DSD8_Final_Viva.pptx) · 28 main slides plus 3 backup slides.',
        '',
        'Each slide contains editable PowerPoint speaker notes. The notes below give a plain-English explanation, a narration prompt, and the evidence to cite. Confirm all member responsibilities before presenting them.',
        '',
    ]
    for index, spec in enumerate(SLIDES, 1):
        lines += [
            f"## Slide {index:02} — {spec['title']}",
            '',
            f"**Simple explanation:** {spec['simple']}",
            '',
            f"**Speaker notes:** {spec['notes']}",
            '',
            f"**Evidence:** `{spec.get('source', 'See repository evidence.')}`",
            '',
        ]
    NOTES.write_text('\n'.join(lines), encoding='utf-8', newline='\n')


def main():
    synthesis=json.loads((DOCS/'evidence/synthesis/summary.json').read_text(encoding='utf-8'))
    SLIDES[-1]['bullets']=[f"{name}: {r['counts']['total_cells']} cells / {r['counts']['flip_flop_bits']} FF bits"
                         for name,r in synthesis['tops'].items()]
    RASTER.mkdir(parents=True, exist_ok=True)
    raster = {
        'uart-current': draw_vcd_cut('tb_uart_echo',400,2300,
            ['rx','tx','dut.imem_addr','dut.io_port','dut.io_rd','dut.io_wr',
             'dut.u_io.rx_valid','dut.u_io.tx_busy','dut.u_cpu.retire'],
            'Actual serial H receive and echo; CPU status polling',RASTER/'uart-current.png',
            source_dir=DOCS/'evidence/spec'),
        'concurrent': draw_vcd_cut('tb_dsd8_interrupt_top', 1500, 2020,
            ['dut.imem_addr', 'dut.u_cpu.instr_reg', 'dut.u_cpu.retire',
             'dut.io_rd', 'dut.io_port', 'dut.u_interrupt_controller.timer_a_count',
             'pwm_a_high', 'pwm_a_low', 'pwm_b_high', 'pwm_b_low'],
            'One integrated capture: CPU polling + PWM A/B', RASTER/'concurrent.png'),
        'ldi': draw_vcd_cut('tb_dsd8_top', 55, 95,
            ['dut.imem_addr', 'dut.u_cpu.instr_reg', 'dut.u_cpu.u_ctrl.state',
             'dut.u_cpu.rf_we_w', 'dut.cpu_retire_rf_addr', 'dut.cpu_retire_rf_data',
             'dut.cpu_retire'], 'LDI R1,5 · fetch and commit', RASTER/'ldi.png'),
        'add': draw_vcd_cut('tb_dsd8_top', 115, 155,
            ['dut.imem_addr', 'dut.u_cpu.instr_reg', 'dut.u_cpu.rf_rd1',
             'dut.u_cpu.rf_rd2', 'dut.u_cpu.alu_result', 'dut.cpu_retire_rf_addr',
             'dut.cpu_retire_rf_data', 'dut.cpu_retire_flags', 'dut.cpu_retire'],
            'ADD R3,R1,R2 · operands and writeback', RASTER/'add.png'),
        'branch_loop': draw_vcd_cut('tb_dsd8_compare_loop', 15, 545,
            ['imem_addr', 'u_cpu.instr_reg', 'u_cpu.u_ctrl.state', 'retire',
             'retire_pc', 'retire_ir', 'retire_rf_we', 'retire_rf_data',
             'retire_flags', 'u_cpu.pc_reg'],
            'CMP/BNE loop · two taken branches then exit', RASTER/'branch_loop.png'),
        'pwm-duty-sweep': draw_duty_sweep(RASTER/'pwm-duty-sweep.png'),
    }

    prs = Presentation()
    prs.slide_width = Inches(13.333333)
    prs.slide_height = Inches(7.5)
    for number, spec in enumerate(SLIDES, 1):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        render(slide, spec, number, raster)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUTPUT)
    write_notes()
    print(f'Created {OUTPUT.relative_to(ROOT)} ({len(SLIDES)} slides, {len(SLIDES)} notes).')
    print(f'Created {NOTES.relative_to(ROOT)}.')


if __name__ == '__main__':
    main()
