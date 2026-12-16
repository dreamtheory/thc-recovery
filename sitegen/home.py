"""The homepage: content (HOME) and template. build.py writes it to site/index.html, then fills
the shared header and footer between the <!--MENU--> and <!--FOOT--> markers, and exports HOME
as the Sanity `homePage` document.

Markup and script: home.html (placeholders like %%HERO_LEAD%%). Styles: site/css/home.css."""
import html
import json
import os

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


STATEMENT = ("At THC Recovery, healing isn't one-size-fits-all. We meet you where you are, without judgment, pressure "
             "or unrealistic expectations. Progress looks different for everyone, and every healthier choice counts.")
TICKER = ["No judgment", "Harm reduction", "Addiction and mental health", "Most insurance accepted", "Open 24/7", "Sherman Oaks, Los Angeles"]
STATS = [["24/7", "Admissions line, every day of the year"], ["3", "Levels of outpatient care: PHP, IOP and OP"],
         ["20", "Los Angeles areas we serve"], ["12", "Substances we treat, plus mental health"]]
PROG_PHOTO = {"PHP": "circle", "IOP": "smile", "OP": "support", "MAT": "circle"}
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "home.html")


def render():
    H = HOME
    A, T = C.ADM
    h = H["hero"]
    words = (h["line1"] + " " + h["line2"]).split()
    hw = "".join(f'<span class="w" style="--d:{i * 70}ms"><span>{e(w)}</span></span> ' for i, w in enumerate(words))
    hw += f'<span class="w acc" style="--d:{len(words) * 70}ms"><span>{e(h["accent"])}</span></span>'
    pr, ab, gr, ad, ins, loc, q, st = (H[k] for k in ("programs", "about", "grow", "admissions", "insurance", "location", "questions", "start"))
    pcards = "".join(f'''<article class="pc">
 <div class="pcimg">{art.photo(PROG_PHOTO[p["big"]], "")}<span class="pckey">{e(p["big"])}</span></div>
 <div class="pcbody"><p class="pcsub">{e(p["bs"])} · {e(p["sub"])}</p><h3>{e(p["h"])}</h3><p>{e(p["d"])}</p>
 <ul>{"".join(f"<li>{e(x)}</li>" for x in p["li"])}</ul><a class="tlink" href="{p["url"]}">{e(p["bs"])} in detail <svg><use href="#arr"/></svg></a></div>
</article>''' for p in pr["items"])
    areas = [p for p in C.PAGES if p.get("group") == "Areas served"]
    a1, a2, a3 = A.split("-")
    ld = json.dumps({"@context": "https://schema.org", "@type": "MedicalClinic", "name": C.NAME, "alternateName": C.SHORT, "url": C.SITE_URL,
                     "telephone": "+1-818-538-3060", "medicalSpecialty": "Addiction medicine", "sameAs": [C.INSTAGRAM],
                     "address": {"@type": "PostalAddress", "streetAddress": C.STREET, "addressLocality": C.CITY, "addressRegion": "CA", "postalCode": C.ZIP, "addressCountry": "US"}}, ensure_ascii=False)
    js = lambda v: json.dumps(v, ensure_ascii=False).replace("</", "<\\/")  # noqa: E731
    R = {
        "SITE_URL": C.SITE_URL, "LD": ld.replace("</", "<\\/"), "T": T, "A": e(A), "A1": a1, "A2": a2, "A3": a3,
        "HERO_PHOTO": art.photo("circle", "", eager=True), "HERO_WORDS": hw, "HERO_LEAD": e(h["lead"]),
        "CHOOSER_Q": e(h["chooserQuestion"]),
        "CHOOSER": "".join(f'<a href="{u}"><small>{e(a)}</small><b>{e(b)}</b><span>{e(c)}</span><svg><use href="#arr"/></svg></a>' for a, b, c, u in h["chooser"]),
        "TICK": "".join(f'<span>{e(x)}</span><i></i>' for x in TICKER),
        "LIT": " ".join(f"<span>{e(w)}</span>" for w in STATEMENT.split()),
        "PH_SMILE": art.photo("smile", ""), "PH_SUPPORT": art.photo("support", ""), "PH_CIRCLE": art.photo("circle", ""),
        "PH_SUPPORT2": art.photo("support", ""), "PH_SMILE2": art.photo("smile", ""),
        "PROG_H": e(pr["heading"]), "PROG_A": e(pr["accent"]), "PROG_LEAD": e(pr["lead"]), "PCARDS": pcards,
        "GROW_H": e(gr["heading"]), "GROW_A": e(gr["accent"]),
        "GSTEPS": "".join(f'<li><span class="n">{i + 1:02d}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for i, (a, b) in enumerate(gr["steps"])),
        "ABOUT_H": e(ab["heading"]), "ABOUT_A": e(ab["accent"]), "ABOUT_LEAD": e(ab["lead"]),
        "C1T": e(ab["cards"][0][0]), "C1D": e(ab["cards"][0][1]), "C2T": e(ab["cards"][1][0]), "C2D": e(ab["cards"][1][1]),
        "HOW_T": e(ab["howTitle"]), "HOW": "".join(f"<li><b>{e(a)}</b>{e(b)}</li>" for a, b in ab["how"]),
        "STATS": "".join(f'<li><b data-count="{e(n)}">{e(n)}</b><span>{e(lab)}</span></li>' for n, lab in STATS),
        "ADM_H": e(ad["heading"]), "ADM_A": e(ad["accent"]), "ADM_LEAD": e(ad["lead"]), "ADM_STEPS": js(ad["steps"]),
        "INS_H": e(ins["heading"]), "INS_A": e(ins["accent"]), "INS_LEAD": e(ins["lead"]), "INS_NOTE": e(ins["note"]),
        "TILES": "".join(f"<li>{e(x)}</li>" for x in C.INSURERS),
        "LOC_H": e(loc["heading"]), "LOC_A": e(loc["accent"]), "LOC_LEAD": e(loc["lead"]),
        "STREET": e(C.STREET), "CITY": e(C.CITY), "ZIP": e(C.ZIP), "MAP": e(C.MAP),
        "AREAS": "".join(f'<li><a href="{p["path"]}">{e(p["nav"])}</a></li>' for p in areas),
        "DHCS": C.DHCS_LICENSE, "DHCS_EXP": C.DHCS_EXPIRES, "NPI": C.NPI,
        "JC": '<li><b>The Joint Commission</b><span>Accreditation</span></li>' if C.JOINT_COMMISSION else "",
        "Q_H": e(q["heading"]), "Q_A": e(q["accent"]), "FAQ": js(q["items"]),
        "ST_H": e(st["heading"]), "ST_A": e(st["accent"]), "ST_LEAD": e(st["lead"]),
        "CALL_LABEL": e(H["call"]["label"]), "CALL_LINE": e(H["call"]["line"]),
    }
    out = open(TEMPLATE, encoding="utf-8").read()
    for k in sorted(R, key=len, reverse=True):
        out = out.replace(f"%%{k}%%", R[k])
    assert "%%" not in out, out[out.index("%%"):out.index("%%") + 40]
    return out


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
