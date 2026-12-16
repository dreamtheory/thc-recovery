"""Interactive blocks for the inner pages.

Every block renders complete, readable HTML first (so search engines and people without
JavaScript get the full content), and site/js/inner.js adds the behavior on top.
Nothing a visitor types or ticks is sent anywhere: scores and drafts stay in the browser.

Block types handled here: selfcheck, signs, finder, tabs, schedule, checklist,
safetyplan. build.py calls render(b, prefix, ctx) for any of them.
"""
import html
import json
import zlib

e = html.escape

FREQ = ["Not at all", "Several days", "More than half the days", "Nearly every day"]

# Validated screeners. PHQ-9 and GAD-7 (Spitzer, Kroenke, Williams et al.) are free to
# reproduce without permission; AUDIT-C (WHO / U.S. VA) is in the public domain; CAGE-AID
# (Brown & Rounds, 1995) is widely reproduced for clinical screening. Confirm before launch.
SCREENERS = {
    "phq9": dict(
        name="PHQ-9 depression self-check",
        intro="Over the last two weeks, how often have you been bothered by any of the following?",
        options=FREQ,
        items=["Little interest or pleasure in doing things",
               "Feeling down, depressed or hopeless",
               "Trouble falling or staying asleep, or sleeping too much",
               "Feeling tired or having little energy",
               "Poor appetite or overeating",
               "Feeling bad about yourself, or that you are a failure or have let yourself or your family down",
               "Trouble concentrating on things, such as reading or watching television",
               "Moving or speaking so slowly that other people could have noticed, or being so fidgety or restless that you have been moving around a lot more than usual",
               "Thoughts that you would be better off dead, or of hurting yourself in some way"],
        crisis_item=8,
        bands=[[0, 4, "Minimal symptoms", "Your answers suggest few symptoms of depression right now. If that changes, or something here worries you, talk to your doctor."],
               [5, 9, "Mild symptoms", "Your answers suggest mild symptoms. A primary care doctor or therapist can help you decide whether to watch and wait or start treatment."],
               [10, 14, "Moderate symptoms", "Your answers suggest moderate symptoms. It is a good time to see a clinician. An intensive outpatient or day program may help if outpatient care is not enough."],
               [15, 19, "Moderately severe symptoms", "Your answers suggest moderately severe symptoms. Please talk to a clinician soon. Our admissions team can help you decide whether a day program or inpatient care is right."],
               [20, 27, "Severe symptoms", "Your answers suggest severe symptoms. Please reach out today. Call admissions and we will help you find the right level of care."]],
        source=["PHQ-9, Kroenke, Spitzer and Williams, 2001", "https://pubmed.ncbi.nlm.nih.gov/11556941/"]),
    "gad7": dict(
        name="GAD-7 anxiety self-check",
        intro="Over the last two weeks, how often have you been bothered by the following?",
        options=FREQ,
        items=["Feeling nervous, anxious or on edge",
               "Not being able to stop or control worrying",
               "Worrying too much about different things",
               "Trouble relaxing",
               "Being so restless that it is hard to sit still",
               "Becoming easily annoyed or irritable",
               "Feeling afraid, as if something awful might happen"],
        bands=[[0, 4, "Minimal anxiety", "Your answers suggest few symptoms of anxiety right now. If that changes, talk to your doctor."],
               [5, 9, "Mild anxiety", "Your answers suggest mild anxiety. A primary care doctor or therapist can help you decide on next steps."],
               [10, 14, "Moderate anxiety", "Your answers suggest moderate anxiety. It is worth seeing a clinician. An intensive outpatient program can help if weekly therapy is not enough."],
               [15, 21, "Severe anxiety", "Your answers suggest severe anxiety. Please talk to a clinician soon. Our admissions team can help you decide whether a day program is right."]],
        source=["GAD-7, Spitzer, Kroenke, Williams and Löwe, 2006", "https://pubmed.ncbi.nlm.nih.gov/16717171/"]),
    "auditc": dict(
        name="AUDIT-C alcohol self-check",
        intro="Answer for the past year. A standard drink is 12 oz of beer, 5 oz of wine or 1.5 oz of spirits.",
        options=None,
        items=[["How often do you have a drink containing alcohol?", ["Never", "Monthly or less", "2 to 4 times a month", "2 to 3 times a week", "4 or more times a week"]],
               ["How many standard drinks do you have on a typical day when you are drinking?", ["1 or 2", "3 or 4", "5 or 6", "7 to 9", "10 or more"]],
               ["How often do you have six or more drinks on one occasion?", ["Never", "Less than monthly", "Monthly", "Weekly", "Daily or almost daily"]]],
        bands=[[0, 2, "Lower risk", "Your answers suggest lower-risk drinking. If you are worried about your drinking, your doctor is a good place to start."],
               [3, 3, "Worth a closer look", "A score of 3 is a positive screen for women and borderline for men. Consider talking with your doctor about your drinking."],
               [4, 7, "Positive screen", "Your answers suggest drinking that may be harming your health. Talk to a clinician. If alcohol comes with depression, anxiety or trauma, our co-occurring program treats both."],
               [8, 12, "Higher risk", "Your answers suggest higher-risk drinking. Please talk to a clinician soon. Stopping suddenly after heavy drinking can be dangerous, so ask a medical provider about safe withdrawal."]],
        source=["AUDIT-C, Bush et al., 1998", "https://pubmed.ncbi.nlm.nih.gov/9738608/"]),
    "cageaid": dict(
        name="CAGE-AID substance use self-check",
        intro="Answer about your use of alcohol or other drugs, at any time in your life.",
        options=["No", "Yes"],
        items=["Have you ever felt you ought to cut down on your drinking or drug use?",
               "Have people annoyed you by criticizing your drinking or drug use?",
               "Have you ever felt bad or guilty about your drinking or drug use?",
               "Have you ever had a drink or used drugs first thing in the morning to steady your nerves or get rid of a hangover?"],
        bands=[[0, 0, "No concerns flagged", "Your answers do not flag a concern. If you are still worried, your doctor can talk it through with you."],
               [1, 1, "Possible concern", "One yes answer can point to a problem. It is worth a conversation with a clinician."],
               [2, 4, "Positive screen", "Two or more yes answers suggest substance use that deserves a full assessment. Call admissions and we can talk through options, including treatment for co-occurring mental health conditions."]],
        source=["CAGE-AID, Brown and Rounds, 1995", "https://pubmed.ncbi.nlm.nih.gov/7778330/"]),
}

