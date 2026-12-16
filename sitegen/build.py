#!/usr/bin/env python3
"""Builds The Healthier Choice Recovery inner pages into ../site/ and refreshes the shared header and
footer on the homepage. Standard library only.

    python3 sitegen/build.py

Writes:
  site/<path>/index.html   one per page in content.py
  site/index.html          the homepage, from home.py, with the shared header and footer
  sitegen/home.json        the homepage content, shaped as the Sanity `homePage` document
  sitegen/pages.json       the same content, shaped as Sanity `page` documents
  sitegen/pages.ndjson     the same, for `npx sanity dataset import sitegen/pages.ndjson production --replace`
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C  # noqa: E402
import expand  # noqa: E402
import tools  # noqa: E402
import art  # noqa: E402
import home  # noqa: E402

expand.apply(C.PAGES)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
BY = {p["path"]: p for p in C.PAGES}
YEAR = 2026

e = html.escape

CTAGS = C.ATAGS

def rel(prefix, path):
    if path.startswith(("http", "tel:", "mailto:", "#")):
        return path
    return (prefix + path) or "./"


def fill(s, prefix):
    return s.replace("{r}", prefix)


# ─────────────── menu (shared by every page, including the homepage) ───────────────
def mlink(prefix, path, sub=True):
    p = BY[path]
    s = f"<span>{e(p['summary'])}</span>" if sub else ""
    return f'<li><a href="{rel(prefix, path)}" data-p="{path}"><b>{e(p["nav"])}</b>{s}</a></li>'


def menu(prefix, cur_section):
    A, T = C.ADM
    def col(title, paths, sub=True, cls=""):
        return f'<div class="mm-col {cls}"><p class="mm-h">{title}</p><ul>{"".join(mlink(prefix, x, sub) for x in paths)}</ul></div>'
    subs = [p["path"] for p in C.PAGES if p.get("group") in ("Substances", "Opioids", "Prescription drugs", "Stimulants", "Other")]
    panels = [
        ("care", "Treatment", "treatment-programs/", "All programs", "Day and outpatient care, <span>built around your life.</span>",
         col("Levels of care", C.LEVELS) + col("Support", C.SUPPORT, False) + col("Therapies", C.THERAPIES[:6] + ["therapies/"], False) +
         f'<div class="mm-feat"><p class="mm-h">Not sure where to start?</p><p>Admissions will ask a few questions and recommend a level of care.</p><a class="mm-num" href="{T}">{A}</a><a class="mm-more" href="{rel(prefix, "admissions/")}">How admissions works <svg><use href="#arr"/></svg></a></div>'),
        ("treat", "Addictions", "addictions/", "All addictions", "Whatever you use, <span>we can help.</span>",
         f'<div class="mm-col mm-wide"><p class="mm-h">Substances we treat</p><ul class="mm-2">{"".join(mlink(prefix, x, False) for x in subs)}</ul></div>' +
         col("Treated together", ["dual-diagnosis-treatment/", "medication-assisted-treatment/"], False) +
         '<div class="mm-feat mm-crisis"><p class="mm-h">In crisis right now?</p><p>Call <a href="tel:911">911</a> or go to your nearest Emergency Department. For a mental health or substance use crisis, call or text <a href="tel:988">988</a>.</p></div>'),
        ("about", "About", "about-us/", "About us", "Progress, <span>not punishment.</span>",
         col("Who we are", ["about-us/", "harm-reduction-model/", "licensing-and-accreditation/"]) +
         col("Getting started", ["admissions/", "insurance-coverage/", "faqs/", "contact/"]) +
         f'<a class="mm-photo" href="{rel(prefix, "harm-reduction-model/")}">{art.scene("menu-about", mood="dawn")}<span><small>Our approach</small><b>Every step counts</b></span></a>'),
    ]
    sec_of = {"care": ("Programs", "Therapies"), "treat": ("Addictions",), "about": ("About",)}
    items = []
    for key, label, idx, idx_label, ttl, body in panels:
        on = ' class="mm-btn on"' if cur_section in sec_of[key] else ' class="mm-btn"'
        items.append(
            f'<li><button{on} aria-expanded="false" aria-controls="mm-{key}">{label}<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="m2.5 4.5 3.5 3.5 3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></button>'
            f'<div class="mm-panel" id="mm-{key}" hidden><div class="wrap"><div class="mm-top"><p class="mm-title">{ttl}</p><a class="mm-idx" href="{rel(prefix, idx)}">{idx_label} <svg><use href="#arr"/></svg></a></div><div class="mm-in mm-{key}">{body}</div></div></div></li>')
    for sec, lab, path in (("Areas served", "Location", "clinic-locations/"), ("Get help", "Admissions", "admissions/")):
        cls = ' class="mm-link on"' if cur_section == sec else ' class="mm-link"'
        items.append(f'<li><a{cls} href="{rel(prefix, path)}">{lab}</a></li>')

    def dgroup(label, idx, idx_label, groups):
        rows = "".join((f'<li class="dh">{g}</li>' if g else "") + "".join(f'<li><a href="{rel(prefix, x)}" data-p="{x}">{e(BY[x]["nav"])}</a></li>' for x in xs) for g, xs in groups)
        return (f'<details><summary>{label}<svg width="20" height="20"><use href="#plus"/></svg></summary>'
                f'<ul><li><a class="didx" href="{rel(prefix, idx)}">{idx_label} <svg width="16" height="16"><use href="#arr"/></svg></a></li>{rows}</ul></details>')
    drawer = (
        dgroup("Treatment", "treatment-programs/", "All programs", [("Levels of care", C.LEVELS), ("Support", C.SUPPORT), ("Therapies", C.THERAPIES)]) +
        dgroup("Addictions", "addictions/", "All addictions", [("", subs)]) +
        dgroup("About", "about-us/", "About us", [("", ["harm-reduction-model/", "licensing-and-accreditation/", "insurance-coverage/", "faqs/"])]) +
        dgroup("Areas served", "clinic-locations/", "Our location", [("", [p["path"] for p in C.PAGES if p.get("group") == "Areas served"])]) +
        f'<a class="row" href="{rel(prefix, "admissions/")}">Admissions <svg width="18" height="18"><use href="#arr"/></svg></a>'
        f'<a class="row" href="{rel(prefix, "contact/")}">Contact <svg width="18" height="18"><use href="#arr"/></svg></a>'
    )
    home = prefix or "./"
    return f"""<!--MENU-->
