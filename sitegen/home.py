"""The homepage: content (HOME) and template. build.py writes it to site/index.html, then fills
the shared header and footer between the <!--MENU--> and <!--FOOT--> markers, and exports HOME
as the Sanity `homePage` document.

Styles: site/css/home.css. Behaviour: the <script> at the end of the page."""
import html
import json

import art
import content as C

e = html.escape

HOME = dict(
    hero=dict(
        kicker="Sherman Oaks · outpatient addiction and mental health care",
        line1="The healthier choice,",
        line2="toward lasting",
        accent="recovery.",
        lead="Compassionate, personalized care with a harm reduction approach. No judgment, no pressure. You don't have to figure it out alone.",
        chooserQuestion="Where would you like to start?",
        chooser=[
            ["For myself", "I need help", "Talk to admissions, 24/7", "admissions/"],
            ["For someone I love", "Family support", "How to help, without enabling", "family-support/"],
            ["Insurance", "Check coverage", "Free and confidential", "insurance-coverage/#verify"],
            ["Not sure yet", "Find a program", "Three quick questions", "#start"],
        ],
    ),
    about=dict(
        ghost="choice",
        heading="Care that meets you", accent="where you are.",
        lead="We treat substance use and mental health with personalized, evidence-based care. Not a one-size-fits-all program, and never a lecture.",
        feature=["Progress, not punishment.", "With harm reduction, you don't have to promise total abstinence on day one. Using less, starting therapy, beginning MAT, stopping: every step counts."],
        cards=[["No judgment, no pressure.", "Be honest about what you use. That honesty is what makes a plan safe and useful."],
               ["Mind and body, together.", "Anxiety, depression and trauma are treated alongside substance use, by one team."]],
        howTitle="How care works here.",
        how=[["Talk", "A free, confidential call with admissions, day or night."],
             ["Plan", "An assessment and a plan built around your life and goals."],
             ["Treat", "Therapy, groups and medical care at the level that fits."],
             ["Continue", "Step down as you grow, with aftercare and relapse planning."]],
    ),
    programs=dict(
        ghost="care",
        heading="Day and outpatient programs,", accent="around your life.",
        lead="Three levels of care, plus medication-assisted treatment. You can move between them as you progress.",
        items=[
            dict(big="PHP", bs="Partial hospitalization", sub="Our most structured level", h="A full day of care, home each night.",
                 d="Treatment four to eight hours a day, up to five days a week, while you live at home or in sober living.",
                 li=["Group and individual therapy", "Medical and psychiatric care", "Holistic groups: yoga, art, mindfulness"], url="partial-hospitalization-program/", mood="dawn"),
            dict(big="IOP", bs="Intensive outpatient", sub="Built around work, school and family", h="Real treatment, around your schedule.",
                 d="Several sessions a week. Many people start here, and many step down to it from PHP.",
                 li=["Group therapy at the heart of it", "Relapse prevention planning", "One-to-one sessions with your therapist"], url="intensive-outpatient-program/", mood="day"),
            dict(big="OP", bs="Outpatient", sub="A lighter schedule", h="Steady support, at your pace.",
                 d="Regular therapy on a lighter schedule. A good first step, and the natural next step after IOP.",
                 li=["Individual and group therapy", "Medication management", "Aftercare and community support"], url="outpatient-program/", mood="dusk"),
            dict(big="MAT", bs="Medication-assisted", sub="For opioid and alcohol use disorders", h="Medication, plus support.",
                 d="FDA-approved medications with counseling, to ease cravings and withdrawal and lower the risk of overdose.",
                 li=["Options explained by our medical team", "Naloxone education", "Coordinated with your therapy"], url="medication-assisted-treatment/", mood="day"),
        ],
    ),
    admissions=dict(
        ghost="start",
        heading="Getting started,", accent="step by step.",
        lead="From the first call to your first day, our admissions team explains every step. You can call for yourself or for someone else.",
        steps=[
            ["Call or send a message", "Call 818-538-3060 any time, day or night. A real person will listen and explain your options."],
            ["Free insurance check", "Share your plan details by phone or online. We explain your coverage and any costs before you commit."],
            ["A short assessment", "A conversation about substance use, mental health, medical history and your goals."],
            ["Your treatment plan", "Together we choose PHP, IOP or outpatient care, and build a plan around your schedule."],
            ["Your first day", "A start date, directions and what to bring. Then you meet your care team and begin."],
        ],
    ),
    grow=dict(
        heading="Every step", accent="counts.",
        hint="Scroll to grow the sprout, one step at a time.",
        steps=[
            ["Using less", "Fewer days, smaller amounts, avoiding the riskiest combinations. Progress you can measure."],
            ["Using more safely", "Never using alone, carrying naloxone, not mixing depressants. Staying alive is step one."],
            ["Starting treatment", "Therapy, a structured program, or medication-assisted treatment. Support that fits your life."],
            ["Stopping", "Abstinence, when and if you are ready, with support to keep it. The goal we work toward together."],
        ],
    ),
    insurance=dict(
        ghost="covered",
        heading="Most major insurance,", accent="checked for free.",
        lead="Insurance may cover up to 100% of treatment, depending on your plan. We check your benefits and explain any costs before you commit.",
        note="We are not able to accept Medi-Cal (Medicaid) or Medicare. Ask about cash pay and financing.",
    ),
    location=dict(
        ghost="valley",
        heading="Sherman Oaks.", accent="Close to all of LA.",
        lead="Our office sits where the 101 meets the 405. People come to us from across the Valley, the Westside and greater Los Angeles.",
    ),
    questions=dict(
        heading="Questions,", accent="answered honestly.",
        items=[
            ["Cost", "How much does treatment cost?", "It depends on your plan.", "Insurance may cover up to 100% of treatment, depending on your plan and level of care. We check your benefits for free, and offer cash-pay and financing options.", "Check coverage", "insurance-coverage/#verify"],
            ["Cost", "Do you accept Medi-Cal or Medicare?", "No.", "We work with most major private insurance plans, and offer cash-pay and financing options.", "Plans we work with", "insurance-coverage/"],
            ["Programs", "What levels of care do you offer?", "PHP, IOP and outpatient.", "Partial hospitalization is our most structured level. Intensive outpatient fits around work and school. Outpatient is a lighter schedule, often a step down.", "Compare programs", "#programs"],
            ["Programs", "Do you treat mental health too?", "Yes, at the same time.", "We treat depression, anxiety, PTSD and other conditions alongside substance use, with one team and one plan.", "Dual diagnosis", "dual-diagnosis-treatment/"],
            ["Approach", "Do I have to commit to abstinence?", "No.", "We use a harm reduction approach. You can start with your own goals, and they can change as you go.", "Our approach", "harm-reduction-model/"],
            ["Approach", "Will I have access to medical care?", "Yes.", "Our team includes a medical doctor, a psychiatrist and licensed therapists.", "Withdrawal and MAT", "medication-assisted-treatment/"],
            ["Practical", "Can I keep working or going to school?", "Yes, in IOP and outpatient.", "PHP takes most of the day. IOP and outpatient care are planned around work, school and family.", "About IOP", "intensive-outpatient-program/"],
            ["Practical", "Can I bring my phone or laptop?", "Yes.", "Phones and laptops are welcome. Please silence them during groups, therapy and other clinical time.", "What to bring", "admissions/"],
            ["Privacy", "Is my call confidential?", "Yes.", "Your call, your insurance check and your treatment are confidential under HIPAA and federal rules for substance use records.", "Call now", "tel:+18185383060"],
            ["Practical", "Can I call for a family member?", "Yes.", "We can explain the options and help you think about how to talk with them.", "Family support", "family-support/"],
        ],
    ),
    start=dict(
        heading="Not sure where to start?", accent="Start here.",
        lead="Three quick questions point you to a level of care and the right next step. No personal details needed.",
    ),
    call=dict(label="Admissions · open 24/7 · free and confidential", line="For you, or for someone you love. You don't have to figure it out alone."),
)


