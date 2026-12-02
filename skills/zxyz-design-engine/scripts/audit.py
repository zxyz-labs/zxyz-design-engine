#!/usr/bin/env python3
"""Capture local preview evidence. Heuristics, not a visual score."""
import argparse, json, sys
from pathlib import Path
from urllib.parse import urlsplit

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('url'); p.add_argument('--out',default='artifacts/audit'); p.add_argument('--browser-executable'); p.add_argument('--allow-remote',action='store_true')
    a=p.parse_args(); u=urlsplit(a.url)
    if u.scheme not in ('http','https') or (not a.allow_remote and u.hostname not in ('localhost','127.0.0.1','::1')): p.error('Use local HTTP(S) preview, or explicitly opt in with --allow-remote.')
    try: from playwright.sync_api import sync_playwright
    except ImportError: p.error('Install playwright and its chromium browser first.')
    out=Path(a.out);out.mkdir(parents=True,exist_ok=True); results=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=a.browser_executable)
        try:
            for label,w,h in [('desktop',1440,900),('tablet',768,1024),('mobile',390,844)]:
                context=browser.new_context(viewport={'width':w,'height':h},reduced_motion='reduce'); page=context.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
                row={'viewport':label,'width':w,'height':h}
                try:
                    response=page.goto(a.url,wait_until='load',timeout=30000)
                    page.evaluate('document.fonts.ready'); page.screenshot(path=str(out/f'{label}.png'),animations='disabled')
                    row.update(page.evaluate("""() => ({overflow: Math.max(0,document.documentElement.scrollWidth-innerWidth),brokenImages:[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.getAttribute('src')),unnamedControls:[...document.querySelectorAll('button,a[href]')].filter(e=>e.getClientRects().length && !e.innerText.trim()&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')&&!e.getAttribute('title')&&!e.querySelector('img[alt]')).length})"""))
                    row.update(status=response.status if response else None,screenshot=f'{label}.png')
                except Exception as e: row['navigationError']=str(e)
                row['pageErrors']=errors;results.append(row);context.close()
        finally: browser.close()
    report={'url':a.url,'scope':'Single page; reduced motion; basic browser heuristics, not a WCAG or aesthetic audit','results':results}
    (out/'report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return int(any(r.get('navigationError') or r.get('overflow') or r.get('brokenImages') or r.get('pageErrors') or r.get('unnamedControls') or (r.get('status') or 500)>=400 for r in results))
if __name__=='__main__': sys.exit(main())