<header id="top">
 <div class="wrap hbar">
  <a class="logo" href="{home}" aria-label="The Healthier Choice Recovery, home"><img class="lf" src="{prefix}img/mark.svg" alt=""><span class="wm">The Healthier Choice<small>Recovery</small></span></a>
  <nav class="mm" aria-label="Main"><ul class="mm-bar">{"".join(items)}</ul></nav>
  <div class="hcta">
   <a class="btn call-btn" href="{T}" aria-label="Call admissions, {A}"><svg><use href="#ph"/></svg><span>Call us</span></a>
   <a class="btn sage ref" href="{rel(prefix, "insurance-coverage/")}#verify">Check insurance</a>
   <button id="mburger" aria-expanded="false" aria-controls="mdrawer" aria-label="Open menu"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path class="b1" d="M4 7h16"/><path class="b2" d="M4 12h16"/><path class="b3" d="M4 17h16"/></svg></button>
  </div>
 </div>
 <nav id="mdrawer" aria-label="Mobile" hidden>
  {drawer}
  <div class="btns"><a class="btn" href="{T}"><svg><use href="#ph"/></svg>Call {A}</a><a class="btn sage" href="{rel(prefix, "insurance-coverage/")}#verify">Check insurance</a></div>
  <p class="dcrisis">In crisis? Call <a href="tel:911">911</a>, or call or text <a href="tel:988">988</a>.</p>
 </nav>
</header>
<div class="mm-scrim" hidden></div>
<!--/MENU-->"""


def footer(prefix):
    A, T = C.ADM
    def lis(paths):
        return "".join(f'<li><a href="{rel(prefix, x)}">{e(BY[x]["nav"])}</a></li>' for x in paths)
    jc = "<p style=\"margin-top:14px\">Accredited by The Joint Commission.</p>" if C.JOINT_COMMISSION else ""
    return f"""<!--FOOT-->
<footer>
 <div class="wrap">
  <div class="fgrid">
   <div>
    <div class="lg"><img class="lf" src="{prefix}img/mark-light.svg" alt=""><span class="wm">The Healthier Choice<small>Recovery</small></span></div>
    <address>{e(C.ADDRESS)}<br>Admissions, 24/7 <a href="{T}">{A}</a></address>
    <p style="margin-top:14px">Licensed by the California Department of Health Care Services, license {C.DHCS_LICENSE} (expires {C.DHCS_EXPIRES}). NPI {C.NPI}.</p>{jc}
    <p style="margin-top:14px"><a href="{C.INSTAGRAM}" style="color:#fff">Instagram @thehealthierchoicerecovery</a></p>
   </div>
   <div><h3>Treatment</h3><ul>{lis(C.LEVELS + ["dual-diagnosis-treatment/", "medication-assisted-treatment/", "therapies/"])}</ul></div>
   <div><h3>Addictions</h3><ul>{lis(["alcohol-addiction/", "opioid-addiction/", "fentanyl-addiction/", "meth-addiction/", "benzodiazepine-addiction/", "addictions/"])}</ul></div>
   <div><h3>Get help</h3><ul>{lis(["admissions/", "insurance-coverage/", "harm-reduction-model/", "clinic-locations/", "faqs/", "contact/"])}</ul></div>
  </div>
  <div class="legal">
   <p>This website is not intended to give clinical or medical advice. In an emergency, call 911. For a mental health or substance use crisis, call or text <a href="tel:988">988</a>. SAMHSA's National Helpline is free and open 24/7: <a href="tel:+18006624357">1-800-662-4357</a>. Poison Control: <a href="tel:+18002221222">1-800-222-1222</a>.</p>
   <div class="bot"><span>© {YEAR} The Healthier Choice Recovery</span><span><a href="{C.LIVE}/privacy-policy/">Privacy policy</a></span></div>
  </div>
  <div class="giant" aria-hidden="true">healthier</div>
 </div>