def _rel(u):
    return u if u.startswith(("#", "tel:", "http")) else u


def render():
    H = HOME
    A, T = C.ADM
    h = H["hero"]
    chooser = "".join(
        f'<a role="listitem" href="{_rel(u)}"><small>{e(a)}</small><b>{e(b)}</b><span>{e(c)}</span><svg><use href="#arr"/></svg></a>'
        for a, b, c, u in h["chooser"])
    ab = H["about"]
    how = "".join(f"<li><b>{e(a)}</b>{e(b)}</li>" for a, b in ab["how"])
    pr = H["programs"]
    progs = "".join(f'''<article class="prog rv">
 <div class="big" aria-hidden="true">{e(p["big"])}<small>{e(p["bs"])}</small></div>
 <div><p class="sub">{e(p["sub"])}</p><h3>{e(p["h"])}</h3><p>{e(p["d"])}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in p["li"])}</ul></div>
 <div class="ph">{art.scene("home-" + p["big"], p["mood"])}</div>
 <div class="act"><a class="btn" href="#start">Is {e(p["big"])} right for me?</a><a class="tlink" href="{p["url"]}">{e(p["bs"])} in detail <svg><use href="#arr"/></svg></a></div>
</article>''' for p in pr["items"])
    ad = H["admissions"]
    gr = H["grow"]
    gsteps = "".join(f'<li data-i="{i}"><span class="n">{i + 1:02d}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for i, (a, b) in enumerate(gr["steps"]))
    ins = H["insurance"]
    tiles = "".join(f"<li>{e(x)}</li>" for x in C.INSURERS)
    loc = H["location"]
    areas = [p for p in C.PAGES if p.get("group") == "Areas served"]
    area_links = "".join(f'<li><a href="{p["path"]}">{e(p["nav"])}</a></li>' for p in areas)
    q = H["questions"]
    st = H["start"]
    jc = '<li><b>The Joint Commission</b><span>Accreditation</span></li>' if C.JOINT_COMMISSION else ""
    a1, a2, a3 = A.split("-")
    faq_data = json.dumps(q["items"], ensure_ascii=False).replace("</", "<\\/")
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Healthier Choice Recovery | Outpatient Rehab in Sherman Oaks, Los Angeles</title>
<meta name="description" content="Outpatient addiction and mental health treatment in Sherman Oaks: PHP, IOP and outpatient programs with a harm reduction approach. Most major insurance accepted. Admissions open 24/7: 818-538-3060.">
<link rel="canonical" href="{C.SITE_URL}">
<meta property="og:title" content="The Healthier Choice Recovery">
<meta property="og:description" content="Compassionate, personalized outpatient care for addiction and mental health in Sherman Oaks. No judgment, no pressure.">
<meta property="og:type" content="website">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta name="theme-color" content="#12352B">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/home.css">
<link rel="stylesheet" href="css/menu.css">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "MedicalClinic", "name": C.NAME, "alternateName": C.SHORT, "url": C.SITE_URL, "telephone": "+1-818-538-3060", "medicalSpecialty": "Addiction medicine", "sameAs": [C.INSTAGRAM], "address": {"@type": "PostalAddress", "streetAddress": C.STREET, "addressLocality": C.CITY, "addressRegion": "CA", "postalCode": C.ZIP, "addressCountry": "US"}}, ensure_ascii=False)}</script>
</head>
<body data-page="">
<a class="skip" href="#main">Skip to content</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
 <symbol id="arr" viewBox="0 0 24 24"><path d="M4 12h15m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
 <symbol id="plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
 <symbol id="ph" viewBox="0 0 24 24"><path d="M6.6 3.5h3l1.6 4.3-2.1 1.4a11.5 11.5 0 0 0 5.7 5.7l1.4-2.1 4.3 1.6v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></symbol>
 <symbol id="lock" viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="currentColor" stroke-width="1.8"/></symbol>
 <symbol id="heart" viewBox="0 0 24 24"><path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10C19.5 15.4 12 20 12 20Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></symbol>
 <symbol id="pair" viewBox="0 0 24 24"><circle cx="8.5" cy="9" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="15.5" cy="9" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3 20a5.5 5.5 0 0 1 11 0M10 20a5.5 5.5 0 0 1 11 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
 <symbol id="srch" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 4.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
 <symbol id="pin" viewBox="0 0 24 24"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="10" r="2.3" fill="none" stroke="currentColor" stroke-width="1.8"/></symbol>
