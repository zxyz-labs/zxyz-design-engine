#!/usr/bin/env python3
"""Validate portable SKILL manifests and generated WorkBuddy packages."""
from pathlib import Path,PurePosixPath
import re,json,zipfile,sys
import yaml
ROOT=Path(__file__).resolve().parents[1]
def metadata(text):
    assert text.startswith('---\n'), 'missing YAML frontmatter'
    return yaml.safe_load(text.split('---',2)[1])
def validate_skill(text,name):
    m=metadata(text);assert m['name']==name;assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) and len(name)<=64
    assert isinstance(m['description'],str) and 0<len(m['description'])<=1024
    assert len(text.splitlines())<500
for f in (ROOT/'skills').glob('*/SKILL.md'):
    validate_skill(f.read_text(encoding='utf-8'),f.parent.name)
    for ref in re.findall(r'`((?:references|assets|scripts)/[^` ]+)`',f.read_text(encoding='utf-8')):
        assert (f.parent/ref).exists(),(f,ref)
    print('OK skill',f.parent.name)
for z in sorted((ROOT/'dist').glob('*.zip')):
    with zipfile.ZipFile(z) as f:
        names=set(f.namelist());assert all(not PurePosixPath(n).is_absolute() and '..' not in PurePosixPath(n).parts for n in names)
        # archives contain exactly one package directory
        roots={PurePosixPath(n).parts[0] for n in names};assert len(roots)==1; prefix=roots.pop()+'/'
        if prefix+'.codebuddy-plugin/plugin.json' in names:
            m=json.loads(f.read(prefix+'.codebuddy-plugin/plugin.json'))
            for k in ('name','version','description','author','agents','expertType','agentName','displayName','profession','displayDescription','avatar','categoryId','defaultInitPrompt','plugin','tags','quickPrompts'): assert k in m,k
            assert m['name']==m['plugin'] and m['expertType']=='agent'
            assert len(m['tags'])==len(m['quickPrompts'])==3 and m['quickPrompts'][0]==m['defaultInitPrompt']
            assert 40<=len(m['displayDescription']['zh'])<=50
            assert m['author']['email'] and '@' in m['author']['email']
            assert prefix+m['avatar'] in names and len(f.read(prefix+m['avatar']))<=500*1024
            agent=metadata(f.read(prefix+m['agents'][0].removeprefix('./')).decode());assert agent['name']==m['agentName']
            for s in m['skills']: assert prefix+s.removeprefix('./')+'/SKILL.md' in names
        else:
            m=metadata(f.read(prefix+'SKILL.md').decode())
            for k in ('name','display_name','display_name_en','description','description_zh','description_en','version','author'): assert k in m,k
        print('OK package',z.name)