CRISIS = ('<div class="crisisbox" role="alert"><b>If you are thinking about ending your life or hurting yourself, please reach out now.</b>'
          '<p>Call or text <a href="tel:988">988</a>, the Suicide &amp; Crisis Lifeline, any time. If you are in immediate danger, call <a href="tel:911">911</a> or go to the nearest Emergency Department.</p></div>')


def _head(b):
    t = f' <span class="t">{e(b["t"])}</span>' if b.get("t") else ""
    lead = f'<p class="lead">{b["lead"]}</p>' if b.get("lead") else ""
    return f'<h2>{e(b["h"])}{t}</h2>{lead}'


def _row(b, body):
    return f'<div class="wrap row"><div class="hd rv">{_head(b)}</div><div class="rv">{body}</div></div>'


def _next(ctx, prefix):
    A, T = ctx["ADM"]
    return (f'<div class="tnext"><a class="btn" href="{T}"><svg><use href="#ph"/></svg>Call {A}</a>'
            f'<a class="btn light" href="{prefix}treatment-programs/index.html">Compare programs</a></div>')


def selfcheck(b, prefix, ctx):
    s = SCREENERS[b["tool"]]
    tid = b["tool"]
    qs = []
    for i, it in enumerate(s["items"]):
        text, opts = (it if isinstance(it, list) else (it, s["options"]))
        radios = "".join(f'<label><input type="radio" name="{tid}{i}" value="{v}" required><span>{e(o)}</span></label>' for v, o in enumerate(opts))
        crisis = ' data-crisis="1"' if s.get("crisis_item") == i else ""
        qs.append(f'<fieldset class="q"{crisis}><legend><span class="n">{i + 1}</span>{e(text)}</legend><div class="opts">{radios}</div></fieldset>')
    bands = "".join(f"<li><b>{lo}–{hi}</b> {e(lab)}</li>" if lo != hi else f"<li><b>{lo}</b> {e(lab)}</li>" for lo, hi, lab, _ in s["bands"])
    src = s["source"]
    data = e(json.dumps(s["bands"]), quote=True)
    body = (f'<form class="tool sc" data-bands="{data}" data-crisis-item="{s.get("crisis_item", -1)}" novalidate>'
            f'<p class="tintro">{e(s["intro"])}</p>{"".join(qs)}'
            f'<div class="crisisslot" aria-live="assertive"></div>'
            f'<div class="tfoot"><button class="btn" type="submit">See my result</button><p class="tprog" aria-live="polite"></p></div>'
            f'<div class="tresult" role="status" aria-live="polite" tabindex="-1"></div>'
            f'<details class="how"><summary>How the score works</summary><p>Each answer scores from 0 up. Add them together:</p><ul class="dots one">{bands}</ul>'
            f'<p>Source: <a href="{src[1]}">{e(src[0])}</a>.</p></details>'
            f'<p class="disc">This self-check is a screening tool, not a diagnosis. Your answers stay on this device and are not sent to us.</p>'
            f'<template class="tnext-t">{_next(ctx, prefix)}</template><template class="crisis-t">{CRISIS}</template></form>')
    return _row(b, body)