</svg>

<div class="util"><div class="wrap">
 <p>Admissions <a href="{T}">{A}</a> <span class="more">· open 24/7, free and confidential</span></p>
 <p class="loc">Sherman Oaks · serving Los Angeles</p>
</div></div>

<!--MENU--><!--/MENU-->

<main id="main">
<!-- HERO -->
<section class="hero">
 <div class="hbg" aria-hidden="true">{art.scene("home-hero", "dusk", w=1600, h=900, sun_x=.88, sun_y=.5, palm_min=.76)}</div>
 <div class="wrap hin">
  <div class="htop">
   <p class="kick">{e(h["kicker"])}</p>
   <p class="hcall"><span>Admissions, 24/7</span><a href="{T}">{A}</a></p>
  </div>
  <h1><span class="ln"><span>{e(h["line1"])}</span></span><span class="ln"><span>{e(h["line2"])} <em>{e(h["accent"])}</em></span></span></h1>
  <p class="lead">{e(h["lead"])}</p>
 </div>
 <div class="wrap">
  <div class="chooser">
   <p class="cq" id="cq">{e(h["chooserQuestion"])}</p>
   <div class="copts" role="list" aria-labelledby="cq">{chooser}</div>
  </div>
 </div>
</section>

<!-- ABOUT + BENTO -->
<section class="sec mist" id="about">
 <div class="ghost" aria-hidden="true">{e(ab["ghost"])}</div>
 <div class="wrap">
  <div class="state rv">
   <h2>{e(ab["heading"])} <span class="t">{e(ab["accent"])}</span></h2>
   <p class="lead">{e(ab["lead"])}</p>
  </div>
  <div class="bento">
   <article class="card b1 rv">
    {art.scene("home-bento", "dawn", sun_x=.62)}
    {art.sprout_svg("gk b1leaf")}
    <div class="cap"><h3>{e(ab["feature"][0])}</h3><p>{e(ab["feature"][1])}</p><a class="tlink" href="harm-reduction-model/">Our harm reduction approach <svg><use href="#arr"/></svg></a></div>
   </article>
   <article class="card b2 rv"><div class="ic"><svg width="26" height="26"><use href="#heart"/></svg></div><h3>{e(ab["cards"][0][0])}</h3><p>{e(ab["cards"][0][1])}</p></article>
   <article class="card b3 rv"><div class="ic"><svg width="26" height="26"><use href="#pair"/></svg></div><h3>{e(ab["cards"][1][0])}</h3><p>{e(ab["cards"][1][1])}</p></article>
   <article class="card b4 rv">
    <h3>{e(ab["howTitle"])}</h3>
    <ol>{how}</ol>
   </article>
  </div>
 </div>
