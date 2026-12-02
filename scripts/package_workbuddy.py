#!/usr/bin/env python3
"""Build market archives without modifying portable Agent Skills."""
import argparse,json,zipfile,tempfile,shutil
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]; NAME='zxyz-design-engine'; VERSION='0.1.0'
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--email',required=True,help='Public company contact address (use .invalid for draft only)');p.add_argument('--org',default='zxyz-labs');a=p.parse_args()
if '@' not in a.email: p.error('Provide a valid public contact email')
out=ROOT/'dist';out.mkdir(exist_ok=True)
def pack(folder,target):
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(folder.rglob('*')):
            if f.is_file() and '__pycache__' not in f.parts: z.write(f,f.relative_to(folder.parent).as_posix())
def market_skill(src,dst):
    shutil.copytree(src,dst)
    md=dst/'SKILL.md';_,header,body=md.read_text(encoding='utf-8').split('---',2);m=yaml.safe_load(header)
    m.update(display_name='智序前端设计引擎',display_name_en='ZXYZ Design Engine',description_zh='面向高品质网站、AI 产品及控制台的前端设计、开发和视觉验收工作流。',description_en='A workflow for art direction, UI implementation and visual review.',version=VERSION,author='ZXYZ Labs',examples_zh=['设计高科技品牌官网','重构已有 AI 控制台','审查页面响应式和视觉问题'],examples_en=['Design a technology landing page','Redesign an AI dashboard','Audit responsive UI'])
    md.write_text('---\n'+yaml.safe_dump(m,allow_unicode=True,sort_keys=False)+'---'+body,encoding='utf-8')
with tempfile.TemporaryDirectory() as t:
    t=Path(t);skill=t/NAME;market_skill(ROOT/'skills'/NAME,skill);shutil.copy(ROOT/'LICENSE',skill/'LICENSE');pack(skill,out/f'{NAME}-skill.zip')
    expert=t/(NAME+'-expert');(expert/'.codebuddy-plugin').mkdir(parents=True);(expert/'agents').mkdir();(expert/'avatars').mkdir();(expert/'skills').mkdir();shutil.copy(ROOT/'assets/logo.png',expert/'avatars/expert.png');shutil.copy(ROOT/'LICENSE',expert/'LICENSE');shutil.copy(ROOT/'README.md',expert/'README.md');market_skill(ROOT/'skills'/NAME,expert/'skills'/NAME)
    agent=NAME+'-director';display={'en':'ZXYZ Design Engine','zh':'智序前端设计专家'};profession={'en':'Creative Frontend Director','zh':'前端创意设计总监'}
    prompts=[{'zh':'为我的产品设计一个高科技感官网，并实现可用的响应式页面。','en':'Design and build a responsive technology landing page.'},{'zh':'重构现有界面，保留业务功能并改善设计质感。','en':'Redesign my existing UI without breaking functionality.'},{'zh':'检查我的网页截图和交互，给出并验证改进方案。','en':'Audit my interface and verify improvements.'}]
    m=dict(name=NAME,version=VERSION,description='A creative frontend design and visual engineering expert.',author={'name':'ZXYZ Labs','email':a.email},agents=['./agents/'+agent+'.md'],expertType='agent',agentName=agent,skills=['./skills/'+NAME],homepage=f'https://github.com/{a.org}/{NAME}',license='MIT',displayName=display,profession=profession,displayDescription={'zh':'从创意指导、设计系统到前端实现与视觉验收，打造高品质科技官网、智能产品及专业数据控制台。','en':'Art direction, design systems, frontend implementation and evidence-based visual review.'},avatar='avatars/expert.png',categoryId='01-ProductDesign',defaultInitPrompt=prompts[0],plugin=NAME,tags=[{'zh':'前端设计','en':'Frontend Design'},{'zh':'设计系统','en':'Design System'},{'zh':'视觉验收','en':'Visual Review'}],quickPrompts=prompts)
    (expert/'.codebuddy-plugin/plugin.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
    am=dict(name=agent,description='Lead frontend art direction, implementation and visual review.',displayName=display,profession=profession,skills=[NAME]); (expert/'agents'/f'{agent}.md').write_text('---\n'+yaml.safe_dump(am,allow_unicode=True,sort_keys=False)+'---\n'+(ROOT/'skills'/NAME/'SKILL.md').read_text(encoding='utf-8').split('---',2)[2].replace('`references/','`skills/zxyz-design-engine/references/').replace('`assets/','`skills/zxyz-design-engine/assets/').replace('`scripts/','`skills/zxyz-design-engine/scripts/'),encoding='utf-8')
    pack(expert,out/f'{NAME}-expert.zip')
print('Wrote two archives to',out)
if a.email.endswith('.invalid'): print('DRAFT ONLY: replace placeholder email and repackage before submission.')
