"""Shared shell for the AI Commons procurement deck.

Slides are 1920x1080 <section>s. Two looks:
  - AI Commons chrome (light grey, Manrope, yellow pill + underline, logo top-right)
  - Calibrate UI panels inside it (white, 3px black border, hard black shadow, Geist)

Content modules return a list of dicts: {"html": <inner html>, "notes": "..."}.
Use aic() to wrap inner content in AI Commons chrome.
Elements with class "f" are revealed one per click, in DOM order (use for build-ups).
"""
import base64, os

B = os.path.dirname(os.path.abspath(__file__))

# ---------- AI Commons palette ----------
BG = "#F6F6F6"
YELLOW = "#FCDC4D"
BLUE = "#001FFF"
CYAN = "#5AE7E7"
PINK = "#FF007A"
INK = "#000000"
MUTED = "#4D5B5E"
SANS = "Manrope,Arial,sans-serif"

# ---------- Calibrate palette ----------
CINK = "#1b1a17"
UI = "'Geist','Noto Sans Devanagari','Noto Sans Kannada',-apple-system,sans-serif"
MONO = "'IBM Plex Mono',monospace"
GREEN, GREEN_BG = "#16a34a", "#dcfce7"
RED, RED_BG = "#dc2626", "#fee2e2"
GREY = "#737373"
LINE = "#e5e5e5"


def img(name):
    p = os.path.join(B, "..", "assets", name)
    ext = name.rsplit(".", 1)[-1]
    return f"data:image/{ext};base64," + base64.b64encode(open(p, "rb").read()).decode()


# ---------- AI Commons building blocks ----------
def pill(text, bg=YELLOW, fg=INK):
    return (f'<span style="display:inline-block;align-self:flex-start;background:{bg};color:{fg};border-radius:999px;'
            f'padding:10px 24px;font:700 24px/1 {SANS};">{text}</span>')


def title(text, size=68):
    return (f'<div style="font:800 {size}px/1.12 {SANS};color:{INK};letter-spacing:-1px;max-width:1480px;">{text}</div>'
            f'<div style="width:170px;height:10px;background:{YELLOW};border-radius:5px;margin-top:6px;"></div>')


def sub(text, size=34):
    return f'<div style="font:500 {size}px/1.4 {SANS};color:{MUTED};max-width:1500px;">{text}</div>'


def card(head, body, dark=False, extra=""):
    if dark:
        return (f'<div style="flex:1;min-width:0;background:#000;color:#fff;border-radius:22px;padding:36px 38px;'
                f'box-shadow:10px 12px 0 {YELLOW};{extra}"><div style="font:800 32px/1.2 {SANS};color:{YELLOW};margin-bottom:16px;">{head}</div>'
                f'<div style="font:500 28px/1.4 {SANS};">{body}</div></div>')
    return (f'<div style="flex:1;min-width:0;background:#fff;border-radius:22px;padding:36px 38px;'
            f'box-shadow:10px 12px 0 {YELLOW};{extra}"><div style="font:800 32px/1.2 {SANS};color:{INK};margin-bottom:16px;">{head}</div>'
            f'<div style="font:500 28px/1.4 {SANS};color:#202124;">{body}</div></div>')


def hl(t):
    """highlight a word, AI Commons style"""
    return f'<b style="font-weight:800;">{t}</b>'


def building(text="What we're building"):
    return (f'<span style="display:inline-flex;align-items:center;gap:10px;background:{BLUE};color:#fff;border-radius:999px;'
            f'padding:10px 22px;font:700 22px/1 {SANS};"><span style="width:12px;height:12px;border-radius:6px;background:{CYAN};"></span>{text}</span>')


def live(text="Live demo"):
    return (f'<span style="display:inline-flex;align-items:center;gap:10px;background:{PINK};color:#fff;border-radius:999px;'
            f'padding:10px 22px;font:700 22px/1 {SANS};"><span style="width:12px;height:12px;border-radius:6px;background:#fff;"></span>{text}</span>')