</section>

<!-- EVERY STEP COUNTS -->
<section class="grow" id="steps-count" aria-labelledby="grow-h">
 <div class="gpin">
  <div class="wrap ggrid">
   <div class="gtxt">
    <h2 id="grow-h">{e(gr["heading"])} <span class="t">{e(gr["accent"])}</span></h2>
    <p class="hint2">{e(gr["hint"])}</p>
    <ol class="glist">{gsteps}</ol>
    <p style="margin-top:26px"><a class="tlink" href="harm-reduction-model/">How harm reduction works here <svg><use href="#arr"/></svg></a></p>
   </div>
   <div class="gart">
    <svg class="gsun" viewBox="0 0 200 200" aria-hidden="true"><circle cx="152" cy="52" r="30"/><circle class="ring" cx="152" cy="52" r="42"/><circle class="ring" cx="152" cy="52" r="54"/></svg>
    {art.sprout_svg("gk gsprout", title="A sprout whose two leaves form a heart, growing with each step")}
   </div>
  </div>
 </div>
</section>

<!-- PROGRAMS -->
<section class="sec" id="programs" style="overflow:visible">
 <div class="ghost" aria-hidden="true">{e(pr["ghost"])}</div>
 <div class="wrap">
  <div class="phead rv">
   <h2>{e(pr["heading"])} <span class="t">{e(pr["accent"])}</span></h2>
   <div><p class="lead">{e(pr["lead"])}</p><p style="margin-top:14px"><a class="tlink" href="treatment-programs/">All programs and therapies <svg><use href="#arr"/></svg></a></p></div>
  </div>
  <div class="stack">{progs}</div>
 </div>
</section>

<!-- ADMISSIONS -->
<section class="sec dark" id="admissions">
 <div class="ghost" aria-hidden="true">{e(ad["ghost"])}</div>
 <div class="wrap adm">
  <div class="rv">
   <h2>{e(ad["heading"])} <span class="t">{e(ad["accent"])}</span></h2>
   <p class="lead" style="margin-top:22px">{e(ad["lead"])}</p>
   <div class="prog-bar" aria-hidden="true"><div><i id="pbar"></i></div><span id="pcount">01 / 05</span></div>
   <a class="tlink" href="admissions/">Admissions in detail <svg><use href="#arr"/></svg></a>
  </div>
  <ol class="steps rv" id="steps"></ol>
  <div class="aside rv"><p class="kick2">Admissions, 24/7</p><a class="anum" href="{T}">{A}</a><p>Free and confidential. You can start without having every answer.</p></div>
 </div>
</section>

<!-- INSURANCE -->
<section class="sec mist" id="insurance">
 <div class="ghost" aria-hidden="true">{e(ins["ghost"])}</div>
 <div class="wrap ins">
  <div class="rv">
   <h2>{e(ins["heading"])} <span class="t">{e(ins["accent"])}</span></h2>
   <p class="lead" style="margin-top:22px">{e(ins["lead"])}</p>
   <div class="ctas" style="margin-top:30px"><a class="btn" href="insurance-coverage/#verify">Check my coverage <svg><use href="#arr"/></svg></a><a class="btn light" href="{T}"><svg><use href="#ph"/></svg>Call {A}</a></div>
   <p class="secure"><svg><use href="#lock"/></svg><span>{e(ins["note"])}</span></p>
  </div>
  <ul class="tiles rv" aria-label="Insurance plans we work with">{tiles}<li class="more"><a href="insurance-coverage/">And more <svg><use href="#arr"/></svg></a></li></ul>
 </div>