def signs(b, prefix, ctx):
    """Checklist of signs. b['items'] = [text, ...]; b['urgent'] = indexes that show the crisis box;
    b['rules'] = [[min_ticked, title, text], ...] highest first."""
    urgent = set(b.get("urgent", []))
    lis = "".join(f'<li><label><input type="checkbox" value="{i}"{" data-urgent=1" if i in urgent else ""}><span>{e(x)}</span></label></li>' for i, x in enumerate(b["items"]))
    rules = e(json.dumps(b["rules"]), quote=True)
    body = (f'<div class="tool sg" data-rules="{rules}"><p class="tintro">{e(b.get("intro", "Tick any you have noticed in the past few weeks, in yourself or someone close to you."))}</p>'
            f'<ul class="ticks">{lis}</ul><div class="crisisslot" aria-live="assertive"></div>'
            f'<div class="tresult" role="status" aria-live="polite"></div>'
            f'<p class="disc">A checklist cannot diagnose anything. It can help you decide whether to talk to someone. Nothing you tick is sent anywhere.</p>'
            f'<template class="tnext-t">{_next(ctx, prefix)}</template><template class="crisis-t">{CRISIS}</template></div>')
    return _row(b, body)


FINDER_Q = [
    ["now", "Is anyone in immediate danger right now?", [["yes", "Yes"], ["no", "No"]]],
    ["wd", "Is there heavy daily drinking, or daily use of benzodiazepines (like Xanax) or opioids, where stopping could bring withdrawal?", [["yes", "Yes, or I think so"], ["no", "No"]]],
    ["day", "How much does substance use or mental health get in the way of work, school, family or self-care right now?", [["most", "Most days, most of the day"], ["some", "Several days a week"], ["little", "Now and then"]]],
]


def finder(b, prefix, ctx):
    A, T = ctx["ADM"]
    qs = []
    for key, q, opts in FINDER_Q:
        radios = "".join(f'<label><input type="radio" name="lf-{key}" value="{v}"><span>{e(lab)}</span></label>' for v, lab in opts)
        qs.append(f'<fieldset class="q" data-k="{key}"><legend>{e(q)}</legend><div class="opts">{radios}</div></fieldset>')
    P = lambda p: f"{prefix}{p}index.html"  # noqa: E731
    results = {
        "now": ["Get emergency help now", 'Call <a href="tel:911">911</a> or go to the nearest Emergency Department. For a mental health or substance use crisis, call or text <a href="tel:988">988</a>.', ""],
        "wd": ["Start with a withdrawal check", f'Do not stop alcohol, benzodiazepines or opioids suddenly on your own: withdrawal from these can be dangerous. Call <a href="{T}">{A}</a>. Our medical team will ask a few questions and tell you whether you can start with us directly or need a medical detox first.', P("medication-assisted-treatment/")],
        "php": ["Partial hospitalization (PHP)", "Our most structured level: treatment most of the day, up to five days a week, then home or sober living each evening.", P("partial-hospitalization-program/")],
        "iop": ["Intensive outpatient (IOP)", "Several sessions a week, planned around work, school and family. Many people start here, and many step down to it from PHP.", P("intensive-outpatient-program/")],
        "op": ["Outpatient (OP)", "A lighter schedule of individual and group sessions. A good first step, or the next step after IOP.", P("outpatient-program/")],
    }
    fallback = "".join(f"<li><b>{e(v[0])}.</b> {v[1]}</li>" for k, v in results.items())
    data = e(json.dumps(results), quote=True)
    body = (f'<form class="tool lf" data-results="{data}" data-call="{T}" data-num="{A}" novalidate><p class="tintro">Three questions. This is a guide only: our admissions team makes the recommendation with you.</p>'
            f'{"".join(qs)}<div class="tresult" role="status" aria-live="polite"></div>'
            f'<details class="how"><summary>How we usually decide</summary><ul class="dots one">{fallback}</ul></details>'
            f'<p class="disc">Your answers stay on this device. For help deciding, call <a href="{T}">{A}</a>, any time.</p></form>')
    return _row(b, body)