def aic(inner, label="Procurement", tags="", logo=True, pad="76px 110px 70px", gap=26, bg=BG):
    """AI Commons chrome. inner is the slide body (title etc. included by caller)."""
    lg = (f'<img src="{img("aic_logo.png")}" alt="AI Commons for Global Health" '
          f'style="position:absolute;top:48px;right:70px;height:88px;">') if logo else ""
    top = ""
    if label or tags:
        top = f'<div style="display:flex;gap:14px;align-items:center;">{pill(label) if label else ""}{tags}</div>'
    return (f'<div style="position:absolute;inset:0;box-sizing:border-box;padding:{pad};display:flex;flex-direction:column;'
            f'gap:{gap}px;background:{bg};font-family:{SANS};color:{INK};">{lg}{top}{inner}</div>')


# ---------- Calibrate UI building blocks ----------
def panel(inner, extra=""):
    return (f'<div style="background:#fff;border:3px solid {CINK};border-radius:22px;box-shadow:8px 8px 0 {CINK};'
            f'overflow:hidden;font-family:{UI};color:#171717;{extra}">{inner}</div>')


def panel_bar(text, right=""):
    """window-like header row inside a panel"""
    return (f'<div style="display:flex;align-items:center;gap:14px;padding:18px 26px;border-bottom:2px solid {LINE};background:#fafafa;">'
            f'<span style="width:14px;height:14px;border-radius:7px;background:#ef4444;"></span>'
            f'<span style="width:14px;height:14px;border-radius:7px;background:#f59e0b;"></span>'
            f'<span style="width:14px;height:14px;border-radius:7px;background:#22c55e;"></span>'
            f'<span style="margin-left:10px;font:500 24px/1 {UI};color:#404040;">{text}</span>'
            f'<span style="margin-left:auto;">{right}</span></div>')


def chip(text, kind="grey"):
    c = {"pass": (GREEN, GREEN_BG), "fail": (RED, RED_BG), "grey": ("#404040", "#f5f5f5"),
         "blue": ("#1d4ed8", "#dbeafe"), "purple": ("#7c3aed", "#f3e8ff"), "amber": ("#b45309", "#fef3c7")}[kind]
    return (f'<span style="display:inline-block;align-self:flex-start;background:{c[1]};color:{c[0]};border-radius:8px;padding:6px 12px;'
            f'font:500 20px/1.1 {UI};white-space:nowrap;">{text}</span>')


def verdict(ok, word=None):
    return chip(("✓ " + (word or "Pass")) if ok else ("✕ " + (word or "Fail")), "pass" if ok else "fail")


def bubble(text, user=False, bar=None):
    bg = "#f3f3f3" if user else "#fff"
    al = "flex-end" if user else "flex-start"
    b = f"border-left:6px solid {bar};" if bar else ""
    who = "User" if user else "Agent"
    return (f'<div style="align-self:{al};display:flex;flex-direction:column;gap:8px;max-width:88%;">'
            f'<div style="align-self:{al};font:500 20px/1 {UI};color:#525252;">{who}</div>'
            f'<div style="background:{bg};border:2px solid {LINE};{b}border-radius:18px;padding:14px 20px;font:400 25px/1.4 {UI};color:#1a1a1a;">{text}</div></div>')


def blk(t):
    return (f'<span style="align-self:flex-start;background:{CINK};color:#fff;border-radius:6px;padding:5px 10px;'
            f'font:600 17px/1 {MONO};letter-spacing:1px;">{t}</span>')


# ---------- page shell ----------
def _font_faces():
    fs = os.path.join(B, "..", "node_modules/@fontsource")
    out = []
    spec = [("Manrope", "manrope", "latin", [400, 500, 600, 700, 800]),
            ("Geist", "geist", "latin", [400, 500, 600, 700]),
            ("IBM Plex Mono", "ibm-plex-mono", "latin", [400, 600]),
            ("Noto Sans Devanagari", "noto-sans-devanagari", "devanagari", [400, 500]),
            ("Noto Sans Kannada", "noto-sans-kannada", "kannada", [400, 500])]
    for fam, d, sub_, ws in spec:
        for w in ws:
            p = f"{fs}/{d}/files/{d}-{sub_}-{w}-normal.woff2"
            if not os.path.exists(p):
                continue
            data = base64.b64encode(open(p, "rb").read()).decode()
            out.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:block;"
                       f"src:url(data:font/woff2;base64,{data}) format('woff2');}}")
    return "\n".join(out)


PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
__FONTS__
html,body{margin:0;height:100%;background:#111;overflow:hidden;}
#stage{position:absolute;left:50%;top:50%;width:1920px;height:1080px;transform-origin:center center;}
section{position:absolute;inset:0;display:none;overflow:hidden;background:#F6F6F6;}
section.on{display:block;}
.f{opacity:0;transition:opacity .25s;}
.f.v{opacity:1;}
.num{position:absolute;right:46px;bottom:30px;font:600 20px/1 Manrope,sans-serif;color:#9aa1a3;z-index:5;}
#notes{position:fixed;left:0;right:0;bottom:0;background:rgba(0,0,0,.85);color:#fff;font:400 18px/1.45 Manrope,sans-serif;padding:14px 22px;display:none;z-index:20;}
#hint{position:fixed;left:12px;bottom:10px;transition:opacity 1s;color:#666;font:12px sans-serif;z-index:10;}
@media print{html,body{background:#fff;overflow:visible;height:auto}#stage{position:static;transform:none!important;width:auto;height:auto}
section{position:relative;display:block!important;width:1920px;height:1080px;page-break-after:always}.f{opacity:1}#notes,#hint{display:none!important}}
@page{size:1920px 1080px;margin:0}
</style></head><body>
<div id="stage">
__SLIDES__
</div>
<div id="notes"></div><div id="hint">← → to move · N notes · F full screen</div>
<script>
(function(){
var S=[].slice.call(document.querySelectorAll('section')),i=0,st=document.getElementById('stage'),nt=document.getElementById('notes');
function fit(){var k=Math.min(innerWidth/1920,innerHeight/1080);st.style.transform='translate(-50%,-50%) scale('+k+')';}
function frags(s){return [].slice.call(s.querySelectorAll('.f'));}
function show(n,end){i=Math.max(0,Math.min(S.length-1,n));S.forEach(function(s,k){s.classList.toggle('on',k===i);});
 frags(S[i]).forEach(function(e){e.classList.toggle('v',!!end);});nt.textContent=S[i].getAttribute('data-notes')||'';
 try{history.replaceState(null,'','#'+(i+1));}catch(e){}}
function next(){var h=frags(S[i]).filter(function(e){return !e.classList.contains('v');});if(h.length){h[0].classList.add('v');}else if(i<S.length-1){show(i+1,false);}}
function prev(){var v=frags(S[i]).filter(function(e){return e.classList.contains('v');});if(v.length){v[v.length-1].classList.remove('v');}else if(i>0){show(i-1,true);}}
addEventListener('keydown',function(e){var k=e.key;
 if(k==='ArrowRight'||k===' '||k==='PageDown'||k==='Enter'){e.preventDefault();next();}
 else if(k==='ArrowLeft'||k==='PageUp'||k==='Backspace'){e.preventDefault();prev();}
 else if(k==='n'||k==='N'){nt.style.display=nt.style.display==='block'?'none':'block';}
 else if(k==='f'||k==='F'){if(!document.fullscreenElement){document.documentElement.requestFullscreen&&document.documentElement.requestFullscreen();}else{document.exitFullscreen();}}
 else if(k==='Home'){show(0,false);}else if(k==='End'){show(S.length-1,true);}});
addEventListener('click',function(e){if(e.target.closest('a'))return;(e.clientX<innerWidth/4?prev:next)();});
addEventListener('resize',fit);fit();setTimeout(function(){var h=document.getElementById('hint');h.style.opacity=0;},4000);
var h=parseInt((location.hash||'').slice(1),10);show(isNaN(h)?0:h-1,/[?&]all/.test(location.search));
if(/[?&]all/.test(location.search)){document.querySelectorAll('.f').forEach(function(e){e.classList.add('v');});}
})();
</script></body></html>"""


def build(slides, out, page_title):
    import html as H
    secs = []
    for n, s in enumerate(slides, 1):
        num = "" if s.get("nonum") else f'<div class="num">{n}</div>'
        secs.append(f'<section data-notes="{H.escape(s.get("notes", ""), quote=True)}">{s["html"]}{num}</section>')
    page = PAGE.replace("__TITLE__", page_title).replace("__FONTS__", _font_faces()).replace("__SLIDES__", "\n".join(secs))
    open(out, "w").write(page)
    return out