</section>

<!-- LOCATION -->
<section class="sec" id="location">
 <div class="ghost" aria-hidden="true">{e(loc["ghost"])}</div>
 <div class="wrap">
  <div class="phead rv"><h2>{e(loc["heading"])} <span class="t">{e(loc["accent"])}</span></h2><p class="lead">{e(loc["lead"])}</p></div>
  <div class="locg">
   <figure class="lframe rv">{art.scene("home-location", "day", title="Drawing: palm trees and the hills of the San Fernando Valley under the sun", w=1000, h=640, sun_x=.7)}
    <figcaption><svg><use href="#pin"/></svg><span><b>{e(C.STREET)}</b>{e(C.CITY)}, CA {e(C.ZIP)}</span></figcaption></figure>
   <div class="lside rv">
    <p class="kick2">Areas we serve</p>
    <ul class="areas">{area_links}</ul>
    <div class="ctas"><a class="btn" href="{e(C.MAP)}">Get directions</a><a class="btn light" href="clinic-locations/">About our location</a></div>
   </div>
  </div>
 </div>
</section>

<!-- CREDENTIALS -->
<section class="sec dark trust" id="licensed">
 <div class="wrap">
  <div class="phead rv"><h2>Licensed, <span class="t">and accountable.</span></h2><p class="lead">Treatment you can check. Our license and identifiers are public, and your care is confidential.</p></div>
  <ul class="tcards rv">
   <li><b>California DHCS</b><span>License {C.DHCS_LICENSE}, through {C.DHCS_EXPIRES}</span></li>
   {jc}
   <li><b>NPI {C.NPI}</b><span>National Provider Identifier</span></li>
   <li><b>HIPAA</b><span>Your calls and records stay confidential</span></li>
  </ul>
  <p style="margin-top:26px" class="rv"><a class="tlink" href="licensing-and-accreditation/">Licensing and accreditation <svg><use href="#arr"/></svg></a></p>
 </div>
</section>

<!-- FAQ -->
<section class="sec" id="questions">
 <div class="ghost" aria-hidden="true">questions</div>
 <div class="wrap">
  <div class="fhead rv">
   <h2>{e(q["heading"])} <span class="t">{e(q["accent"])}</span></h2>
   <div class="search"><label for="fq">Search questions</label><svg><use href="#srch"/></svg><input id="fq" type="search" placeholder="Try “insurance” or “work”" autocomplete="off"></div>
  </div>
  <div class="chips rv" id="chips" role="group" aria-label="Filter questions by topic"></div>
  <div class="faqs" id="faqs"></div>
  <p class="empty" id="empty">No questions match that search. Call admissions at <a href="{T}">{A}</a> and we will answer it directly.</p>
  <div class="still rv"><p>Still have questions? Admissions is open 24/7.</p><div><a class="btn" href="{T}"><svg><use href="#ph"/></svg>Call us</a><a class="btn light" href="faqs/">All FAQs</a></div></div>
 </div>
</section>

<!-- ROUTE FINDER -->
<section class="sec dark" id="start">
 <div class="wrap route">
  <div class="rv">
   <h2>{e(st["heading"])} <span class="t">{e(st["accent"])}</span></h2>
   <p class="lead" style="margin-top:22px">{e(st["lead"])}</p>
  </div>
  <div class="finder rv" id="finder"></div>
 </div>
</section>

<!-- CALL -->
<section class="call">
 <div class="wrap">
  <p class="lbl rv"><svg width="20" height="20"><use href="#ph"/></svg>{e(H["call"]["label"])}</p>
  <a class="num rv" href="{T}" aria-label="Call {A}">{a1}<span>-</span>{a2}<span>-</span>{a3}</a>
  <div class="row rv">
   <div class="ctas"><a class="btn" href="{T}"><svg><use href="#ph"/></svg>Call us</a><a class="btn sage" href="insurance-coverage/#verify">Check insurance</a><a class="btn light" href="contact/">Contact us</a></div>
   <p>{e(H["call"]["line"])}</p>
  </div>
 </div>
</section>
</main>

<!--FOOT--><!--/FOOT-->