</footer>
<!--/FOOT-->"""


SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
 <symbol id="arr" viewBox="0 0 24 24"><path d="M4 12h15m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
 <symbol id="plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
 <symbol id="ph" viewBox="0 0 24 24"><path d="M6.6 3.5h3l1.6 4.3-2.1 1.4a11.5 11.5 0 0 0 5.7 5.7l1.4-2.1 4.3 1.6v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></symbol>
 <symbol id="star" viewBox="0 0 24 24"><path fill="currentColor" d="m12 2.8 2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.2l-5.6 3 1.1-6.3L2.9 9.5l6.3-.9z"/></symbol>
 <symbol id="lock" viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="currentColor" stroke-width="1.8"/></symbol>
 <symbol id="pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="10" r="2.3" fill="none" stroke="currentColor" stroke-width="1.8"/></symbol>
</svg>'''
ARR = '<svg><use href="#arr"/></svg>'


# ─────────────── blocks ───────────────
def head(b, prefix):
    lead = f'<p class="lead">{fill(b["lead"], prefix)}</p>' if b.get("lead") else ""
    t = f' <span class="t">{e(b["t"])}</span>' if b.get("t") else ""
    return f'<h2>{e(b["h"])}{t}</h2>{lead}'


def tlink(b, prefix, cls="tlink"):
    if not b.get("link"):
        return ""
    lab, href = b["link"]
    return f'<p style="margin-top:22px"><a class="{cls}" href="{rel(prefix, href)}">{e(lab)} {ARR}</a></p>'


def paras(ps, prefix):
    out = []
    for p in ps:
        if not p:
            continue
        p = fill(p, prefix)
        m = re.match(r"<span class=big>(.*)</span>$", p, re.S)
        out.append(f'<p class="big">{m.group(1)}</p>' if m else f"<p>{p}</p>")
    return "".join(out)


def card(prefix, path, big=False, small=None, tags=""):
    p = BY[path]
    bg = f'<div class="big" aria-hidden="true">{e(p["big"])}</div>' if big and p.get("big") else ""
    sm = f"<small>{e(small)}</small>" if small else ""
    dt = f' data-tags="{e(tags)}"' if tags else ""
    return f'<a class="lcard" href="{rel(prefix, path)}"{dt}>{bg}{sm}<b>{e(p["title"])}</b><span>{e(p["summary"])}</span>{ARR}</a>'


def row(b, prefix, body):
    return f'<div class="wrap row"><div class="hd rv">{head(b, prefix)}</div><div class="rv">{body}</div></div>'


def ghd(b, prefix, right=""):
    return f'<div class="ghd rv"><div>{head(b, prefix)}</div>{right}</div>'


def render_block(b, prefix):
    t = b["type"]
    if t in tools.RENDER:
        return tools.RENDER[t](b, prefix, {"ADM": C.ADM})
    if t == "text":
        return row(b, prefix, f'<div class="prose">{paras(b["p"], prefix)}</div>{tlink(b, prefix)}')
    if t == "list":
        lead = f'<p class="lead" style="margin-bottom:20px">{fill(b["lead"], prefix)}</p>' if b.get("lead") else ""
        b2 = dict(b, lead=None)
        return row(b2, prefix, lead + '<ul class="dots">' + "".join(f"<li><span>{fill(x, prefix)}</span></li>" for x in b["items"]) + "</ul>" + tlink(b, prefix))
    if t == "cards":
        cls = "cards " + b.get("cls", "")
        return row(b, prefix, f'<div class="{cls}">' + "".join(f'<article><h3>{e(a)}</h3>{(fill(c, prefix) if c.startswith("<ul") else "<p>" + fill(c, prefix) + "</p>")}</article>' for a, c in b["items"]) + "</div>")
    if t == "chips":
        return row(b, prefix, '<ul class="chips">' + "".join(f"<li>{e(x)}</li>" for x in b["items"]) + "</ul>" + tlink(b, prefix))
    if t == "steps":
        return row(b, prefix, '<ol class="nsteps">' + "".join(f"<li><div><b>{e(a)}</b><p>{fill(c, prefix)}</p></div></li>" for a, c in b["items"]) + "</ol>")
    if t == "split":
        pic = f'<img src="{prefix}img/{b["img"]}.jpg" alt="{e(b["alt"])}" loading="lazy">' if b.get("img") else art.scene(b["h"] + b.get("t", ""), b.get("mood"))
        return (f'<div class="wrap split"><figure class="rv">{pic}</figure>'
                f'<div class="rv">{head(b, prefix)}<div class="prose">{paras(b["p"], prefix)}</div>{tlink(b, prefix)}</div></div>')
    if t == "links":
        n = 3
        return f'<div class="wrap">{ghd(b, prefix)}<div class="lgrid rv" style="--n:{n}">' + "".join(card(prefix, x, small=BY[x]["section"]) for x in b["paths"]) + "</div></div>"
    if t == "programs":
        n = 3 if len(b["paths"]) != 2 else 2
        return f'<div class="wrap">{ghd(b, prefix)}<div class="lgrid rv" style="--n:{n}">' + "".join(card(prefix, x, big=True) for x in b["paths"]) + "</div></div>"
    if t == "info":
        return f'<div class="wrap">{ghd(b, prefix)}<div class="info rv" style="--n:{b.get("n", 2)}">' + "".join(f"<div><h3>{e(a)}</h3>{fill(c, prefix)}</div>" for a, c in b["items"]) + "</div></div>"
    if t == "files":
        return row(b, prefix, '<ul class="files">' + "".join(
            f'<li><a href="{u}"><span class="ft" aria-hidden="true">{k}</span><span><b>{e(a)}</b><small>{e(s)} · {k}</small></span>{ARR}</a></li>' for k, a, s, u in b["items"]) + "</ul>")
    if t == "conditions":
        chips = "".join(f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-f="{k}">{e(lab)}</button>' for i, (k, lab) in enumerate(CTAGS))
        out = ['<div class="wrap fwrap"><div class="fbar rv"><label class="sr" for="cf-q">Search substances</label>'
               '<input id="cf-q" type="search" placeholder="Search, e.g. pills or drinking" autocomplete="off">'
               f'<div class="fchips" role="group" aria-label="Filter by type">{chips}</div><p class="fcount" aria-live="polite"></p></div>']
        ps = [p["path"] for p in C.PAGES if p["section"] == "Addictions" and p["path"] != "addictions/"]
        out.append('<div class="fgroup"><div class="lgrid rv" style="--n:3">' + "".join(card(prefix, x, big=True, tags=BY[x].get("tags", "")) for x in ps) + "</div></div>")
        out.append("</div>")
        return "".join(out)
    if t == "campus":
        out = ['<div class="wrap" style="display:grid;gap:clamp(56px,7vw,100px)">']
        for i, c in enumerate(b["items"]):
            dl = "".join(f"<div><dt>{e(a)}</dt><dd>{v}</dd></div>" for a, v in c["lines"])
            progs = "".join(f'<li><a href="{rel(prefix, x)}">{e(BY[x]["title"])}</a></li>' for x in c["programs"])
            out.append(
                f'<section class="split{" rev" if i % 2 else ""}" aria-labelledby="c{i}"><figure class="rv">{art.scene("campus" + c["name"], "dusk", title="Drawing: the hills around the San Fernando Valley at dusk")}</figure>'
                f'<div class="rv"><p class="kickd">{e(c["sub"])}</p><h2 id="c{i}">{e(c["name"])}<span class="t">.</span></h2>'
                f'<p class="addr"><svg width="20" height="20"><use href="#pin"/></svg>{e(c["addr"])}</p><p class="cnote">{e(c["note"])}</p>'
                f'<dl class="cdl">{dl}</dl><p class="kickd" style="margin-top:26px">Programs here</p><ul class="plist">{progs}</ul>'
                f'<div class="ctas" style="margin-top:26px"><a class="btn" href="{c["map"]}">Get directions</a><a class="btn light" href="{C.ADM[1]}"><svg><use href="#ph"/></svg>Call {C.ADM[0]}</a></div></div></section>')
        out.append("</div>")
        return "".join(out)
    if t == "insurance":
        return insurance_block(b, prefix)
    if t == "contact":
        return contact_block(prefix)
    raise ValueError(t)


def contact_block(prefix):
    A, T = C.ADM
    opts = lambda xs: "".join(f"<option>{e(x)}</option>" for x in xs)  # noqa: E731
    form = f'''<form class="form rv" id="cform" novalidate data-endpoint="">
 <h2 style="font-size:clamp(28px,3vw,40px);margin-bottom:24px">Send us <span class="t">a message.</span></h2>
 <div class="grid">
  <div><label for="f-name">Name <span>*</span></label><input id="f-name" name="name" autocomplete="name" required></div>
  <div><label for="f-phone">Phone <span>*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
  <div><label for="f-email">Email <span>*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
  <div><label for="f-rel">Who is the care for? <span>*</span></label><select id="f-rel" name="relationship" required><option value="">Choose…</option>{opts(["Myself", "A family member or partner", "A friend", "A client or patient", "Something else"])}</select></div>
  <div class="full"><label for="f-help">How can we help? <span>*</span></label><select id="f-help" name="topic" required><option value="">Choose…</option>{opts(["Starting treatment", "Checking my insurance", "Questions about a program", "Supporting a loved one", "Something else"])}</select></div>
  <div class="full"><label for="f-msg">Message <span>*</span></label><textarea id="f-msg" name="message" required></textarea></div>
 </div>
 <p class="note"><svg><use href="#lock"/></svg><span>Please do not include detailed medical information. If this is an emergency, call 911. For a crisis, call or text 988.</span></p>
 <div class="send"><p class="msg" role="status" aria-live="polite"></p><button class="btn" type="submit">Send message {ARR}</button></div>
</form>'''
    side = f'''<div class="info rv" style="--n:1;align-content:start">
 <div><h3>Admissions, 24/7</h3><p><a href="{T}" style="font:600 28px var(--disp);letter-spacing:-.02em;text-decoration:none">{A}</a></p><p style="margin-top:6px">Also <a href="{C.ALT[1]}">888-THC-1420</a> ({C.ALT[0]})</p></div>
 <div><h3>Our office</h3><p>{e(C.ADDRESS)}</p><p style="margin-top:10px"><a class="tlink" href="{e(C.MAP)}">Directions {ARR}</a></p></div>
 <div><h3>Follow us</h3><p><a href="{C.INSTAGRAM}">Instagram @thehealthierchoicerecovery</a></p></div>
</div>'''
    return f'<div class="wrap cgrid">{form}{side}</div>'


def insurance_block(b, prefix):
    A, T = C.ADM
    opts = lambda xs: "".join(f"<option>{e(x)}</option>" for x in xs)  # noqa: E731
    form = f'''<form class="form vform" id="verify" novalidate data-endpoint="" data-thanks="Thank you. Our admissions team will call you with your benefits shortly.">
 <div class="grid">
  <div class="full"><label for="v-car">Insurance company <span>*</span></label><select id="v-car" name="carrier" required><option value="">Choose…</option>{opts(C.INSURERS + ["Other"])}</select></div>
  <div><label for="v-id">Member ID <span>*</span></label><input id="v-id" name="member_id" autocomplete="off" required></div>
  <div><label for="v-dob">Date of birth <span>*</span></label><input id="v-dob" name="dob" type="date" autocomplete="bday" required></div>
  <div><label for="v-fn">First name <span>*</span></label><input id="v-fn" name="first_name" autocomplete="given-name" required></div>
  <div><label for="v-ln">Last name <span>*</span></label><input id="v-ln" name="last_name" autocomplete="family-name" required></div>
  <div><label for="v-ph">Phone <span>*</span></label><input id="v-ph" name="phone" type="tel" autocomplete="tel" required></div>
  <div><label for="v-em">Email</label><input id="v-em" name="email" type="email" autocomplete="email"></div>
 </div>
 <p class="note"><svg><use href="#lock"/></svg><span>Confidential. We use these details only to check your benefits. We do not accept Medi-Cal or Medicare.</span></p>
 <div class="send"><p class="msg" role="status" aria-live="polite"></p><button class="btn" type="submit">Check my coverage {ARR}</button></div>
</form>'''
    side = f'''<div class="info rv" style="--n:1;align-content:start">
 <div><h3>Rather talk it through?</h3><p>Call admissions any time and we will check your benefits while you are on the phone.</p><p style="margin-top:10px"><a href="{T}" style="font:600 26px var(--disp);letter-spacing:-.02em;text-decoration:none">{A}</a></p></div>
 <div><h3>Have your card handy</h3><p>The member ID is on the front of your insurance card. If the plan is in someone else's name, use their details.</p></div>
</div>'''
    return f'<div class="wrap"><div class="ghd rv"><div>{head(b, prefix)}</div></div><div class="cgrid">{form}{side}</div></div>'


def faqs(p, prefix):
    if not p["faqs"]:
        return ""
    items = "".join(
        f'<div class="faq"><h3><button aria-expanded="false" aria-controls="fa{i}" id="fq{i}">{e(q)}<svg><use href="#plus"/></svg></button></h3><div class="a" id="fa{i}" role="region" aria-labelledby="fq{i}"><div><p>{fill(a, prefix)}</p></div></div></div>'
        for i, (q, a) in enumerate(p["faqs"]))
    return items


def crumbs(p, prefix):
    trail = [("Home", prefix or "./")]
    parts = p["path"].strip("/").split("/")
    for i in range(1, len(parts)):
        anc = "/".join(parts[:i]) + "/"
        if anc in BY:
            trail.append((BY[anc]["nav"], rel(prefix, anc)))
    sec_idx = {"About": "about-us/", "Programs": "treatment-programs/", "Therapies": "therapies/", "Addictions": "addictions/", "Areas served": "clinic-locations/"}.get(p["section"])
    if sec_idx and sec_idx != p["path"] and all(rel(prefix, sec_idx) != h for _, h in trail):
        trail.insert(1, (BY[sec_idx]["nav"], rel(prefix, sec_idx)))
    li = "".join(f'<li><a href="{h}">{e(n)}</a></li>' for n, h in trail)
    return f'<ol class="crumbs" aria-label="Breadcrumb">{li}<li aria-current="page">{e(p["nav"])}</li></ol>'


def hero(p, prefix):
    A, T = C.ADM
    acc = f' <span class="t">{e(p["accent"])}</span>' if p.get("accent") else '<span class="t">.</span>'
    ctas = f'<div class="ctas"><a class="btn sage" href="{T}"><svg><use href="#ph"/></svg>Call {A}</a><a class="btn light" href="{rel(prefix, "insurance-coverage/")}#verify">Check insurance</a></div>'
    if p.get("img"):
        pic = f'<img src="{prefix}img/{p["img"]}.jpg" alt="{e(p["alt"])}" fetchpriority="high">'
    else:
        pic = art.scene(p["path"], p.get("mood"))
    cap = f'<figcaption>{e(p["caption"])}</figcaption>' if p.get("caption") else ""
    right = f'<div class="pfw"><figure class="pframe">{pic}{cap}</figure>{art.hero_leaf()}</div>'
    hf = " has-facts" if p["facts"] else ""
    return (f'<section class="phero{hf}"><div class="ghost" aria-hidden="true">{e(p["ghost"])}</div><div class="wrap">{crumbs(p, prefix)}'
            f'<div class="pgrid"><div><p class="kick">{e(p["kick"])}</p><h1>{e(p["h1"])}{acc}</h1><p class="lead">{e(p["lead"])}</p>{ctas}</div>{right}</div></div></section>')


def facts(p, prefix):
    if not p["facts"]:
        return ""
    d = "".join(f"<div><dt>{e(a)}</dt><dd>{fill(v, prefix)}</dd></div>" for a, v in p["facts"])
    return f'<div class="wrap facts"><dl style="--n:{len(p["facts"])}" aria-label="Key facts">{d}</dl></div>'


def call_band(prefix):
    A, T = C.ADM
    a, b, c = A.split("-")
    return f'''<section class="call"><div class="wrap">
  <p class="lbl"><svg width="20" height="20"><use href="#ph"/></svg>Admissions · open 24/7 · free and confidential</p>
  <a class="num" href="{T}" aria-label="Call {A}">{a}<span>-</span>{b}<span>-</span>{c}</a>
  <div class="crow"><div class="ctas"><a class="btn" href="{T}"><svg><use href="#ph"/></svg>Call us</a><a class="btn sage" href="{rel(prefix, "insurance-coverage/")}#verify">Check insurance</a><a class="btn light" href="{rel(prefix, "contact/")}">Contact us</a></div>
  <p>For you, or for someone you love. You don't have to figure it out alone.</p></div>
 </div></section>'''


def util():
    A, T = C.ADM
    return f'<div class="util"><div class="wrap"><p>Admissions <a href="{T}">{A}</a> <span class="more">· open 24/7, free and confidential</span></p><p class="loc">Sherman Oaks · serving Los Angeles</p></div></div>'


def nice_date(d):
    import datetime
    x = datetime.date.fromisoformat(d)
    return f"{x:%B} {x.day}, {x.year}"


def revline(p):
    if not p.get("health"):
        return ""
    R = C.REVIEW
    if R.get("name"):
        who = f'Clinically reviewed by <b>{e(R["name"])}</b>{", " + e(R["role"]) if R.get("role") else ""} on {nice_date(R["date"])}'
    else:
        who = "<!-- REVIEW: set content.REVIEW once a clinician has reviewed this page -->Clinical review pending"
    return f'<div class="wrap revline"><p><svg aria-hidden="true"><use href="#lock"/></svg><span>{who}</span><span class="sep" aria-hidden="true">·</span><span>Updated {nice_date(C.UPDATED)}</span></p></div>'


def crisis_bar(p):
    if not p.get("crisis"):
        return ""
    return ('<aside class="cbar" aria-label="Crisis help"><p><b>In crisis?</b> Call or text <a href="tel:988">988</a>, any time. '
            'In an emergency, call <a href="tel:911">911</a>.</p></aside>')


def jsonld(p):
    base = C.SITE_URL
    parts = p["path"].strip("/").split("/")
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": base}]
    for i in range(1, len(parts) + 1):
        anc = "/".join(parts[:i]) + "/"
        if anc in BY:
            items.append({"@type": "ListItem", "position": len(items) + 1, "name": BY[anc]["nav"], "item": base + anc})
    graph = [{"@type": "BreadcrumbList", "itemListElement": items}]
    org = {"@type": "MedicalClinic", "@id": base + "#clinic", "name": C.NAME, "alternateName": C.SHORT, "url": base, "telephone": "+1-818-538-3060",
           "medicalSpecialty": "Addiction medicine", "sameAs": [C.INSTAGRAM],
           "address": {"@type": "PostalAddress", "streetAddress": C.STREET, "addressLocality": C.CITY, "addressRegion": "CA", "postalCode": C.ZIP, "addressCountry": "US"}}
    pg = {"@type": "MedicalWebPage" if p.get("health") else "WebPage", "name": p["title"], "url": base + p["path"], "description": p["lead"],
          "inLanguage": "en-US", "dateModified": C.UPDATED, "publisher": {"@id": base + "#clinic"}}
    if p.get("health") and p["section"] == "Addictions" and p["path"] != "addictions/":
        pg["about"] = {"@type": "MedicalCondition", "name": p["title"].replace(" treatment", "")}
    if p.get("health") and C.REVIEW.get("name"):
        pg["lastReviewed"] = C.REVIEW["date"]
        pg["reviewedBy"] = {"@type": "Person", "name": C.REVIEW["name"]}
    graph.append(pg)
    if p["path"] in ("clinic-locations/", "contact/", "about-us/") or p.get("group") == "Areas served":
        graph.append(org)
    if p["faqs"] and p["path"] == "faqs/":
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p["faqs"]]})
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{data}</script>'


def render(p):
    depth = p["path"].count("/")
    prefix = "../" * depth
    body = []
    prev_bg = None
    first = True
    dropped = False
    mid = len(p["blocks"]) // 2 - 1 if len(p["blocks"]) >= 6 else -1
    for j, b in enumerate(p["blocks"]):
        bg = "dark" if b["type"] == "steps" else b.get("bg", "")
        cls = ["blk", bg]
        if not first and bg == "" and prev_bg == "":
            cls.append("tight")
        if first and p["facts"]:
            cls.append("afterfacts")
        inner = render_block(b, prefix)
        if b["type"] == "text" and not dropped:
            dropped = True
            if re.match(r"[A-HK-Z]", strip_tags(b["p"][0])):  # a narrow I or J makes a poor drop cap
                inner = inner.replace('<div class="prose"><p>', '<div class="prose dc"><p>', 1)
        if bg == "mist" and prev_bg != "mist":
            inner = art.watermark(p["path"] + str(j)) + inner
        body.append(f'<section class="{" ".join(c for c in cls if c)}">{inner}</section>')
        prev_bg = bg
        first = False
        if j == mid:
            il = art.interlude(p, prefix)
            if il:
                body.append(il)
                prev_bg = "il"
    if p["faqs"]:
        wm = art.watermark(p["path"] + "faq") if prev_bg != "mist" else ""
        body.append(f'<section class="blk mist">{wm}{row(dict(h="Common", t="questions."), prefix, "<div class=faqs>" + faqs(p, prefix) + "</div>")}</section>')
        prev_bg = "mist"
    if p.get("sources"):
        lis = "".join(f'<li><a href="{u}">{e(lab)}</a></li>' for lab, u in p["sources"])
        cls = "blk tight" if prev_bg == "" else "blk"
        body.append(f'<section class="{cls} srcs">{row(dict(h="Sources", t="we used."), prefix, f"<ol class=srclist>{lis}</ol>")}</section>')
        prev_bg = ""
    if p["related"]:
        cls = "blk tight" if prev_bg == "" else "blk"
        body.append(f'<section class="{cls}"><div class="wrap">{ghd(dict(h="Keep", t="reading."), prefix)}<div class="lgrid rv" style="--n:3">' + "".join(card(prefix, x, small=BY[x]["section"]) for x in p["related"]) + "</div></div></section>")
    title = f'{p["title"]} | {C.NAME}'
    desc = p["lead"]
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{C.SITE_URL}{p["path"]}">
<link rel="icon" href="{prefix}favicon.ico" sizes="48x48">
<link rel="icon" href="{prefix}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{prefix}img/apple-touch-icon.png">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#12352B">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}css/menu.css">
<link rel="stylesheet" href="{prefix}css/inner.css">
<script>document.documentElement.classList.remove('no-js')</script>
{jsonld(p)}
</head>
<body data-page="{p["path"]}">
<a class="skip" href="#main">Skip to content</a>
{SPRITE}
{util()}
{menu(prefix, p["section"])}
<main id="main">
{hero(p, prefix)}
{facts(p, prefix)}
{revline(p)}
{"".join(body)}
{call_band(prefix)}
</main>
{crisis_bar(p)}
{footer(prefix)}
<script src="{prefix}js/menu.js" defer></script>
<script src="{prefix}js/inner.js" defer></script>
</body>
</html>
'''


def strip_tags(s):
    s = re.sub(r"</li>\s*<li>", "\n", s.replace("{r}", "/"))
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</p>\s*<p[^>]*>", "\n", s)
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def to_sanity(p, i):
    """Shape a page as a Sanity `page` document (see schemaTypes/documents/page.ts)."""
    k = lambda n: f"k{i}x{n}"  # noqa: E731
    blocks = []
    for j, b in enumerate(p["blocks"]):
        d = {"_key": k(j), "_type": "pageSection", "kind": b["type"], "heading": b.get("h", ""), "headingAccent": b.get("t", ""),
             "background": "navy" if b["type"] == "steps" else ("mist" if b.get("bg") == "mist" else "white")}
        if b.get("lead"):
            d["intro"] = strip_tags(b["lead"])
        if b.get("p"):
            d["body"] = "\n\n".join(strip_tags(x) for x in b["p"])
        if b.get("items") and b["type"] in ("list", "chips"):
            d["items"] = [strip_tags(x) for x in b["items"]]
        if b.get("items") and b["type"] in ("cards", "steps", "info"):
            d["cards"] = [{"_key": k(f"{j}c{n}"), "_type": "pageCard", "title": a, "text": strip_tags(c)} for n, (a, c) in enumerate(b["items"])]
        if b.get("items") and b["type"] == "files":
            d["cards"] = [{"_key": k(f"{j}c{n}"), "_type": "pageCard", "title": a, "text": s, "url": u} for n, (_, a, s, u) in enumerate(b["items"])]
        if b.get("paths"):
            d["pagePaths"] = list(b["paths"])
        if b.get("img"):
            d["imageName"] = b["img"]
        if b.get("link"):
            d["link"] = {"_type": "link", "label": b["link"][0], "href": b["link"][1] if b["link"][1].startswith(("http", "mailto:")) else "/" + b["link"][1]}
        t = b["type"]
        card = lambda n, title, text, label=None: {kk: v for kk, v in {"_key": k(f"{j}c{n}"), "_type": "pageCard", "label": label, "title": title, "text": strip_tags(text)}.items() if v}  # noqa: E731
        if t == "selfcheck":
            d["tool"] = b["tool"]
        if t == "signs":
            d["items"] = list(b["items"])
            d["cards"] = [card(n, f"{m}+ ticked: {ti}", tx) for n, (m, ti, tx) in enumerate(b["rules"])]
        if t == "tabs":
            d["cards"] = [card(n, a, c) for n, (a, c) in enumerate(b["items"])]
        if t == "schedule":
            d["cards"] = [card(n, ti, tx, w) for n, (w, ti, tx) in enumerate(b["items"])]
        if t == "checklist":
            d["cards"] = [card(n, g, "\n".join(strip_tags(x) for x in items)) for n, (g, items) in enumerate(b["groups"])]
        if t == "opennow":
            d["cards"] = [card(n, a, v) for n, (a, v) in enumerate(b["hours"])]
        if b.get("note"):
            d["note"] = b["note"]
        blocks.append(d)
    doc = {
        "_id": "page-" + (p["path"].strip("/").replace("/", "-")),
        "_type": "page",
        "title": p["title"],
        "navLabel": p["nav"],
        "slug": {"_type": "slug", "current": p["path"].strip("/")},
        "section": p["section"],
        "group": p.get("group"),
        "summary": p["summary"],
        "keyFact": p.get("big"),
        "hero": {"kicker": p["kick"], "heading": p["h1"], "headingAccent": p.get("accent", ""), "lead": p["lead"], "imageName": p.get("img"), "imageAlt": p.get("alt"), "ghostWord": p["ghost"]},
        "facts": [{"_key": k(f"f{n}"), "_type": "fact", "label": a, "value": strip_tags(v)} for n, (a, v) in enumerate(p["facts"])],
        "sections": blocks,
        "faqs": [{"_key": k(f"q{n}"), "_type": "pageFaq", "question": q, "answer": strip_tags(a)} for n, (q, a) in enumerate(p["faqs"])],
        "relatedPaths": list(p["related"]),
        "clinicalPage": True if p.get("health") else None,
        "crisisBar": True if p.get("crisis") else None,
        "filterTags": p.get("tags"),
        "sources": [{"_key": k(f"s{n}"), "_type": "source", "label": a, "url": u} for n, (a, u) in enumerate(p.get("sources", []))],
        "seo": {"title": f'{p["title"]} | {C.NAME}', "description": p["lead"][:300]},
    }
    return {kk: v for kk, v in doc.items() if v not in (None, [], "")}


def explicit_index(s):
    """Point internal links at .../index.html so pages work on hosts without directory indexes."""
    def fix(m):
        q, u = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|tel:|#|javascript:|data:|\$\{)", u):
            return m.group(0)
        path, _, frag = u.partition("#")
        if path.endswith("/"):
            path += "index.html"
        elif path in (".", "..") or path.endswith("/.."):
            path += "/index.html"
        else:
            return m.group(0)
        return f"href={q}{path}{'#' + frag if frag else ''}{q}"
    s = re.sub(r"href=([\"'])([^\"']*)\1", fix, s)
    return re.sub(r"url:'([^']*/)'", r"url:'\1index.html'", s)


def patch_home():
    f = os.path.join(SITE, "index.html")
    s = open(f, encoding="utf-8").read()
    s = re.sub(r"<!--MENU-->.*?<!--/MENU-->", lambda m: menu("", "Home"), s, flags=re.S)
    s = re.sub(r"<!--FOOT-->.*?<!--/FOOT-->", lambda m: footer(""), s, flags=re.S)
    open(f, "w", encoding="utf-8").write(explicit_index(s))


def main():
    for p in C.PAGES:
        out = os.path.join(SITE, p["path"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(explicit_index(render(p)))
    open(os.path.join(SITE, "index.html"), "w", encoding="utf-8").write(home.render())
    patch_home()
    docs = [to_sanity(p, i) for i, p in enumerate(C.PAGES)]
    json.dump(home.to_sanity(), open(os.path.join(os.path.dirname(__file__), "home.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(docs, open(os.path.join(os.path.dirname(__file__), "pages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(os.path.dirname(__file__), "pages.ndjson"), "w", encoding="utf-8") as f:
        f.writelines(json.dumps(d, ensure_ascii=False) + "\n" for d in docs)
    print(f"built {len(C.PAGES)} pages")


if __name__ == "__main__":
    main()
