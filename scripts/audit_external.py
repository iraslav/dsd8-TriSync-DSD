#!/usr/bin/env python3
"""Read-only public repository survey and provenance for the reviewed peer bench."""
from datetime import date
import hashlib
import json
from urllib.request import Request, urlopen

from build_evidence import ROOT, DATA, dump, put, require

REPOS = ['DSD8-gates_of_dispair','DSD8-HAQ','dsd8-CarryON','DSD8-Debuggers',
         'dsd8-SSJ','dsd8-Circuit_crafters','dsd8-Bitbuilders','dsd8-Builders','dsd8-israr']


def fetch(url):
    with urlopen(Request(url,headers={'User-Agent':'TrySync-evidence-audit/1.0'}),timeout=30) as r:
        return r.read()


def api(path):
    return json.loads(fetch('https://api.github.com/'+path))


def main():
    records=[]
    for name in REPOS:
        repo='iraslav/'+name
        try:
            commit=api('repos/'+repo+'/commits/HEAD')['sha']
            tree=api('repos/'+repo+'/git/trees/'+commit+'?recursive=1')
            require(not tree.get('truncated'),repo+' truncated tree')
            files=[r['path'] for r in tree['tree'] if r['type']=='blob']
            readme=fetch(f'https://raw.githubusercontent.com/{repo}/{commit}/README.md').decode('utf-8-sig')
            headings=[line for line in readme.splitlines() if line.startswith('#')]
            row=dict(repo=repo,commit=commit,date=date.today().isoformat(),files=files,
                     readme_sha256=hashlib.sha256(readme.encode()).hexdigest(),readme_headings=headings,status='INSPECTED')
            records.append(row)
            print(repo,commit[:12],len(files),'files')
        except Exception as exc:
            records.append(dict(repo=repo,status='BLOCKED',detail=str(exc)))
            print(repo,'BLOCKED',str(exc))
    dump(DATA/'external-repositories.json',records)
    # This bench has been read and reviewed: flags_reg only, no fixtures,
    # no external commands, independent clocked model and explicit verdict.
    peer=next(r for r in records if r['repo']=='iraslav/DSD8-HAQ')
    require(peer['status']=='INSPECTED','peer provenance unavailable')
    url=f"https://raw.githubusercontent.com/{peer['repo']}/{peer['commit']}/tb/tb_flags_reg.v"
    raw=fetch(url)
    local=ROOT/'tests/partner/haq_flags.v'
    require(raw.decode('utf-8').replace('\r\n','\n')==local.read_text(encoding='utf-8'),
            'reviewed local peer source diverges from pinned original')
    result=json.loads((ROOT/'build/partner/result.json').read_text(encoding='utf-8'))
    require(result['source']=='haq_flags.v' and result['sha256']==hashlib.sha256(local.read_bytes()).hexdigest(),
            'rerun reviewed peer bench before archiving')
    result.update(upstream_url=url,upstream_commit=peer['commit'],upstream_sha256=hashlib.sha256(raw).hexdigest(),
                  date=date.today().isoformat(),scope='flags_reg only: five directed checks and 3000 random cycles',
                  modifications='None to Verilog content; repository path renamed; line endings may be normalized.',
                  review='Named-port interface matches. Reset/stimulus settle before checking; random loop drives on negedge. No file dependencies or external commands.')
    dump(DATA/'partner-haq-flags.json',result)
    put(DATA/'partner-haq-flags.log',result.get('log',result.get('detail','')))
    print('Peer result archived:',result['status'])


if __name__=='__main__':
    main()