<script>
{{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const ARR='<svg><use href="#arr"/></svg>',PLUS='<svg><use href="#plus"/></svg>';
const TEL='{T}',NUM='{A}';

/* admissions steps */
const S={json.dumps(ad["steps"], ensure_ascii=False)};
const st=$('#steps');
st.innerHTML=S.map(([t,d],i)=>`<li class="${{i===0?'on':''}}"><button aria-expanded="${{i===0}}" aria-controls="sb${{i}}" id="sh${{i}}"><span class="n">${{String(i+1).padStart(2,'0')}}</span><span>${{esc(t)}}</span>${{PLUS}}</button><div class="body" id="sb${{i}}" role="region" aria-labelledby="sh${{i}}"><div><p>${{esc(d)}}</p></div></div></li>`).join('');
const openStep=i=>{{st.querySelectorAll('li').forEach((li,j)=>{{li.classList.toggle('on',j===i);li.querySelector('button').setAttribute('aria-expanded',j===i)}});
 $('#pbar').style.width=((i+1)/S.length*100)+'%';$('#pcount').textContent=String(i+1).padStart(2,'0')+' / '+String(S.length).padStart(2,'0')}};
st.querySelectorAll('button').forEach((b,i)=>b.onclick=()=>openStep(i));
openStep(0);

/* every step counts: the sprout grows with scroll (buttons where the section is not pinned) */
{{
const sec=$('#steps-count'),pin=sec.querySelector('.gpin'),items=$$('.glist li');
const svg=sec.querySelector('.gsprout');
const stem=[...svg.querySelectorAll('.gs')],outl=[...svg.querySelectorAll('.go')],veins=[...svg.querySelectorAll('.gv')];
const half=Math.ceil(veins.length/2);
/* what is drawn at each step: 0 stem, 1 first leaf, 2 second leaf, 3 every vein + the sun */
const groups=[stem,[outl[0],...veins.slice(0,3)],[outl[1],...veins.slice(half,half+3)],[...veins.slice(3,half),...veins.slice(half+3)]];
const pinned=()=>getComputedStyle(pin).position==='sticky'&&!reduce;
const N=items.length;let cur=-1;
const draw=p=>{{groups.forEach((g,k)=>{{const t=Math.min(1,Math.max(0,p*N-k));g.forEach(el=>{{el.style.strokeDashoffset=String(1-t);el.style.opacity=t>0?'1':'0'}})}});sec.style.setProperty('--sun',Math.min(1,Math.max(0,p*N-(N-1))).toFixed(3))}};
const setStep=i=>{{if(i===cur)return;cur=i;items.forEach((li,j)=>li.classList.toggle('on',j===i))}};
const size=()=>{{const p=pinned();sec.style.height=p?(N*70+100)+'vh':'';sec.classList.toggle('static',!p)}};
const prog=()=>{{const r=sec.getBoundingClientRect(),tot=sec.offsetHeight-pin.offsetHeight;return Math.min(1,Math.max(0,-r.top/Math.max(1,tot)))}};
let raf=0;const onScroll=()=>{{if(raf)return;raf=requestAnimationFrame(()=>{{raf=0;if(!pinned())return;const p=prog();draw(p*1.08);setStep(Math.min(N-1,Math.floor(p*N)))}})}};
addEventListener('scroll',onScroll,{{passive:true}});addEventListener('resize',()=>{{size();if(!pinned()){{draw(1)}}else onScroll()}});
[...stem,...outl,...veins].forEach(el=>{{el.style.strokeDasharray='1';el.style.strokeDashoffset='1'}});
size();if(pinned())onScroll();else draw(1);
}}

/* FAQ */
const F={faq_data};
const cats=['All',...new Set(F.map(f=>f[0]))];let cat='All';
$('#chips').innerHTML=cats.map(c=>`<button aria-pressed="${{c==='All'}}">${{esc(c)}}</button>`).join('');
$('#faqs').innerHTML=F.map((f,i)=>`<article class="faq" data-c="${{esc(f[0])}}"><button aria-expanded="false" aria-controls="fa${{i}}"><small>${{esc(f[0])}}</small><span>${{esc(f[1])}}${{PLUS}}</span></button><div class="a" id="fa${{i}}"><div><div><b>${{esc(f[2])}}</b>${{esc(f[3])}}<br><a href="${{esc(f[5])}}">${{esc(f[4])}} →</a></div></div></div></article>`).join('');
$$('.faq button').forEach(b=>b.onclick=()=>{{const a=b.parentElement,o=!a.classList.contains('on');a.classList.toggle('on',o);b.setAttribute('aria-expanded',o)}});
const filt=()=>{{const q=$('#fq').value.trim().toLowerCase();let n=0;
 $$('.faq').forEach((el,i)=>{{const f=F[i];const ok=(cat==='All'||f[0]===cat)&&(!q||f.join(' ').toLowerCase().includes(q));el.hidden=!ok;if(ok)n++}});
 $('#empty').style.display=n?'none':'block'}};
$$('#chips button').forEach(b=>b.onclick=()=>{{cat=b.textContent;$$('#chips button').forEach(x=>x.setAttribute('aria-pressed',x===b));filt()}});
$('#fq').addEventListener('input',filt);

/* route finder: nothing is sent anywhere */
const Qs=[
 {{k:'who',q:'Who are you reaching out for?',o:[['me','Myself','I am looking into treatment.'],['love','Someone I love','A family member, partner or friend.']]}},
 {{k:'wd',q:'Is there heavy daily drinking, or daily use of benzos or opioids?',o:[['yes','Yes, or I think so','Stopping could bring withdrawal.'],['no','No','Or not every day.']]}},
 {{k:'day',q:'How much is it getting in the way right now?',o:[['most','Most of the day','Work, family or self-care are slipping.'],['some','Several days a week','Hard, but still keeping up.'],['little','Now and then','I want support before it grows.'],['ns','I am not sure','Help me work it out.']]}}
];
const A={{}};let fs=0;const fd=$('#finder');
const lockNote=`<p class="secure"><svg><use href="#lock"/></svg><span>Nothing you choose here is sent or stored. If anyone is in danger right now, call 911, or call or text 988.</span></p>`;
const resultFor=()=>{{
 const fam=A.who==='love';
 if(A.wd==='yes')return['Start with a withdrawal check','Stopping alcohol, benzodiazepines or opioids suddenly can be dangerous. Call admissions: our medical team will tell you whether '+(fam?'they':'you')+' can start with us directly or need a medical detox first.',[['Call '+NUM,TEL],['About MAT','medication-assisted-treatment/']]];
 if(A.day==='most')return['Partial hospitalization (PHP)','Our most structured level: treatment most of the day, up to five days a week, home or sober living each evening.',[['Call '+NUM,TEL],['About PHP','partial-hospitalization-program/']]];
 if(A.day==='some')return['Intensive outpatient (IOP)','Several sessions a week, planned around work, school and family.',[['Call '+NUM,TEL],['About IOP','intensive-outpatient-program/']]];
 if(A.day==='little')return['Outpatient (OP)','A lighter schedule of individual and group sessions. A good first step.',[['Call '+NUM,TEL],['About outpatient','outpatient-program/']]];
 return['Talk it through with admissions','You do not need to know which program fits. Our team will ask a few questions and recommend a level of care.'+(fam?' We can also help you think about how to talk with them.':''),[['Call '+NUM,TEL],[fam?'Family support':'Check insurance',fam?'family-support/':'insurance-coverage/#verify']]];
}};
const steps=()=>A.wd==='yes'?[0,1]:[0,1,2];
const renderF=()=>{{const seq=steps();
 if(fs>=seq.length){{const [h,p,l]=resultFor();
  fd.innerHTML=`<div class="fmeta"><span>Your next step</span><span class="pg">${{seq.map(()=>'<i class="on"></i>').join('')}}</span></div><div class="result" tabindex="-1" id="fres"><p class="hint">Based on your answers</p><h3>${{esc(h)}}</h3><p>${{esc(p)}}</p><div class="ctas">${{l.map((x,i)=>`<a class="btn ${{i?'light':''}}" href="${{esc(x[1])}}">${{esc(x[0])}}</a>`).join('')}}</div></div><div class="fnav"><button class="back" id="fre">Start over</button></div>${{lockNote}}`;
  $('#fre').onclick=()=>{{for(const k in A)delete A[k];fs=0;renderF();fd.querySelector('input').focus()}};$('#fres').focus({{preventScroll:true}});return}}
 const Qn=Qs[seq[fs]];
 fd.innerHTML=`<div class="fmeta"><span>Question ${{fs+1}} of ${{seq.length}}</span><span class="pg">${{seq.map((_,i)=>`<i class="${{i<=fs?'on':''}}"></i>`).join('')}}</span></div>
 <form id="ff"><fieldset><legend>${{esc(Qn.q)}}</legend><div class="opts">${{Qn.o.map(([v,t,s])=>`<div class="opt"><input type="radio" name="r" id="o${{v}}" value="${{v}}" ${{A[Qn.k]===v?'checked':''}}><label for="o${{v}}"><b>${{esc(t)}}</b><em>${{esc(s)}}</em></label></div>`).join('')}}</div></fieldset>
 <div class="fnav"><button type="button" class="back" id="fb" ${{fs?'':'hidden'}}>← Back</button><span class="hint">Press Enter to continue</span><button class="btn" type="submit">Continue ${{ARR}}</button></div><p class="hint" id="ferr" role="alert" style="color:#9B2C2C;margin-top:8px"></p></form>${{lockNote}}`;
 $('#ff').onsubmit=e=>{{e.preventDefault();const v=fd.querySelector('input:checked');if(!v){{$('#ferr').textContent='Choose one option to continue.';return}}A[Qn.k]=v.value;fs++;renderF();const n=fd.querySelector('input,#fres');n&&n.focus({{preventScroll:true}})}};
 const b=$('#fb');if(b)b.onclick=()=>{{fs--;renderF()}};
}};
renderF();

/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{rootMargin:'0px 0px -6% 0px'}});
$$('.rv').forEach(el=>io.observe(el));
}}
</script>
<script src="js/menu.js" defer></script>
</body>
</html>
'''


def to_sanity():
    """HOME shaped as the Sanity `homePage` singleton (schemaTypes/singletons/homePage.ts)."""
    H = HOME
    k = lambda n: f"h{n}"  # noqa: E731
    h = H["hero"]
    return {
        "_id": "homePage", "_type": "homePage",
        "hero": {"kicker": h["kicker"], "headingLine1": h["line1"], "headingLine2": h["line2"], "headingAccent": h["accent"], "lead": h["lead"],
                 "chooserQuestion": h["chooserQuestion"],
                 "chooser": [{"_key": k(f"c{i}"), "_type": "chooserOption", "label": a, "title": b, "detail": c, "href": u} for i, (a, b, c, u) in enumerate(h["chooser"])]},
        "about": {"heading": H["about"]["heading"], "headingAccent": H["about"]["accent"], "lead": H["about"]["lead"],
                  "featureTitle": H["about"]["feature"][0], "featureText": H["about"]["feature"][1],
                  "cards": [{"_key": k(f"a{i}"), "_type": "titledText", "title": a, "text": b} for i, (a, b) in enumerate(H["about"]["cards"])],
                  "howTitle": H["about"]["howTitle"],
                  "how": [{"_key": k(f"w{i}"), "_type": "titledText", "title": a, "text": b} for i, (a, b) in enumerate(H["about"]["how"])]},
        "programs": {"heading": H["programs"]["heading"], "headingAccent": H["programs"]["accent"], "lead": H["programs"]["lead"],
                     "items": [{"_key": k(f"p{i}"), "_type": "homeProgram", "keyFact": p["big"], "name": p["bs"], "subtitle": p["sub"], "heading": p["h"],
                                "description": p["d"], "points": p["li"], "pagePath": p["url"]} for i, p in enumerate(H["programs"]["items"])]},
        "admissions": {"heading": H["admissions"]["heading"], "headingAccent": H["admissions"]["accent"], "lead": H["admissions"]["lead"],
                       "steps": [{"_key": k(f"s{i}"), "_type": "titledText", "title": a, "text": b} for i, (a, b) in enumerate(H["admissions"]["steps"])]},
        "everyStep": {"heading": H["grow"]["heading"], "headingAccent": H["grow"]["accent"],
                      "steps": [{"_key": k(f"g{i}"), "_type": "titledText", "title": a, "text": b} for i, (a, b) in enumerate(H["grow"]["steps"])]},
        "insurance": {"heading": H["insurance"]["heading"], "headingAccent": H["insurance"]["accent"], "lead": H["insurance"]["lead"], "note": H["insurance"]["note"]},
        "location": {"heading": H["location"]["heading"], "headingAccent": H["location"]["accent"], "lead": H["location"]["lead"]},
        "questions": {"heading": H["questions"]["heading"], "headingAccent": H["questions"]["accent"],
                      "items": [{"_key": k(f"q{i}"), "_type": "homeFaq", "category": c, "question": q, "shortAnswer": sa, "answer": a, "linkLabel": ll, "linkHref": lh}
                                for i, (c, q, sa, a, ll, lh) in enumerate(H["questions"]["items"])]},
        "start": {"heading": H["start"]["heading"], "headingAccent": H["start"]["accent"], "lead": H["start"]["lead"]},
        "closing": {"label": H["call"]["label"], "line": H["call"]["line"]},
        "seo": {"title": "The Healthier Choice Recovery | Outpatient Rehab in Sherman Oaks, Los Angeles",
                "description": "Outpatient addiction and mental health treatment in Sherman Oaks: PHP, IOP and outpatient programs with a harm reduction approach."},
    }
