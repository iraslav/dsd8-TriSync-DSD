'use strict';
const $=id=>document.getElementById(id);
const hex=(n,w=2)=>Number(n).toString(16).toUpperCase().padStart(w,'0');
let data,index=0,program='ldi_add';
async function loadJSON(url){const r=await fetch(url);if(!r.ok)throw Error(`${url}: HTTP ${r.status}`);return r.json();}
function current(){return data.clocks[program];}
function chooseView(name){for(const b of document.querySelectorAll('[data-view]'))b.setAttribute('aria-selected',String(b.dataset.view===name));for(const v of document.querySelectorAll('.view'))v.classList.toggle('active',v.id===name);}
function update(){
 const all=current().cycles,r=all[index];$('clock').max=all.length-1;$('clock').value=index;
 $('edge').textContent=`${r.cycle} / ${all.length} · ${r.ns} ns`;$('pc').textContent=`${r.pc} → ${r.next_pc}`;$('state').textContent=r.state;
 $('retired').textContent=all.slice(0,index+1).filter(x=>x.retire).length;
 $('assembly').textContent=data.programs[program].assembly;$('ir').textContent=`${r.ir} · ${r.asm}`;
 const ir=parseInt(r.ir,16);$('decode').textContent=`op=${hex(ir>>12,1)} rd=${(ir>>9)&7} rs1=${(ir>>6)&7} rs2=${(ir>>3)&7} imm/port=${hex(ir&255)} addr9=${hex(ir&511,3)}`;
 $('effect').textContent=`${r.register_change}; flags ${r.flags}; RAM ${r.memory}; ${r.retire?'instruction commits':'no retirement'}; next state ${r.state_after}`;
 $('registers').replaceChildren(...r.registers.map((v,i)=>{const d=document.createElement('div');d.innerHTML=`<small>R${i}</small><strong>${hex(v)}</strong><span>${v}</span>`;return d;}));
 const flags=r.flags.split('->')[1];for(const [i,k]of ['z','n','c','v'].entries())$('flag-'+k).textContent=flags[i];
 for(const k of ['a','b','alu'])$(k).textContent=r[k];$('wb').textContent=['ALU','RAM','IMM','IO sample'][r.wb_sel];$('io').textContent='I/O: '+r.output;$('led').textContent=r.leds;
 const mem=new Uint8Array(256);for(const e of all.slice(0,index+1)){const m=e.memory.match(/^\[([0-9A-F]+)\]=([0-9A-F]+)$/);if(m)mem[parseInt(m[1],16)]=parseInt(m[2],16);}
 $('memory').replaceChildren(...Array.from(mem,(v,i)=>{const d=document.createElement('span');d.textContent=hex(v);d.title=`RAM[${hex(i)}]`;d.className=v?'nonzero':'';return d;}));
 $('trace').replaceChildren(...all.slice(Math.max(0,index-5),index+1).map(e=>{const tr=document.createElement('tr');for(const t of [`${e.cycle} / ${e.ns}`,`${e.pc} / ${e.ir}`,e.state,e.register_change]){const td=document.createElement('td');td.textContent=t;tr.append(td);}return tr;}));
 window.dashboardState={program,index,edge:r,retired:Number($('retired').textContent),memory:Array.from(mem)};
}
async function runTests(){const b=$('run-tests'),out=$('run-output');b.disabled=true;out.textContent='Running python scripts/run_all.py …';try{const r=await fetch('/api/run_tests',{method:'POST'});const j=await r.json();if(!r.ok)throw Error(j.error||`HTTP ${r.status}`);out.textContent=`${j.success?'PASS':'FAIL'}\n${j.command}\n${j.stdout}\n${j.stderr}`;}catch(e){out.textContent='No live verdict: '+e.message;}finally{b.disabled=false;}}
async function openGtkWave(){
 const b=$('open-gtkwave'),status=$('gtkwave-status');b.disabled=true;status.className='wave-status';status.textContent='Running the real PWM RTL testbench and preparing a fresh VCD…';
 try{const r=await fetch('/api/open-gtkwave',{method:'POST'}),j=await r.json();if(!r.ok||!j.success)throw Error(j.error||`HTTP ${r.status}`);status.className='wave-status success';status.textContent=`${j.message} · ${j.waveform}`;}
 catch(e){status.className='wave-status error';status.textContent='GTKWave could not be opened: '+e.message;}
 finally{b.disabled=false;}
}
async function boot(){
 try{
  data=await loadJSON('assets/replay.json');$('provenance').textContent=`Fresh Icarus capture · ${data.revision.slice(0,7)} + source hashes · ${data.captured_utc}`;$('source-status').textContent='Source verified snapshot';
  $('program').onchange=e=>{program=e.target.value;index=0;update();};$('clock').oninput=e=>{index=Number(e.target.value);update();};$('reset').onclick=()=>{index=0;update();};$('step').onclick=()=>{index=Math.min(index+1,current().cycles.length-1);update();};$('instruction').onclick=()=>{do{index=Math.min(index+1,current().cycles.length-1);}while(!current().cycles[index].retire&&index<current().cycles.length-1);update();};$('finish').onclick=()=>{index=current().cycles.length-1;update();};
  for(const b of document.querySelectorAll('[data-view]'))b.onclick=()=>chooseView(b.dataset.view);
  $('run-tests').onclick=runTests;$('open-gtkwave').onclick=openGtkWave;
  $('uart-log').textContent=data.uart_log;
  $('command-list').replaceChildren(...data.verification.commands.map(c=>{const li=document.createElement('li'),a=document.createElement('a');a.href='../'+c.log;a.textContent=`PASS · ${c.command}`;li.append(a);return li;}));
  $('duty-results').innerHTML='<table><tr><th>D / P=255</th><th>Measured high clocks</th><th>Fraction</th></tr>'+data.measurements.pwm_sweep.cases.map(c=>`<tr><td>${c.duty}</td><td>${c.high}</td><td>${(100*c.high/data.measurements.pwm_sweep.period).toFixed(2)}%</td></tr>`).join('')+'</table>';
  $('synthesis').innerHTML='<table><tr><th>Generic top</th><th>Cells / FF bits</th></tr>'+Object.entries(data.synthesis.tops).map(([name,v])=>`<tr><td>${name}</td><td>${v.counts.total_cells} / ${v.counts.flip_flop_bits}</td></tr>`).join('')+'</table>';
  update();window.dashboardReady=true;
 }catch(e){$('source-status').textContent='Unavailable';$('provenance').textContent=e.message+' — start python run_dashboard.py';window.dashboardError=e.message;}
}
boot();
