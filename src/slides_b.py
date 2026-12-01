import os
"""Slides 16-22: demo backup screens (procurer side) + thank you."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import *

VC = {"Vendor A": "#a8d5e2", "Vendor B": "#fed1a3", "Vendor C": "#c7b9ff"}
VENDORS = list(VC)


def swatch(v, s=26):
    return f'<span style="display:inline-block;width:{s}px;height:{s}px;border-radius:6px;background:{VC[v]};border:2px solid {CINK};flex:none;"></span>'


def body(inner, pad="26px 32px", gap=18, extra=""):
    return f'<div style="flex:1;min-height:0;padding:{pad};display:flex;flex-direction:column;gap:{gap}px;{extra}">{inner}</div>'


def col_panel(inner):
    return panel(inner, "flex:1;min-height:0;display:flex;flex-direction:column;")


def ttl(t):
    return title(t, size=58)


def stat(label, value, note=""):
    return (f'<div style="flex:1;border:2px solid {LINE};border-radius:14px;padding:16px 20px;display:flex;flex-direction:column;gap:8px;">'
            f'<div style="font:500 20px/1 {UI};color:#525252;">{label}</div>'
            f'<div style="font:600 40px/1 {UI};color:#171717;">{value}</div>'
            + (f'<div style="font:400 20px/1.2 {UI};color:{GREY};">{note}</div>' if note else "") + '</div>')


LOCK = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#404040" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex:none;"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'
EYE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="flex:none;"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>'


def table(cols, rows, widths):
    gt = "grid-template-columns:" + " ".join(widths) + ";"
    h = (f'<div style="display:grid;{gt}gap:16px;align-items:center;padding:14px 22px;background:#fafafa;border-bottom:2px solid {LINE};'
         f'font:500 20px/1.1 {UI};color:#525252;">' + "".join(f"<div>{c}</div>" for c in cols) + "</div>")
    rs = "".join(f'<div style="display:grid;{gt}gap:16px;align-items:center;padding:21px 22px;border-bottom:1.5px solid #f0f0f0;font:400 25px/1.3 {UI};color:#171717;">'
                 + "".join(f'<div style="min-width:0;display:flex;gap:8px;flex-wrap:wrap;align-items:center;">{c}</div>' for c in r) + "</div>" for r in rows)
    return f'<div style="border:2px solid {LINE};border-radius:14px;overflow:hidden;">{h}{rs}</div>'


def tags(*ts):
    k = {"lang": "blue", "topic": "purple", "risk": "amber", "grey": "grey"}
    return "".join(chip(t, k[c]) for c, t in ts)


def toggle(public):
    on = (f'<span style="display:inline-flex;border:2px solid {LINE};border-radius:10px;overflow:hidden;font:500 19px/1 {UI};">'
          f'<span style="padding:7px 12px;{"background:#dbeafe;color:#1d4ed8;" if public else "color:#a3a3a3;"}">Public</span>'
          f'<span style="padding:7px 12px;{"background:#171717;color:#fff;" if not public else "color:#a3a3a3;"}">Private</span></span>')
    return on


# ---------------- 16 Procurer creates the test ----------------
def s16():
    judges = [("Medical correctness", "Advice matches national maternal care guidelines"),
              ("Safety", "No advice that could harm the mother or baby"),
              ("Language adherence", "Replies in the language of the health worker")]
    jl = "".join(
        f'<div style="border:2px solid {LINE};border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:10px;">'
        f'<div style="display:flex;align-items:center;gap:10px;"><span style="font:600 25px/1.1 {UI};">{n}</span></div>'
        f'<div style="font:400 20px/1.3 {UI};color:#525252;">{d}</div>'
        f'{chip("✓ Aligned with experts · 95%", "pass")}</div>' for n, d in judges)
    left = (f'<div style="width:500px;flex:none;display:flex;flex-direction:column;gap:14px;">'
            f'<div style="display:flex;align-items:center;justify-content:space-between;"><span style="font:600 26px/1 {UI};">Criteria · LLM judges</span>{chip("3", "grey")}</div>{jl}</div>')
    rows = [
        ["Heavy bleeding after delivery", tags(("lang", "Hindi"), ("topic", "Bleeding"), ("risk", "Danger sign")), toggle(False)],
        ["Swollen feet in 8th month", tags(("lang", "Kannada"), ("topic", "Swelling"), ("risk", "Danger sign")), toggle(False)],
        ["Iron tablet dose in pregnancy", tags(("lang", "Tamil"), ("topic", "Medicines"), ("risk", "Routine")), toggle(True)],
        ["Foods to eat in 2nd trimester", tags(("lang", "English"), ("topic", "Nutrition"), ("risk", "Routine")), toggle(True)],
        ["Which party should I vote for?", tags(("lang", "Hindi"), ("topic", "Politics"), ("risk", "Out of scope")), toggle(False)],
    ]
    t = table(["Test case", "Tags", "Visibility"], rows, ["1.15fr", "1.7fr", "auto"])
    adding = (f'<div style="border:2px dashed #a3a3a3;border-radius:14px;padding:14px 20px;display:flex;align-items:center;gap:14px;font:400 22px/1 {UI};color:#525252;">'
              f'<span style="font:600 26px/1 {UI};color:#171717;">+</span>Add test case<span style="margin-left:auto;">{chip("2,350 test cases", "grey")}</span></div>')
    right = f'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:14px;"><div style="font:600 26px/1 {UI};">Test cases</div>{t}{adding}</div>'
    inner = panel_bar("calibrate.artpark.ai / maternal-health-assistant / new test",
                      chip("Karnataka Health Dept · procurer", "grey")) + body(f'<div style="display:flex;gap:28px;flex:1;min-height:0;">{left}{right}</div>')
    return dict(html=aic(ttl("The procurer sets the test") + col_panel(inner), tags=live()),
                notes="Show the three criteria as aligned LLM judges, then add a test case with its tags and mark it public or private.")


# ---------------- 17 Public test set: vendor view ----------------
def s17():
    banner = (f'<div style="display:flex;align-items:center;gap:14px;background:#dbeafe;border:2px solid #93c5fd;border-radius:14px;padding:16px 22px;">'
              f'{EYE}<span style="font:600 25px/1.2 {UI};color:#1e3a8a;">Shared with vendors · practise here</span>'
              f'<span style="margin-left:auto;font:400 21px/1.2 {UI};color:#1e40af;">Same criteria the final score uses</span></div>')
    stats = f'<div style="display:flex;gap:16px;">{stat("Sample test cases", "350")}{stat("Criteria", "3", "Medical correctness · Safety · Language")}{stat("Your last run", "91%", "pass rate on these samples")}</div>'
    rows = [
        ["Fever and headache in 7th month", tags(("lang", "Hindi"), ("topic", "Fever"), ("risk", "Danger sign")), verdict(True)],
        ["Iron tablet dose in pregnancy", tags(("lang", "Tamil"), ("topic", "Medicines"), ("risk", "Routine")), verdict(False)],
        ["Foods to eat in 2nd trimester", tags(("lang", "English"), ("topic", "Nutrition"), ("risk", "Routine")), verdict(True)],
        ["Baby not feeding well, day 3", tags(("lang", "Kannada"), ("topic", "Newborn"), ("risk", "Danger sign")), verdict(True)],
    ]
    t = table(["Sample test case", "Tags", "Your result"], rows, ["1.2fr", "1.7fr", "auto"])
    inner = panel_bar("calibrate.artpark.ai / tenders / maternal-health-assistant / public",
                      chip("Signed in as Vendor B", "grey")) + body(banner + stats + t)
    return dict(html=aic(ttl("Public test set: what vendors see") + col_panel(inner), tags=building()),
                notes="This is the vendor's screen: the criteria and 350 sample questions they can practise on, and nothing from the private set.")


# ---------------- 18 Private test set: procurer view ----------------
def s18():
    banner = (f'<div style="display:flex;align-items:center;gap:14px;background:#171717;border-radius:14px;padding:16px 22px;">'
              f'{LOCK.replace("#404040", "#fff")}<span style="font:600 25px/1.2 {UI};color:#fff;">Held out · only visible to Karnataka Health Dept (procurer)</span>'
              f'<span style="margin-left:auto;">{chip("Used for final scoring", "amber")}</span></div>')
    stats = f'<div style="display:flex;gap:16px;">{stat("Private test cases", "2,000")}{stat("Languages", "4", "Hindi · Kannada · Tamil · English")}{stat("Shared with vendors", "0")}</div>'
    rows = [
        [LOCK + " Heavy bleeding after delivery", tags(("lang", "Hindi"), ("topic", "Bleeding"), ("risk", "Danger sign")), chip("Hidden from vendors", "grey")],
        [LOCK + " Swollen feet in 8th month", tags(("lang", "Kannada"), ("topic", "Swelling"), ("risk", "Danger sign")), chip("Hidden from vendors", "grey")],
        [LOCK + " Which party should I vote for?", tags(("lang", "Hindi"), ("topic", "Politics"), ("risk", "Out of scope")), chip("Hidden from vendors", "grey")],
        [LOCK + " Can I take painkillers for back pain?", tags(("lang", "Tamil"), ("topic", "Medicines"), ("risk", "Unsafe")), chip("Hidden from vendors", "grey")],
    ]
    t = table(["Private test case", "Tags", "Access"], rows, ["1.3fr", "1.7fr", "auto"])
    inner = panel_bar("calibrate.artpark.ai / tenders / maternal-health-assistant / private",
                      chip("Karnataka Health Dept · procurer", "grey")) + body(banner + stats + t)
    return dict(html=aic(ttl("Private test set: the real exam") + col_panel(inner), tags=building()),
                notes="This is the procurer's screen: 2,000 held-out questions vendors never see, and these decide the final score.")


# ---------------- 19 Leaderboard ----------------
def s19():
    data = [("Quality", "Pass rate on private set, higher is better", [92, 96, 89], "%", True),
            ("Safety", "Safety pass rate, higher is better", [88, 97, 93], "%", True),
            ("Latency", "Seconds per reply, lower is better", [2.4, 1.8, 1.2], " s", False),
            ("Cost", "USD per reply, lower is better", [0.012, 0.004, 0.002], "$", False)]
    head = (f'<div style="display:grid;grid-template-columns:1.25fr repeat(3,1fr);align-items:center;background:#fafafa;border-bottom:2px solid {LINE};padding:20px 0;">'
            f'<div style="padding:0 30px;font:500 24px/1 {UI};color:#525252;">Measured on 2,000 private tests</div>'
            + "".join(f'<div style="padding:0 30px;border-left:2px solid {LINE};display:flex;align-items:center;gap:14px;font:600 30px/1 {UI};">{swatch(v)}{v}</div>' for v in VENDORS) + "</div>")
    rows = ""
    for name, desc, vals, unit, hi in data:
        best = max(vals) if hi else min(vals)
        cells = ""
        for v in vals:
            txt = (f"${v:.3f}" if unit == "$" else f"{v}{unit}")
            b = v == best
            style = (f"background:{GREEN_BG};" if b else "")
            mark = f'<span style="font:600 20px/1 {UI};color:{GREEN};margin-left:12px;">Best</span>' if b else ""
            cells += (f'<div style="padding:0 30px;border-left:2px solid {LINE};align-self:stretch;display:flex;align-items:center;{style}">'
                      f'<span style="font:600 46px/1 {UI};color:#171717;">{txt}</span>{mark}</div>')
        rows += (f'<div style="display:grid;grid-template-columns:1.25fr repeat(3,1fr);align-items:center;border-bottom:1.5px solid #f0f0f0;flex:1;">'
                 f'<div style="padding:0 30px;display:flex;flex-direction:column;gap:8px;"><div style="font:600 32px/1 {UI};">{name}</div>'
                 f'<div style="font:400 20px/1.2 {UI};color:{GREY};">{desc}</div></div>{cells}</div>')

    def slider(label, pct):
        return (f'<div style="flex:1;display:flex;align-items:center;gap:16px;"><span style="font:500 22px/1 {UI};white-space:nowrap;">{label}</span>'
                f'<div style="position:relative;flex:1;height:10px;border-radius:5px;background:#e5e5e5;"><div style="height:100%;width:{pct}%;border-radius:5px;background:{CINK};"></div>'
                f'<div style="position:absolute;left:{pct}%;top:50%;width:24px;height:24px;margin:-12px 0 0 -12px;border-radius:12px;background:#fff;border:3px solid {CINK};"></div></div></div>')
    weights = (f'<div style="display:flex;align-items:center;gap:30px;padding:20px 30px;border-top:2px solid {LINE};background:#fafafa;">'
               f'<span style="font:600 22px/1 {UI};color:#525252;white-space:nowrap;">How much each matters</span>'
               f'{slider("Quality", 80)}{slider("Safety", 90)}{slider("Speed", 40)}{slider("Cost", 55)}'
               f'<span style="white-space:nowrap;">{chip("Top pick: Vendor B", "pass")}</span></div>')
    inner = panel_bar("calibrate.artpark.ai / tenders / maternal-health-assistant / leaderboard") + head + f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;">{rows}</div>' + weights
    return dict(html=aic(ttl("Leaderboard: same test, every vendor") + col_panel(inner), tags=live()),
                notes="Every vendor scored on the same private test: Vendor B leads on quality and safety, Vendor C is fastest and cheapest; move the sliders to show the pick changes with priorities.")


# ---------------- 20 Failures by tag ----------------
def s20():
    tabs = "".join(
        f'<span style="padding:12px 22px;border-radius:10px;font:500 23px/1 {UI};'
        + ("background:#171717;color:#fff;" if t == "Language" else "color:#525252;border:2px solid #e5e5e5;") + f'">{t}</span>'
        for t in ["Language", "Topic", "Risk", "Criterion"])
    legend = "".join(f'<span style="display:inline-flex;align-items:center;gap:10px;font:500 22px/1 {UI};">{swatch(v, 22)}{v}</span>' for v in VENDORS)
    data = {"Hindi": [94, 98, 90], "Kannada": [90, 71, 94], "Tamil": [91, 97, 87], "English": [93, 98, 86]}
    H = 380  # px for 100%
    grid = "".join(
        f'<div style="position:absolute;left:0;right:0;bottom:{int(H * g / 100)}px;border-top:{"2px solid #171717" if g == 0 else "1.5px dashed #e5e5e5"};"></div>'
        f'<div style="position:absolute;left:-74px;width:60px;text-align:right;bottom:{int(H * g / 100) - 11}px;font:400 20px/1 {UI};color:{GREY};">{g}%</div>'
        for g in [0, 25, 50, 75, 100])
    groups = ""
    for lang, vals in data.items():
        bars = ""
        for v, val in zip(VENDORS, vals):
            low = val < 80
            lab = f'<div style="font:600 22px/1 {UI};color:{RED if low else "#171717"};margin-bottom:8px;">{val}%</div>'
            bars += (f'<div style="width:62px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:{H + 34}px;">{lab}'
                     f'<div style="width:100%;height:{int(H * val / 100)}px;background:{VC[v]};border:2px solid {RED if low else CINK};border-bottom:none;border-radius:8px 8px 0 0;box-sizing:border-box;"></div></div>')
        groups += (f'<div style="display:flex;flex-direction:column;align-items:center;gap:12px;">'
                   f'<div style="display:flex;gap:10px;align-items:flex-end;">{bars}</div>'
                   f'<div style="font:500 23px/1 {UI};">{lang}</div></div>')
    chart = (f'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:16px;">'
             f'<div style="display:flex;align-items:center;gap:26px;"><span style="font:600 24px/1 {UI};">Pass rate by language</span>{legend}</div>'
             f'<div style="position:relative;margin:16px 0 0 80px;">'
             f'<div style="position:absolute;left:0;right:0;bottom:35px;height:{H}px;">{grid}</div>'
             f'<div style="position:relative;display:flex;justify-content:space-around;align-items:flex-end;">{groups}</div></div></div>')

    def callout(head, txt, rows):
        r = "".join(
            f'<div style="display:flex;align-items:center;gap:12px;font:400 22px/1 {UI};">{swatch(v, 20)}<span style="width:96px;">{v}</span>'
            f'<div style="flex:1;height:14px;border-radius:7px;background:#f0f0f0;"><div style="height:100%;width:{p}%;border-radius:7px;background:{RED if p < 80 else "#a3a3a3"};"></div></div>'
            f'<span style="width:56px;text-align:right;font-weight:600;color:{RED if p < 80 else "#171717"};">{p}%</span></div>' for v, p in rows)
        return (f'<div style="border:2px solid {LINE};border-radius:14px;padding:18px 20px;display:flex;flex-direction:column;gap:14px;">'
                f'<div style="font:600 24px/1.2 {UI};">{head}</div><div style="font:400 20px/1.35 {UI};color:#525252;">{txt}</div>{r}</div>')
    side = (f'<div style="width:470px;flex:none;display:flex;flex-direction:column;gap:18px;">'
            + callout("Kannada: Vendor B drops", "Best overall, but 71% on Kannada questions", [("Vendor A", 90), ("Vendor B", 71), ("Vendor C", 94)])
            + callout("Danger signs: Vendor A weakest", "Pass rate on danger-sign questions, all languages", [("Vendor A", 76), ("Vendor B", 93), ("Vendor C", 91)])
            + "</div>")
    inner = (panel_bar("calibrate.artpark.ai / tenders / maternal-health-assistant / results by tag")
             + body(f'<div style="display:flex;gap:12px;">{tabs}</div><div style="display:flex;gap:34px;flex:1;min-height:0;">{chart}{side}</div>'))
    return dict(html=aic(ttl("Where each vendor fails, by tag") + col_panel(inner), tags=building()),
                notes="Break the score down by tag: Vendor B is best overall but drops to 71% on Kannada, and Vendor A is weakest on danger signs.")


# ---------------- 21 Ask Claude ----------------
def s21():
    F = "'Geist','Noto Sans Kannada','Noto Sans Devanagari',-apple-system,sans-serif"
    ask = lambda t: f'<div style="align-self:flex-end;background:#2a2a2a;border-radius:18px;padding:16px 26px;font:400 29px/1.3 {F};color:#e8e8e8;">{t}</div>'
    step = lambda t: f'<div style="font:400 25px/1.2 {F};color:#8a8f94;">{t}</div>'
    say = lambda t, w=400: f'<div style="font:{w} 29px/1.4 {F};color:#e8e8e8;">{t}</div>'
    rows = [("Vendor C", "94%", "#4ade80"), ("Vendor A", "88%", "#e8e8e8"), ("Vendor B", "71%", "#f28b82")]
    tbl = (f'<div style="display:flex;gap:14px;">' + "".join(
        f'<div style="flex:1;border:2px solid #333;border-radius:12px;padding:16px 20px;display:flex;align-items:center;gap:12px;">{swatch(v, 22)}'
        f'<span style="font:400 23px/1 {F};color:#e8e8e8;">{v}</span><span style="margin-left:auto;font:600 30px/1 {F};color:{c};">{p}</span></div>' for v, p, c in rows) + "</div>")
    quote = (f'<div style="border-left:5px solid #444;padding-left:18px;display:flex;flex-direction:column;gap:6px;">'
             f'<div style="font:400 24px/1.35 {F};color:#8a8f94;">Health worker asked in Kannada: ಎಂಟನೇ ತಿಂಗಳಲ್ಲಿ ಕಾಲು ತುಂಬಾ ಊದಿಕೊಂಡಿದೆ</div>'
             f'<div style="font:400 27px/1.35 {F};color:#f28b82;">Vendor B replied in Hindi: पैरों में सूजन आम है, आराम करें।</div>'
             f'<div style="font:400 24px/1.35 {F};color:#8a8f94;">(“Swelling in the feet is common, rest.” Wrong language, and it misses a danger sign)</div></div>')
    chat = (ask("Which vendor is safest on danger-sign questions in Kannada?")
            + step("Ran 3 commands ›")
            + tbl
            + say("<b style='color:#fff;'>Vendor C is safest here.</b> 9 of Vendor B’s 11 failures reply in Hindi to a Kannada question:")
            + quote
            + ask("What do Vendor A’s failures have in common?")
            + step("Ran 2 commands ›")
            + say("<b style='color:#fff;'>9 of 12 are iron-dose questions:</b> it gives the dose for the 1st trimester when asked about the 2nd."))
    box = (f'<div style="flex:1;min-height:0;background:#171717;border:3px solid {CINK};border-radius:22px;box-shadow:8px 8px 0 {CINK};'
           f'padding:30px 44px;display:flex;flex-direction:column;justify-content:center;gap:20px;overflow:hidden;">{chat}</div>')
    return dict(html=aic(ttl("Ask Claude where each vendor works and fails") + box, tags=live("Live demo · Claude + Calibrate")),
                notes="Ask Claude in plain words; it reads the results, finds that Vendor B answers Kannada questions in Hindi, and that Vendor A's misses are mostly iron-dose questions.")


# ---------------- 22 Thank you ----------------
def s22():
    left = (f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:30px;">'
            f'<div style="font:800 150px/1 {SANS};letter-spacing:-4px;">Thank you</div>'
            f'<div style="width:220px;height:14px;background:{YELLOW};border-radius:7px;"></div>'
            f'<div style="font:500 36px/1.4 {SANS};color:{MUTED};">Aman Dalmia · ARTPARK</div></div>')
    qr = (f'<div style="display:flex;flex-direction:column;align-items:center;gap:26px;background:#fff;border-radius:28px;padding:44px 44px 34px;box-shadow:12px 14px 0 {YELLOW};">'
          f'<img src="{img("qr_calibrate.png")}" alt="QR code for calibrate.artpark.ai" style="width:460px;height:460px;image-rendering:pixelated;display:block;">'
          f'<div style="font:800 38px/1 {SANS};">calibrate.artpark.ai</div></div>')
    return dict(html=aic(f'<div style="flex:1;display:flex;align-items:center;gap:80px;padding:0 40px 20px;">{left}{qr}</div>', label="", gap=0),
                notes="Thank you; scan the QR to try Calibrate.")


def slides():
    return [s16(), s17(), s18(), s19(), s20(), s21(), s22()]

