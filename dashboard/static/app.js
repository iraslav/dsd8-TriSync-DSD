'use strict';
const $=id=>document.getElementById(id);
const hex=(n,w=2)=>Number(n).toString(16).toUpperCase().padStart(w,'0');
let data,index=0,program='ldi_add',liveSource=null,liveCycles=[],liveMode=false,livePaused=false,waveformRequest=0;
const SVG_NS='http://www.w3.org/2000/svg';
const CPU_STATES=['FETCH','EXECUTE','IO_WAIT','WRITEBACK','HALTED'];
async function loadJSON(url){const r=await fetch(url);if(!r.ok)throw Error(`${url}: HTTP ${r.status}`);return r.json();}
function current(){return data.clocks[program];}
function activeCycles(){return liveMode&&liveCycles.length?liveCycles:current().cycles;}
function chooseView(name){for(const b of document.querySelectorAll('[data-view]'))b.setAttribute('aria-selected',String(b.dataset.view===name));for(const v of document.querySelectorAll('.view'))v.classList.toggle('active',v.id===name);}
function update(){
 const all=activeCycles();if(!all.length)return;index=Math.max(0,Math.min(index,all.length-1));const r=all[index];$('clock').max=all.length-1;$('clock').value=index;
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
 const pwm=parseInt(r.pwm||'0',16);$('live-pwm').textContent=program==='interrupt_smoke'?`Live PWM A H/L ${pwm>>3&1}/${pwm>>2&1} · B H/L ${pwm>>1&1}/${pwm&1}`:'PWM outputs: run the integrated interrupt_smoke program to observe them.';
 window.dashboardState={program,index,edge:r,retired:Number($('retired').textContent),memory:Array.from(mem),mode:liveMode&&liveCycles.length?'fresh RTL run':'recorded RTL trace'};
}
async function runTests(){const b=$('run-tests'),out=$('run-output');b.disabled=true;out.textContent='Running python scripts/run_all.py …';try{const r=await fetch('/api/run_tests',{method:'POST'});const j=await r.json();if(!r.ok)throw Error(j.error||`HTTP ${r.status}`);out.textContent=`${j.success?'PASS':'FAIL'}\n${j.command}\n${j.stdout}\n${j.stderr}`;}catch(e){out.textContent='No live verdict: '+e.message;}finally{b.disabled=false;}}
async function openGtkWave(){
 const b=$('open-gtkwave'),status=$('gtkwave-status');b.disabled=true;status.className='wave-status';status.textContent='Running the real PWM RTL testbench and preparing a fresh VCD…';
 try{const r=await fetch('/api/open-gtkwave',{method:'POST'}),j=await r.json();if(!r.ok||!j.success)throw Error(j.error||`HTTP ${r.status}`);status.className='wave-status success';status.textContent=`${j.message} · ${j.waveform}`;}
 catch(e){status.className='wave-status error';status.textContent='GTKWave could not be opened: '+e.message;}
 finally{b.disabled=false;}
}
function setLiveControls(running){
 $('live-start').disabled=running;$('live-pause').disabled=!running||livePaused;
 $('live-resume').disabled=!running||!livePaused;$('live-step').disabled=!running||!livePaused;
 $('live-stop').disabled=!running;
}
function stopLive(message,keepLive=true){
 if(liveSource){liveSource.close();liveSource=null;}
 livePaused=false;liveMode=keepLive;index=keepLive&&liveCycles.length?liveCycles.length-1:0;
 if(!keepLive)liveCycles=[];setLiveControls(false);
 if(message)$('live-status').textContent=message;
 update();
}
function svgNode(name,attributes={},text){
 const node=document.createElementNS(SVG_NS,name);
 for(const [key,value]of Object.entries(attributes))node.setAttribute(key,String(value));
 if(text!==undefined)node.textContent=text;
 return node;
}
function waveformValue(value,width,name){
 if(/[xz]/i.test(value))return value.toUpperCase();
 const number=parseInt(value,2);if(Number.isNaN(number))return value.toUpperCase();
 if(name==='cpu_state')return CPU_STATES[number]||`0x${number.toString(16).toUpperCase()}`;
 if(width===1)return number?'1':'0';
 return `0x${number.toString(16).toUpperCase().padStart(Math.ceil(width/4),'0')}`;
}
function renderWaveform(result){
 const chart=$('live-waveform-chart'),card=$('live-waveform-card');
 const width=1400,left=180,right=1380,rowTop=34,rowHeight=40;
 const duration=Math.max(result.duration_ns,0.001),plotWidth=right-left;
 const height=rowTop+result.signals.length*rowHeight+38;
 const svg=svgNode('svg',{viewBox:`0 0 ${width} ${height}`,role:'img','aria-label':`Actual ${result.program} RTL waveforms over ${duration} nanoseconds`});
 svg.append(svgNode('rect',{x:0,y:0,width,height,fill:'#091720'}));
 const xAt=time=>left+Math.max(0,Math.min(duration,time))*plotWidth/duration;
 for(let i=0;i<=4;i++){
  const time=duration*i/4,x=xAt(time);
  svg.append(svgNode('line',{x1:x,y1:rowTop-10,x2:x,y2:height-28,class:'wave-grid'}));
  svg.append(svgNode('text',{x,y:height-8,class:'wave-axis-label','text-anchor':i===0?'start':i===4?'end':'middle'},`${time.toFixed(duration<10?2:1)} ns`));
 }
 result.signals.forEach((signal,index)=>{
  const y=rowTop+index*rowHeight,top=y+7,bottom=y+27,mid=(top+bottom)/2;
  svg.append(svgNode('line',{x1:0,y1:y+rowHeight-1,x2:width,y2:y+rowHeight-1,class:'wave-row-rule'}));
  svg.append(svgNode('text',{x:12,y:y+22,class:'wave-signal-label'},signal.label));
  svg.append(svgNode('title',{},`${signal.name}, ${signal.width}-bit signal from the selected RTL VCD`));
  const events=signal.events.length?signal.events:[{time_ns:0,value:'x'}];
  if(signal.width===1){
   const level=value=>value==='1'?top:value==='0'?bottom:mid;
   let current=events[0].value,d=`M ${left} ${level(current)}`;
   for(const event of events){
    const x=xAt(event.time_ns);
    if(x<=left){current=event.value;d=`M ${left} ${level(current)}`;continue;}
    d+=` H ${x.toFixed(2)} V ${level(event.value)}`;current=event.value;
   }
   d+=` H ${right}`;
   svg.append(svgNode('path',{d,class:'wave-bit'}));
  }else{
   const segments=events[0].time_ns>0?[{time_ns:0,value:'x'},...events]:events;
   for(let i=0;i<segments.length;i++){
    const start=xAt(segments[i].time_ns),end=xAt(i+1<segments.length?segments[i+1].time_ns:duration);
    if(end-start<2)continue;
    const inset=Math.min(5,(end-start)/4),value=waveformValue(segments[i].value,signal.width,signal.name);
    const points=[[start+inset,top],[end-inset,top],[end,mid],[end-inset,bottom],[start+inset,bottom],[start,mid]].map(p=>p.join(',')).join(' ');
    svg.append(svgNode('polygon',{points,class:'wave-bus'}));
    if(end-start>44)svg.append(svgNode('text',{x:(start+end)/2,y:mid+3,class:'wave-bus-value','text-anchor':'middle'},value));
   }
  }
 });
 chart.replaceChildren(svg);
 $('live-waveform-caption').textContent=`${result.program} · ${result.signals.length} actual RTL signals · ${result.duration_ns} ns · parsed from the fresh VCD`;
 card.hidden=false;
}
async function loadLiveWaveform(selectedProgram){
 const request=++waveformRequest,chart=$('live-waveform-chart');
 $('live-waveform-card').hidden=false;chart.textContent='Loading signal transitions from the generated VCD…';
 try{
  const response=await fetch('/api/waveform?program='+encodeURIComponent(selectedProgram));
  const result=await response.json();
  if(!response.ok)throw Error(result.error||`HTTP ${response.status}`);
  if(request!==waveformRequest||program!==selectedProgram)return;
  renderWaveform(result);
 }catch(error){
  if(request===waveformRequest&&program===selectedProgram)
   chart.textContent='Could not render the generated RTL waveform: '+error.message;
 }
}
function clearLiveWaveforms(){
 waveformRequest++;
 $('live-wave-links').hidden=true;
 $('live-vcd').removeAttribute('href');
 $('live-layout').removeAttribute('href');
 $('live-waveform-card').hidden=true;
 $('live-waveform-chart').replaceChildren();
 window.dashboardWaveform=null;
}
function showLiveWaveforms(message){
 const base=`/build/dashboard-live/${program}`;
 if(message.waveform!==base+'.vcd'||message.layout!==base+'.gtkw')
  throw Error('Simulator returned an unexpected waveform path');
 $('live-vcd').href=message.waveform;
 $('live-vcd').download=`${program}.vcd`;
 $('live-layout').href=message.layout;
 $('live-layout').download=`${program}.gtkw`;
 $('live-wave-links').hidden=false;
 window.dashboardWaveform={program,vcd:message.waveform,layout:message.layout};
}
function startLive(){
 if(liveSource)liveSource.close();
 clearLiveWaveforms();
 liveCycles=[];window.dashboardLiveEvents=[];liveMode=true;livePaused=false;index=0;setLiveControls(true);update();
 $('live-status').textContent='Starting a fresh Icarus RTL simulation…';
 const query=new URLSearchParams({program,pace:$('live-pace').value});
 const source=new EventSource('/api/live?'+query.toString());liveSource=source;
 source.onmessage=event=>{
  let message;try{message=JSON.parse(event.data);}catch(error){source.close();liveSource=null;setLiveControls(false);$('live-status').textContent='Invalid live simulator response: '+error.message;return;}
  if(message.type==='status'){$('live-status').textContent=message.message;return;}
  if(message.type==='cycle'){
   liveCycles.push(message);window.dashboardLiveEvents.push(message);if(!livePaused)index=liveCycles.length-1;update();
   $('live-status').textContent=`Fresh Icarus RTL execution · edge ${message.cycle} · ${message.ns} ns · ${message.state}${message.retire?' · instruction retired':''}`;
   return;
  }
  if(message.type==='complete'){
   source.close();liveSource=null;livePaused=false;setLiveControls(false);
   try{showLiveWaveforms(message);}
   catch(error){$('live-status').textContent='RTL halted, but its waveform could not be linked: '+error.message;return;}
   $('live-status').textContent=`RTL halted successfully after ${message.cycles} simulated clock edges. Actual signals are plotted below.`;
   loadLiveWaveform(program);
   return;
  }
  if(message.type==='error'){
   source.close();liveSource=null;livePaused=false;setLiveControls(false);
   $('live-status').textContent='Live RTL run failed: '+message.message;return;
  }
 };
 source.onerror=()=>{
  if(liveSource!==source)return;
  source.close();liveSource=null;livePaused=false;setLiveControls(false);
  $('live-status').textContent='Live connection ended unexpectedly. Check Icarus Verilog and whether another build is running.';
 };
}
async function boot(){
 try{
  data=await loadJSON('assets/replay.json');$('provenance').textContent=`Verified recorded Icarus baseline · ${data.revision.slice(0,7)} · ${data.captured_utc}`;$('source-status').textContent='Recorded trace ready';
  $('program').onchange=e=>{if(liveMode)stopLive('Program changed. Recorded trace selected; run fresh RTL when ready.',false);clearLiveWaveforms();program=e.target.value;index=0;update();};
  $('clock').oninput=e=>{index=Number(e.target.value);update();};$('reset').onclick=()=>{index=0;update();};$('step').onclick=()=>{index=Math.min(index+1,activeCycles().length-1);update();};$('instruction').onclick=()=>{do{index=Math.min(index+1,activeCycles().length-1);}while(!activeCycles()[index].retire&&index<activeCycles().length-1);update();};$('finish').onclick=()=>{index=activeCycles().length-1;update();};
  $('live-start').onclick=startLive;
  $('live-pause').onclick=()=>{livePaused=true;setLiveControls(true);$('live-status').textContent='Display paused; the real RTL stream is continuing and buffering edges.';};
  $('live-resume').onclick=()=>{livePaused=false;index=liveCycles.length-1;setLiveControls(true);update();};
  $('live-step').onclick=()=>{if(index<liveCycles.length-1){index++;update();}};
  $('live-stop').onclick=()=>stopLive('Live run stopped. The displayed rows are from the fresh RTL run so far.');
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