def tabs(b, prefix, ctx, cls="tabs"):
    """b['items'] = [[label, html], ...]. Without JavaScript every panel shows, each under its label."""
    uid = b.get("id") or "t" + str(zlib.crc32((b["h"] + b["items"][0][0]).encode()) % 100000)
    btns = "".join(f'<button role="tab" id="{uid}-b{i}" aria-controls="{uid}-p{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{e(lab)}</button>' for i, (lab, _) in enumerate(b["items"]))
    panels = "".join(f'<div role="tabpanel" id="{uid}-p{i}" aria-labelledby="{uid}-b{i}" tabindex="0"><h3 class="tlab">{e(lab)}</h3>{body}</div>' for i, (lab, body) in enumerate(b["items"]))
    return _row(b, f'<div class="tool {cls}"><div role="tablist" aria-label="{e(b["h"] + " " + b.get("t", ""))}">{btns}</div>{panels}</div>')


def schedule(b, prefix, ctx):
    """b['items'] = [[when, title, text], ...]: the shape of a typical day, stepped through as tabs."""
    uid = b.get("id") or "s" + str(zlib.crc32((b["h"] + b["items"][0][1]).encode()) % 100000)
    btns = "".join(f'<button role="tab" id="{uid}-b{i}" aria-controls="{uid}-p{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}"><small>{e(w)}</small>{e(ti)}</button>' for i, (w, ti, _) in enumerate(b["items"]))
    panels = "".join(f'<div role="tabpanel" id="{uid}-p{i}" aria-labelledby="{uid}-b{i}" tabindex="0"><p class="when">{e(w)}</p><h3>{e(ti)}</h3><p>{tx}</p></div>' for i, (w, ti, tx) in enumerate(b["items"]))
    note = f'<p class="disc">{e(b["note"])}</p>' if b.get("note") else ""
    return _row(b, f'<div class="tool tabs sched"><div role="tablist" aria-label="{e(b["h"])}">{btns}</div>{panels}<div class="snav"><button type="button" class="sp" aria-label="Previous part of the day">Previous</button><button type="button" class="sn" aria-label="Next part of the day">Next</button></div>{note}</div>')


def checklist(b, prefix, ctx):
    """b['groups'] = [[group, [item, ...]], ...]; ticks are kept in this browser only."""
    out = []
    n = 0
    for g, items in b["groups"]:
        lis = []
        for x in items:
            lis.append(f'<li><label><input type="checkbox" data-i="{n}"><span>{x}</span></label></li>')
            n += 1
        out.append(f'<div class="clg"><h3>{e(g)}</h3><ul class="ticks">{"".join(lis)}</ul></div>')
    body = (f'<div class="tool cl" data-key="{e(b["key"])}"><div class="clbar"><p class="clprog" aria-live="polite">{n} items</p>'
            f'<div class="clact"><button type="button" class="btn light sm" data-act="copy">Copy list</button><button type="button" class="btn light sm" data-act="print">Print</button><button type="button" class="tlink sm" data-act="clear">Clear ticks</button></div></div>'
            f'<div class="clgrid">{"".join(out)}</div><p class="disc">{e(b.get("note", "Your ticks are saved on this device only."))}</p></div>')
    return _row(b, body)


SAFETY_STEPS = [
    ["warn", "My warning signs", "Thoughts, feelings, situations or behaviors that tell me a crisis may be starting."],
    ["cope", "Things I can do on my own", "Ways to take my mind off things without contacting anyone: a walk, music, a shower, breathing."],
    ["places", "People and places that help me feel better", "Where I can go, and who I can be around, to feel less alone."],
    ["people", "People I can ask for help", "Names and phone numbers of people I trust to call or text."],
    ["pros", "Professionals I can contact", "My therapist, doctor or care team, with numbers. The 988 Lifeline is always there: call or text 988."],
    ["safe", "Making my space safer", "Steps to put distance between me and anything I could use to hurt myself."],
    ["why", "What matters to me", "The people, pets, plans and reasons worth staying safe for."],
]


def safetyplan(b, prefix, ctx):
    steps = "".join(f'<div class="sp"><label for="sp-{k}"><span class="n">{i + 1}</span>{e(t)}</label><p class="hint">{e(h)}</p><textarea id="sp-{k}" data-k="{k}" rows="3"></textarea></div>' for i, (k, t, h) in enumerate(SAFETY_STEPS))
    body = (f'<div class="tool spl">{CRISIS}<p class="tintro">A safety plan is a short, personal list you write when you are calm, to use when things get hard. Clinicians usually build one with you. You can start one here.</p>'
            f'{steps}<div class="ctas" style="margin-top:22px"><button type="button" class="btn" data-act="print">Print my plan</button><button type="button" class="btn light" data-act="clear">Clear</button></div>'
            f'<p class="disc">What you type is saved on this device only, so you can come back to it. It is never sent to us. On a shared computer, press Clear when you are done.</p></div>')
    return _row(b, body)


RENDER = dict(selfcheck=selfcheck, signs=signs, finder=finder, tabs=tabs, schedule=schedule, checklist=checklist,
              safetyplan=safetyplan)
