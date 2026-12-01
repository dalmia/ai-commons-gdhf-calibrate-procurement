"""Render slides of a deck HTML to PNGs (all build steps shown).
usage: python3 render.py deck.html outdir [first last]
Also reports elements that overflow the 1920x1080 slide."""
import sys, os
from playwright.sync_api import sync_playwright

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto("file://" + os.path.abspath(src) + "?all#1")
    pg.wait_for_timeout(600)
    n = pg.evaluate("document.querySelectorAll('section').length")
    a = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    z = int(sys.argv[4]) if len(sys.argv) > 4 else n
    for i in range(a, z + 1):
        pg.evaluate(f"""(()=>{{var S=document.querySelectorAll('section');S.forEach((s,k)=>s.classList.toggle('on',k=={i-1}));
            document.querySelectorAll('.f').forEach(e=>e.classList.add('v'));}})()""")
        pg.wait_for_timeout(150)
        over = pg.evaluate(f"""(()=>{{var s=document.querySelectorAll('section')[{i-1}],r=s.getBoundingClientRect(),o=[];
            s.querySelectorAll('*').forEach(e=>{{var q=e.getBoundingClientRect();if(q.width&&(q.right>r.right+1||q.bottom>r.bottom+1))o.push(e.tagName+':'+(e.textContent||'').trim().slice(0,40));
            if(e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow==='hidden'&&e.clientWidth>0)o.push('CLIP '+(e.textContent||'').trim().slice(0,40));}});return o.slice(0,6);}})()""")
        pg.screenshot(path=f"{out}/s{i:02d}.png")
        print(i, "OVERFLOW " + str(over) if over else "ok")
    b.close()
