"""Offline consistency check. Trust the release source before running this file."""
from pathlib import Path
import json, hashlib, sys
root=Path(__file__).resolve().parent
def require(ok,reason):
    if not ok: raise SystemExit(reason)
def load(f): return json.loads((root/f).read_text(encoding='utf-8'))
name='agentic-developer'
p=Path('plugins')/name
skills={'grounded-autonomy','architectural-regrounding','architectural-reconciliation'}
allowed={p/'README.md',p/'plugin.json',p/'.claude-plugin/plugin.json',p/'.codex-plugin/plugin.json'}
for skill in skills:
    for f in ('SKILL.md','references/example.md','agents/openai.yaml'):
        allowed.add(p/'skills'/skill/f)
    skilltext=(root/p/'skills'/skill/'SKILL.md').read_text(encoding='utf-8')
    require(skilltext.startswith('---\nname: '+skill+'\n'),'Skill identity mismatch')
allowed.update({Path('.agents/plugins/marketplace.json'),Path('.claude-plugin/marketplace.json'),Path('README.md'),Path('verify.py')})
for f in root.rglob('*'):
    rel=f.relative_to(root)
    if rel.parts[0]=='.git': continue
    require(not f.is_symlink(),'Unexpected symlink '+str(rel))
    if f.is_file(): require(rel in allowed or str(rel)=='SHA256SUMS','Unexpected file '+str(rel))
hashes={}
for line in (root/'SHA256SUMS').read_text().splitlines():
    digest,key=line.split('  ',1)
    require(key not in hashes,'Duplicate checksum')
    hashes[key]=digest
require(set(hashes)=={f.as_posix() for f in allowed},'File list mismatch')
for f in allowed:
    require(hashlib.sha256((root/f).read_bytes()).hexdigest()==hashes[f.as_posix()],'Changed file '+str(f))
main=load(p/'plugin.json')
for f in [p/'.claude-plugin/plugin.json',p/'.codex-plugin/plugin.json']:
    other=load(f)
    require(all(other[k]==main[k] for k in ['name','version','author','description']),'Metadata mismatch')
for f in [p/'plugin.json',p/'.claude-plugin/plugin.json',p/'.codex-plugin/plugin.json']:
    obj=load(f)
    require(set(obj)<={'$schema','name','version','author','description','homepage','extensions','skills','interface'},'Unexpected plugin property')
require(set(main['extensions'])=={'com.openai'} and set(main['extensions']['com.openai'])=={'interface'},'Unexpected extensions')
a=load('.agents/plugins/marketplace.json')
b=load('.claude-plugin/marketplace.json')
require(a['name']==b['name']=='threedeep-skills','Marketplace mismatch')
for market in (a,b):
    require(len(market['plugins'])==1 and market['plugins'][0]['name']==main['name']==name,'Plugin identity mismatch')
require(a['plugins'][0]['source']==dict(source='local',path='./'+p.as_posix()) and a['plugins'][0]['policy']['installation']=='AVAILABLE','Expected opt-in local source')
require(b['plugins'][0]['source']=='./'+p.as_posix() and b['plugins'][0]['version']==main['version'],'Claude source mismatch')
print('Verified',len(allowed),'files, three skills and two opt-in marketplace records.')
