(() => {
  "use strict";

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const esc = (value) => String(value ?? "").replace(/[&<>"']/g, (ch) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[ch]));
  const hex = (value) => esc(value).toUpperCase();
  const clamp = (value, lo, hi) => Math.max(lo, Math.min(hi, value));

  const friendly = {
    ldi_add: "LDI / ADD",
    compare_loop: "Compare loop",
    walkthrough: "Walkthrough",
    interrupt_smoke: "Interrupt smoke"
  };
  const label = (name) => friendly[name] || name;

  let replay = null;
  try {
    const node = $("#replay-data");
    if (node) replay = JSON.parse(node.textContent);
  } catch (error) {
    replay = null;
  }

  setupNavigation();
  if (replay) {
    setupReplay(replay);
    setupExplorer(replay);
  } else {
    const note = $("#replay-note");
    if (note) note.textContent = "Recorded replay data could not be loaded in this browser.";
  }
  setupPwm();
  setupVideo();

  function setupNavigation() {
    const toggle = $("[data-menu-toggle]");
    const nav = $("#site-nav");
    if (toggle && nav) {
      toggle.addEventListener("click", () => {
        const open = nav.classList.toggle("open");
        toggle.setAttribute("aria-expanded", String(open));
      });
      nav.addEventListener("click", (event) => {
        if (event.target.closest("a")) {
          nav.classList.remove("open");
          toggle.setAttribute("aria-expanded", "false");
        }
      });
    }
    const links = $$(".site-nav a[href^='#']");
    const sections = links.map((link) => document.getElementById(link.hash.slice(1))).filter(Boolean);
    if (!sections.length) return;
    let ticking = false;
    const update = () => {
      ticking = false;
      let current = sections[0].id;
      for (const section of sections) {
        if (section.getBoundingClientRect().top <= 150) current = section.id;
      }
      for (const link of links) {
        if (link.hash.slice(1) === current) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      }
    };
    window.addEventListener("scroll", () => {
      if (!ticking) { ticking = true; window.requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  function setupReplay(data) {
    const programNames = Object.keys(data.clocks || {});
    if (!programNames.length) return;
    const tabs = $("#replay-tabs");
    let current = "ldi_add" in data.clocks ? "ldi_add" : programNames[0];
    let index = 0;
    let cycles = [];

    function load(name) {
      current = name;
      cycles = data.clocks[name].cycles || [];
      index = 0;
      renderTabs();
      renderEmptyFrame();
      $("#replay-range").max = String(Math.max(0, cycles.length - 1));
      render();
    }

    function renderTabs() {
      tabs.innerHTML = programNames.map((name) => {
        const selected = name === current;
        return `<button type="button" role="tab" aria-selected="${selected}" data-program="${esc(name)}">${esc(label(name))}</button>`;
      }).join("");
    }

    function renderEmptyFrame() {
      $("#replay-regs").innerHTML = "";
      $("#replay-flags").innerHTML = "";
      $("#replay-mem").innerHTML = "";
      $("#replay-events").textContent = "";
      $("#replay-cycles").innerHTML = "";
      $("#replay-state").innerHTML = "";
      $("#replay-wave").innerHTML = "";
    }

    function memoryAt(until) {
      const ram = new Map();
      for (let i = 0; i <= until && i < cycles.length; i += 1) {
        const text = String(cycles[i].memory || "");
        const matches = text.matchAll(/\[([0-9A-Fa-f]{2})\]=([0-9A-Fa-f]{2})/g);
        for (const match of matches) ram.set(match[1].toUpperCase(), match[2].toUpperCase());
      }
      return ram;
    }

    function stateCell(labelText, value, hot) {
      return `<div class="state-cell${hot ? " hot" : ""}"><span>${esc(labelText)}</span><strong>${esc(value ?? "—")}</strong></div>`;
    }

    function render() {
      if (!cycles.length) return;
      index = clamp(index, 0, cycles.length - 1);
      const c = cycles[index];
      const info = data.clocks[current];
      const range = $("#replay-range");
      range.value = String(index);
      $("#replay-range-out").textContent = `edge ${index + 1} / ${cycles.length}`;
      $("#replay-meta").textContent = `${label(current)} · ${info.execution} edges · ${info.retired} retired · ${info.stalls} stalls · CPI ${Number(info.cpi).toFixed(3)}`;

      $("#replay-state").innerHTML = [
        stateCell("cycle", c.cycle),
        stateCell("time (ns)", c.ns),
        stateCell("state → after", `${c.state} → ${c.state_after}`, c.state !== c.state_after),
        stateCell("retired", c.retire ? "YES" : "no", !!c.retire),
        stateCell("PC", hex(c.pc)),
        stateCell("IR", hex(c.ir)),
        stateCell("instruction", c.asm),
        stateCell("next PC", hex(c.next_pc)),
        stateCell("A operand", hex(c.a)),
        stateCell("B operand", hex(c.b)),
        stateCell("ALU / rf_we / wb_sel", `${hex(c.alu)} / ${c.rf_we} / ${c.wb_sel}`),
        stateCell("flags after", String(c.flags || "").split("->").pop()),
        stateCell("LEDs", hex(c.leds), c.leds && c.leds !== "00"),
        stateCell("register write", c.register_change === "-" ? "—" : c.register_change, c.register_change !== "-"),
        stateCell("memory", c.memory === "-" ? "—" : c.memory, c.memory !== "-"),
        stateCell("I/O", c.output === "-" ? "—" : c.output, c.output !== "-")
      ].join("");

      const changedReg = /^R([0-7])\b/.exec(String(c.register_change || ""));
      $("#replay-regs").innerHTML = (c.registers || []).map((value, i) => {
        const changed = changedReg && Number(changedReg[1]) === i;
        return `<div class="reg${changed ? " changed" : ""}"><span>R${i}</span><b>${Number(value).toString(16).toUpperCase().padStart(2, "0")}</b></div>`;
      }).join("");

      const flagParts = String(c.flags || "0000->0000").split("->");
      const before = (flagParts[0] || "0000").padEnd(4, "0");
      const after = (flagParts[1] || "0000").padEnd(4, "0");
      $("#replay-flags").innerHTML = ["C", "Z", "N", "V"].map((name, i) =>
        `<span class="${after[i] === "1" ? "on" : "off"}" title="before ${before[i]} → after ${after[i]}">${name} ${after[i]}</span>`
      ).join("");

      const ram = memoryAt(index);
      $("#replay-mem").innerHTML = ram.size
        ? Array.from(ram.entries()).map(([a, v]) => `<span>[${esc(a)}]=${esc(v)}</span>`).join("")
        : `<span style="opacity:.65">no RAM writes yet</span>`;

      const events = [];
      if (c.register_change && c.register_change !== "-") events.push(`register ${c.register_change}`);
      if (c.memory && c.memory !== "-") events.push(`memory ${c.memory}`);
      if (c.output && c.output !== "-") events.push(`I/O ${c.output}`);
      if (c.flags && before !== after) events.push(`flags ${before} → ${after}`);
      if (c.retire) events.push("instruction retires");
      $("#replay-events").textContent = events.length ? events.join(" · ") : "No architectural state commit on this edge.";

      $("#replay-note").textContent = `Edge ${index + 1} of ${cycles.length} at ${c.ns} ns. Values shown are the post-edge state from data/clocks/${current}.cycles; stage labels show ${c.state} → ${c.state_after}. ${c.memory && c.memory !== "-" ? "Memory writes accumulate to the left." : ""}`;

      const list = cycles.map((cycle, i) => ({ cycle, i })).filter(({ cycle }) => cycle.retire);
      $("#replay-cycles").innerHTML = list.map(({ cycle, i }) =>
        `<div class="cycle-row${i === index ? " active" : ""}" role="button" tabindex="0" data-cycle-index="${i}" aria-label="Jump to edge ${i + 1}, ${esc(cycle.asm)}">
          <span class="c-pc">${hex(cycle.pc)}</span>
          <span class="c-ret">#${String(cycle.cycle).padStart(3, "0")}</span>
          <span class="c-asm">${esc(cycle.asm)}</span>
          <span>${hex(cycle.ir)}</span>
        </div>`
      ).join("");
      const activeRow = $("#replay-cycles .active");
      if (activeRow) activeRow.scrollIntoView({ block: "nearest" });

      drawWave(cycles, index);
      $("#replay-asm-link").href = `source/sim/${current}.asm`;
      $("#replay-hex-link").href = `source/sim/${current}.hex`;
    }

    function drawWave(all, selected) {
      const win = Math.min(12, all.length);
      const start = clamp(selected - Math.floor(win / 2), 0, Math.max(0, all.length - win));
      const rows = all.slice(start, start + win);
      const left = 118, right = 886, top = 22, bottom = 304;
      const colW = (right - left) / win;
      const lane = (name, value, y, color, rowIndex) => {
        const x0 = left + rowIndex * colW, x1 = x0 + colW;
        const yHigh = y, yLow = y + 28;
        const path = value ? `M${x0.toFixed(1)},${yLow} L${x0.toFixed(1)},${yHigh} L${x1.toFixed(1)},${yHigh} L${x1.toFixed(1)},${yLow}` : `M${x0.toFixed(1)},${yLow} L${x1.toFixed(1)},${yLow}`;
        return `<path d="${path}" fill="none" stroke="${color}" stroke-width="3"/>`;
      };
      const lanes = [
        { name: "clk", color: "#67e8f9", y: 44, fn: () => true },
        { name: "retire", color: "#2dd4bf", y: 94, fn: (c) => !!c.retire },
        { name: "fetch", color: "#fbbf24", y: 144, fn: (c) => c.state === "FETCH" },
        { name: "execute", color: "#a78bfa", y: 194, fn: (c) => c.state === "EXECUTE" },
        { name: "writeback", color: "#fb7185", y: 244, fn: (c) => c.state === "WRITEBACK" }
      ];
      let svg = `<rect x="${left + (selected - start) * colW}" y="${top}" width="${colW}" height="${bottom - top}" fill="rgba(103,232,249,0.10)" stroke="rgba(103,232,249,0.32)"/>`;
      for (let i = 0; i < win; i += 1) {
        const x = left + i * colW;
        svg += `<line x1="${x.toFixed(1)}" y1="${top}" x2="${x.toFixed(1)}" y2="${bottom}" stroke="rgba(148,211,231,0.10)"/>`;
      }
      svg += `<line x1="${right}" y1="${top}" x2="${right}" y2="${bottom}" stroke="rgba(148,211,231,0.10)"/>`;
      for (const item of lanes) {
        svg += `<text x="14" y="${item.y + 22}" fill="${item.color}" font-size="13" font-weight="700">${item.name}</text>`;
        svg += `<line x1="${left}" y1="${item.y + 32}" x2="${right}" y2="${item.y + 32}" stroke="rgba(148,211,231,0.13)"/>`;
        rows.forEach((c, i) => {
          let high = item.name === "clk" ? true : item.fn(c);
          if (item.name === "clk") {
            const x0 = left + i * colW, xm = x0 + colW / 2, x1 = x0 + colW;
            svg += `<path d="M${x0.toFixed(1)},${item.y + 28} L${xm.toFixed(1)},${item.y + 28} L${xm.toFixed(1)},${item.y} L${x1.toFixed(1)},${item.y}" fill="none" stroke="${item.color}" stroke-width="2.5"/>`;
          } else {
            svg += lane(item.name, high, item.y, item.color, i);
          }
        });
      }
      rows.forEach((c, i) => {
        const x = left + i * colW + colW / 2;
        const isSelected = start + i === selected;
        svg += `<text x="${x.toFixed(1)}" y="330" text-anchor="middle" fill="${isSelected ? "#fbbf24" : "#a7c0cb"}" font-size="12" font-weight="700">${esc(c.pc)}</text>`;
        svg += `<text x="${x.toFixed(1)}" y="348" text-anchor="middle" fill="${isSelected ? "#67e8f9" : "#7595a3"}" font-size="10.5">edge ${start + i + 1}</text>`;
      });
      svg += `<text x="${left}" y="12" fill="#7595a3" font-size="10.5">PC below · window of ${win} edges</text>`;
      svg += `<text x="${right}" y="12" text-anchor="end" fill="#7595a3" font-size="10.5">${esc(start + 1)}–${Math.min(all.length, start + win)} / ${all.length}</text>`;
      $("#replay-wave").innerHTML = svg;
    }

    function jumpToRetirement(direction) {
      for (let i = index + direction; i >= 0 && i < cycles.length; i += direction) {
        if (cycles[i].retire) { index = i; render(); return; }
      }
    }

    tabs.addEventListener("click", (event) => {
      const button = event.target.closest("[data-program]");
      if (button) load(button.dataset.program);
    });
    $$("[data-replay]").forEach((button) => {
      button.addEventListener("click", () => {
        const action = button.dataset.replay;
        if (action === "first") index = 0;
        else if (action === "prev") index -= 1;
        else if (action === "next") index += 1;
        else if (action === "last") index = cycles.length - 1;
        else if (action === "retire") { jumpToRetirement(1); return; }
        render();
      });
    });
    $("#replay-range").addEventListener("input", (event) => {
      index = Number(event.target.value);
      render();
    });
    $("#replay-cycles").addEventListener("click", (event) => {
      const row = event.target.closest("[data-cycle-index]");
      if (row) { index = Number(row.dataset.cycleIndex); render(); }
    });
    $("#replay-cycles").addEventListener("keydown", (event) => {
      if (event.key !== "Enter" && event.key !== " ") return;
      const row = event.target.closest("[data-cycle-index]");
      if (row) { event.preventDefault(); index = Number(row.dataset.cycleIndex); render(); }
    });
    window.addEventListener("keydown", (event) => {
      if (!document.getElementById("replay").contains(document.activeElement) && !location.hash.startsWith("#replay")) return;
      if (event.target.matches("input, textarea, select, button, a")) return;
      if (event.key === "ArrowLeft") { event.preventDefault(); index -= 1; render(); }
      if (event.key === "ArrowRight") { event.preventDefault(); index += 1; render(); }
    });
    load(current);
  }

  function setupExplorer(data) {
    const names = Object.keys(data.programs || {});
    const list = $("#explorer-list");
    if (!names.length || !list) return;
    const byName = new Map(names.map((name) => [name, data.programs[name]]));

    function highlightAsm(source) {
      return String(source).split(/\r?\n/).map((line) => {
        const semi = line.indexOf(";");
        let code = semi >= 0 ? line.slice(0, semi) : line;
        const comment = semi >= 0 ? line.slice(semi) : "";
        let html = esc(code).replace(/\b(0x[0-9A-Fa-f]+|\b[0-9]+\b)/g, '<span class="imm">$1</span>');
        const commentLabel = html.match(/^(\s*)([A-Za-z_][\w]*:)(.*)$/);
        if (commentLabel) html = `${commentLabel[1]}<span class="lbl">${commentLabel[2]}</span>${commentLabel[3]}`;
        html = html.replace(/^(\s*)([A-Z]{2,4})(?=\s|$)(.*)$/s, (_, ws, op, rest) => `${ws}<span class="op">${op}</span>${rest}`);
        if (comment) html += `<span class="cmt">${esc(comment)}</span>`;
        return html;
      }).join("\n");
    }

    function show(name) {
      const program = byName.get(name);
      if (!program) return;
      $$("#explorer-list .prog-btn").forEach((button) => button.setAttribute("aria-pressed", String(button.dataset.program === name)));
      const info = data.clocks && data.clocks[name];
      const words = program.hex || [];
      const used = words.reduce((last, word, i) => word !== "0000" ? i : last, -1) + 1;
      $("#explorer-meta").innerHTML = [
        `<span class="pill">${esc(name)}</span>`,
        info ? `<span class="pill">${info.retired} retired / ${info.execution} edges</span>` : "",
        info ? `<span class="pill">CPI ${Number(info.cpi).toFixed(3)}</span>` : "",
        `<span class="pill">${used} non-empty ROM words</span>`,
        `<a class="pill" href="source/sim/${esc(name)}.asm">download .asm</a>`,
        `<a class="pill" href="source/sim/${esc(name)}.hex">download .hex</a>`
      ].filter(Boolean).join("");
      $("#explorer-title-small").textContent = `${name}.asm`;
      $("#explorer-asm").innerHTML = highlightAsm(program.assembly || "");
      const lines = [];
      for (let i = 0; i < words.length; i += 16) {
        lines.push(`${i.toString(16).toUpperCase().padStart(3, "0")}: ${words.slice(i, i + 16).map((w) => String(w).toUpperCase().padStart(4, "0")).join(" ")}`);
      }
      $("#explorer-hex").textContent = lines.join("\n");
    }

    list.innerHTML = names.map((name) => `<button class="prog-btn" type="button" data-program="${esc(name)}" aria-pressed="false"><b>${esc(label(name))}</b><span>${esc(name)}</span></button>`).join("");
    list.addEventListener("click", (event) => {
      const button = event.target.closest("[data-program]");
      if (button) show(button.dataset.program);
    });
    show(names.includes("walkthrough") ? "walkthrough" : names[0]);
  }

  function setupPwm() {
    const periodEl = $("#pwm-period"), dutyEl = $("#pwm-duty"), deadEl = $("#pwm-dead");
    if (!periodEl || !dutyEl || !deadEl) return;
    const out = { high: $("#pwm-high"), low: $("#pwm-low"), off: $("#pwm-off"), fraction: $("#pwm-fraction") };
    const status = $("#pwm-status");
    const plot = $("#pwm-plot");

    function setOutputs(high, low, off, fraction) {
      out.high.textContent = high; out.low.textContent = low; out.off.textContent = off; out.fraction.textContent = fraction;
    }

    function warn(message) {
      status.innerHTML = `<div class="callout warn">${message}</div>`;
    }

    function drawPlot(P, D, T, state) {
      const left = 126, right = 922, top = 48, laneH = 58, baseH = 62;
      const scale = (t) => left + (t / P) * (right - left);
      const y0 = top, y1 = top + baseH;
      const lane2 = y1 + laneH, lane2Low = lane2 + baseH;
      const x0 = (t) => scale(t).toFixed(1);
      let svg = `<rect x="0" y="0" width="940" height="390" fill="none"/>`;
      svg += `<text x="126" y="27" fill="#e8f3f7" font-size="13" font-weight="700">One PWM period · P = ${P} edges · D = ${D} · T = ${T}</text>`;
      svg += `<text x="922" y="27" text-anchor="end" fill="#7595a3" font-size="11">${state === "normal" ? "steady-state model" : state === "d0" ? "D = 0 boundary (measured)" : "boundary — not modelled"}</text>`;
      const shade = (a, b, color, labelText) => {
        if (b <= a) return "";
        const xa = scale(a), xb = scale(b);
        return `<rect x="${xa.toFixed(1)}" y="${y0}" width="${(xb - xa).toFixed(1)}" height="${(lane2Low - y0)}" fill="${color}"/>` +
          (labelText ? `<text x="${((xa + xb) / 2).toFixed(1)}" y="${y0 - 10}" text-anchor="middle" fill="#fbbf24" font-size="11" font-weight="700">${labelText}</text>` : "");
      };
      if (state === "normal") {
        svg += shade(0, T, "rgba(251,191,36,0.10)", T ? "blank" : "");
        svg += shade(D, D + T, "rgba(251,191,36,0.10)", T ? "blank" : "");
        svg += shade(T, D, "rgba(103,232,249,0.06)", "");
        svg += shade(D + T, P, "rgba(45,212,191,0.06)", "");
      }
      svg += `<rect x="${left}" y="${y0}" width="${right - left}" height="${lane2Low - y0}" fill="none" stroke="rgba(148,211,231,0.2)"/>`;
      svg += `<text x="14" y="${y0 + 26}" fill="#67e8f9" font-size="12.5" font-weight="700">PWM0</text><text x="14" y="${y0 + 43}" fill="#7595a3" font-size="10.5">ch A</text>`;
      svg += `<text x="14" y="${lane2 + 26}" fill="#2dd4bf" font-size="12.5" font-weight="700">PWM1</text><text x="14" y="${lane2 + 43}" fill="#7595a3" font-size="10.5">ch B</text>`;
      svg += `<line x1="${left}" y1="${y1 + baseH + laneH}" x2="${right}" y2="${y1 + baseH + laneH}" stroke="rgba(148,211,231,0.13)"/>`;
      const levels = (segments, yHigh, yLow, color) => segments.map(([a, b]) => {
        const xa = scale(a), xb = scale(b);
        return xb > xa ? `<path d="M${xa.toFixed(1)},${yHigh} L${xb.toFixed(1)},${yHigh} L${xb.toFixed(1)},${yLow} L${xa.toFixed(1)},${yLow} Z" fill="${color}" fill-opacity="0.14" stroke="${color}" stroke-width="2.8"/>` : "";
      }).join("");
      if (state === "normal") {
        svg += levels([[T, D]], y0, y1, "#67e8f9");
        svg += levels([[D + T, P]], lane2, lane2Low, "#2dd4bf");
        svg += `<line x1="${left}" y1="${y1}" x2="${right}" y2="${y1}" stroke="rgba(103,232,249,0.35)" stroke-width="1.5"/>`;
        svg += `<line x1="${left}" y1="${lane2Low}" x2="${right}" y2="${lane2Low}" stroke="rgba(45,212,191,0.35)" stroke-width="1.5"/>`;
        svg += `<line x1="${x0(T)}" y1="${y0}" x2="${x0(T)}" y2="${y1}" stroke="#67e8f9" stroke-width="1" stroke-dasharray="3 4"/>`;
        svg += `<line x1="${x0(D)}" y1="${lane2}" x2="${x0(D)}" y2="${lane2Low}" stroke="#2dd4bf" stroke-width="1" stroke-dasharray="3 4"/>`;
        svg += `<line x1="${x0(D + T)}" y1="${lane2}" x2="${x0(D + T)}" y2="${lane2Low}" stroke="#2dd4bf" stroke-width="1" stroke-dasharray="3 4"/>`;
      } else if (state === "d0") {
        svg += `<line x1="${left}" y1="${y1}" x2="${right}" y2="${y1}" stroke="#67e8f9" stroke-width="2.6"/>`;
        svg += `<line x1="${left}" y1="${lane2Low}" x2="${right}" y2="${lane2Low}" stroke="#2dd4bf" stroke-width="2.6"/>`;
      } else {
        svg += `<text x="${(left + right) / 2}" y="${(y0 + lane2Low) / 2}" text-anchor="middle" fill="#fbbf24" font-size="15" font-weight="700">Boundary setting — waveform not modelled</text>`;
      }
      const marks = [[0, "0"], [T, T ? "T" : ""], [D, "D"], [D + T, T ? "D+T" : ""], [P, "P"]];
      let lastX = -999;
      for (const [t, name] of marks) {
        if (!name) continue;
        const x = scale(t);
        if (name !== "0" && name !== "P" && x - lastX < 24) continue;
        svg += `<line x1="${x.toFixed(1)}" y1="${y0}" x2="${x.toFixed(1)}" y2="${lane2Low}" stroke="rgba(232,243,247,0.25)" stroke-width="1" stroke-dasharray="3 5"/>`;
        svg += `<text x="${x.toFixed(1)}" y="${lane2Low + 22}" text-anchor="${name === "P" ? "end" : "middle"}" fill="#a7c0cb" font-size="11" font-family="ui-monospace, monospace">${esc(name)}=${t}</text>`;
        if (x > lastX) lastX = x;
      }
      if (state === "normal") {
        const mid = (T + D) / 2;
        if (D > T) svg += `<text x="${scale(mid).toFixed(1)}" y="${(y0 + y1) / 2 - 8}" text-anchor="middle" fill="#67e8f9" font-size="10.5">high D−T = ${D - T}</text>`;
        const mid2 = (D + T + P) / 2;
        if (P > D + T) svg += `<text x="${scale(mid2).toFixed(1)}" y="${(lane2 + lane2Low) / 2 - 8}" text-anchor="middle" fill="#2dd4bf" font-size="10.5">high P−D−T = ${P - D - T}</text>`;
      }
      plot.innerHTML = svg;
    }

    function update() {
      const P = Number(periodEl.value), D = Number(dutyEl.value), T = Number(deadEl.value);
      $("#pwm-period-out").textContent = String(P);
      $("#pwm-duty-out").textContent = String(D);
      $("#pwm-dead-out").textContent = String(T);
      let state = "normal";
      if (D === 0) {
        state = "d0";
        setOutputs("0", "0", String(P), "0%");
        warn("<strong>D = 0 boundary.</strong> Both outputs stay low. The retained sweep at <code>P=255, T=0</code> measured <code>0 / 0 / off 255</code>.");
      } else if (D >= P) {
        state = "boundary";
        setOutputs("—", "—", "—", "—");
        warn("<strong>D ≥ P boundary.</strong> The steady-state formula is not valid here. RTL applies startup blanking before a continuous-high output, and small-period boundary captures can be irregular, so this lab does not predict counts.");
      } else if (T >= Math.min(D, P - D)) {
        state = "boundary";
        setOutputs("—", "—", "—", "—");
        warn(`<strong>Dead-time boundary.</strong> Need <code>T &lt; min(D, P−D)</code>; here min(${D}, ${P - D}) = ${Math.min(D, P - D)}, so T = ${T} leaves no normal high interval. The model reports “—” instead of guessing.`);
      } else {
        const high = D - T, low = P - D - T, off = 2 * T;
        setOutputs(String(high), String(low), String(off), `${(100 * D / P).toFixed(2)}%`);
        status.innerHTML = `<div class="callout"><strong>Normal region.</strong> high = D−T = ${high}, low = P−D−T = ${low}, both-off = 2T = ${off}; high + low + both-off = ${high + low + off} = P. <span class="small">Mathematical model, not a newly captured waveform.</span></div>`;
      }
      drawPlot(P, D, T, state);
    }

    [periodEl, dutyEl, deadEl].forEach((el) => el.addEventListener("input", update));
    $$("[data-pwm-preset]").forEach((button) => {
      button.addEventListener("click", () => {
        const [p, d, t] = button.dataset.pwmPreset.split(",").map(Number);
        periodEl.value = String(p); dutyEl.value = String(d); deadEl.value = String(t);
        update();
      });
    });
    update();
  }

  function setupVideo() {
    const button = $("#video-load");
    const frame = $("#video-frame");
    if (!button || !frame) return;
    button.addEventListener("click", () => {
      const iframe = document.createElement("iframe");
      iframe.src = button.dataset.embed || "https://www.youtube-nocookie.com/embed/VkzEDX9iVrg?autoplay=1&rel=0";
      iframe.title = "From Code to Signal | 8-Bit CPU Design with Timer & PWM in Verilog | DSD-8 Final Project";
      iframe.loading = "eager";
      iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
      iframe.allowFullscreen = true;
      iframe.referrerPolicy = "strict-origin-when-cross-origin";
      button.remove();
      frame.prepend(iframe);
    }, { once: true });
  }
})();
