#!/usr/bin/env python3
"""Replay historical negative controls in build/, without touching the checkout."""
import re
import subprocess

from build_evidence import ROOT, DATA, put, require
from run_wave import tool
from windows_path import repository_path


def blob(root, revision, name, work):
    data=subprocess.check_output(['git','show',revision+':'+name],cwd=ROOT)
    dest=work/name.split('/')[-1]; (root/dest).write_bytes(data)
    return dest


def main():
    record=[]
    with repository_path(ROOT) as root:
        from pathlib import Path
        work=Path('build/negative-controls'); (root/work).mkdir(parents=True,exist_ok=True)
        def run(args):
            p=subprocess.run(args,cwd=root,capture_output=True,text=True,timeout=30)
            return p.returncode,p.stdout+p.stderr
        for top,rev,substitute,expected in [
                ('tb_alu_example','4c5c52e',None,'syntax error'),
                ('tb_cpu_handshake','6328113','dsd8_cpu.v','IN accepted A6 but wrote de'),
                ('tb_io_bus','6328113','io_bus.v','idle bus acknowledged without a request'),
                ('tb_alu_random','073d18b',None,'Opcode Coverage:')]:
            bench=blob(root,rev,'tb/'+top+'.v',work)
            sources=[p.relative_to(root) for p in sorted((root/'rtl').glob('*.v')) if p.name!=substitute]
            if substitute: sources.append(blob(root,'073d18b','rtl/'+substitute,work))
            binary=work/(top+'.vvp'); code,log=run([tool(root,'iverilog'),'-g2012','-s',top,'-o',binary,*sources,bench])
            if top=='tb_alu_example': require(code!=0,'expected historical compile rejection')
            else:
                require(code==0,log); code,log=run([tool(root,'vvp'),binary])
            require(expected in log,top+' failure signature missing: '+log)
            prefix=f'{top} @ {rev}'+(f', {substitute} @ 073d18b' if substitute else '')
            record.append(f'--- {prefix} | exit={code} ---\n'+log.strip())
            if top=='tb_alu_random':
                total=sum(map(int,re.findall(r'\(0x[4-B]\): (\d+) hits',log)))
                require(0<total<12000,'expected incomplete historical random coverage')
                record.append(f'Opcode hits summed: {total} / 12000 random trials.\n')
    DATA.mkdir(parents=True,exist_ok=True); put(DATA/'negative-controls.txt','\n'.join(s.rstrip() for s in '\n'.join(record).splitlines())+'\n')
    print('Historical compile, handshake, idle-ready and random-bin failure signatures observed.')


if __name__=='__main__': main()
