"""Content for The Healthier Choice Recovery inner pages.

Facts come from the live thehealthierchoicerecovery.com pages (December 2026), rewritten in a
calm, plain, non-judgmental voice. Where the live site was vague or generic, the copy here
stays general rather than inventing specifics. Each page is also exported as a Sanity `page`
document (see sitegen/README.md). Text fields may contain simple inline HTML (<a>, <b>); page
paths are site-relative and match the live URLs, e.g. "partial-hospitalization-program/".

Search this file for CONFIRM to find the facts to check with the client before launch.
"""

ADM = ("818-538-3060", "tel:+18185383060")          # admissions, 24/7
ALT = ("888-842-1420", "tel:+18888421420")          # 888-THC-1420, used in Instagram posts
LIVE = "https://thehealthierchoicerecovery.com"
SITE_URL = "https://thehealthierchoicerecovery.com/"
NAME = "The Healthier Choice Recovery"
SHORT = "THC Recovery"
INSTAGRAM = "https://www.instagram.com/thehealthierchoicerecovery/"

ADDRESS = "15335 Morrison St., Suites 218–220, Sherman Oaks, CA 91403"
STREET, CITY, ZIP = "15335 Morrison St., Suites 218–220", "Sherman Oaks", "91403"
MAP = "https://www.google.com/maps/dir/?api=1&destination=15335+Morrison+St+Sherman+Oaks+CA+91403"

DHCS_LICENSE = "191259AP"
DHCS_EXPIRES = "June 30, 2027"
NPI = "1548959786"
# CONFIRM: the live site shows a Joint Commission logo but never states the accreditation in words.
JOINT_COMMISSION = True

INSURERS = ["Aetna", "Anthem Blue Cross", "Blue Cross Blue Shield", "Beacon Health Options", "Cigna", "Empire",
            "Humana", "UnitedHealthcare", "UMR", "Highmark", "Oscar"]
NOT_ACCEPTED = ["Medi-Cal (Medicaid)", "Medicare"]

# Clinical review shown on health pages. Fill in when a clinician has reviewed the content,
# e.g. dict(name="Jane Doe, MD", role="Medical Director", date="2027-01-15").
REVIEW = dict(name=None, role=None, date=None)
UPDATED = "2026-12-16"

AREAS_NOTE = "Our office is in Sherman Oaks. We do not have a separate office in each area we serve."

PAGES = []


def page(**kw):
    kw.setdefault("blocks", [])
    kw.setdefault("faqs", [])
    kw.setdefault("related", [])
    kw.setdefault("facts", [])
    PAGES.append(kw)
    return kw


LEVELS = ["partial-hospitalization-program/", "intensive-outpatient-program/", "outpatient-program/"]
SUPPORT = ["dual-diagnosis-treatment/", "medication-assisted-treatment/", "aftercare-support/", "family-support/", "sober-living-resources/"]
THERAPIES = ["cognitive-behavioral-therapy/", "dialectical-behavior-therapy/", "motivational-interviewing/", "relapse-prevention-therapy/",
             "trauma-ptsd-therapy/", "life-skills-therapy/", "individual-therapy/", "group-therapy/", "emdr-therapy/", "holistic-therapy/"]

WITHDRAWAL_WARN = ("Do not stop alcohol, benzodiazepines or opioids suddenly on your own. Withdrawal from these can be dangerous. "
                   "Tell our team what you use during your assessment, so we can plan a safe start.")

# ───────────────────────────── ABOUT ─────────────────────────────
page(path="about-us/", section="About", title="About The Healthier Choice Recovery", nav="About us",
     kick="About us", h1="Progress,", accent="not punishment.",
     lead="The Healthier Choice Recovery is an outpatient addiction and mental health treatment center in Sherman Oaks, serving people from across Los Angeles with care that is personal, evidence-based and free of judgment.",
     ghost="about", mood="day",
     summary="Who we are, how we work, and why we do it without judgment.",
     facts=[["Where", "Sherman Oaks, Los Angeles"], ["Levels of care", "PHP, IOP and outpatient"], ["Licensed by", "California DHCS"], ["Admissions", "Open 24/7"]],
     blocks=[
         dict(type="text", h="What we believe,", t="in short.", p=[
             "<span class=big>Recovery looks different for everyone. We meet people where they are, build a plan around their life, and treat substance use as a health condition, not a moral failing.</span>",
             "We are not a one-size-fits-all, 12-step-only program. We use a harm reduction approach: you do not have to promise total abstinence on day one to start getting better. Every step counts, whether that is using less, starting therapy, beginning medication-assisted treatment or stopping completely.",
             "Our team includes a medical doctor, a psychiatrist and licensed therapists, supported by interventionists and admissions staff who answer the phone day and night."],
              link=["How harm reduction works here", "harm-reduction-model/"]),
         dict(type="cards", bg="mist", h="How we work,", t="in practice.", items=[
             ["A plan for one person", "Your treatment plan is built from your history, your goals and your schedule, and it changes as you do."],
             ["No judgment, no pressure", "You can be honest about what you use and how often. That honesty is what makes a plan safe and useful."],
             ["Mind and body together", "Many people live with anxiety, depression or trauma alongside substance use. We treat both at the same time."],
             ["Care around your life", "Outpatient care means you sleep at home or in sober living, and keep as much of your work, school and family life as you can."]]),
         dict(type="links", h="More about", t="us.", paths=["harm-reduction-model/", "licensing-and-accreditation/", "insurance-coverage/", "treatment-programs/", "clinic-locations/", "faqs/"]),
     ])

page(path="harm-reduction-model/", section="About", title="Our harm reduction approach", nav="Harm reduction",
     kick="About · our approach", h1="Every step", accent="counts.",
     lead="Harm reduction is a practical, evidence-based way to lower the risks of substance use while you work toward your goals. It keeps people connected to care, even before they are ready to stop completely.",
     ghost="steps", mood="dawn", health=True,
     summary="Why you do not have to commit to total abstinence to start treatment.",
     facts=[["Start without", "A promise of total abstinence"], ["Ultimate goal", "A healthy life, free of harmful use"], ["Return-to-use rate", "40–60% (NIDA)"], ["Goals can change", "Any time, with your team"]],
     blocks=[
         dict(type="text", h="What harm", t="reduction means.", p=[
             "<span class=big>Not everyone is ready, or able, to stop using substances right away. Harm reduction accepts that, and focuses on keeping people safe and connected to care while they move forward.</span>",
             "It is rooted in respect and dignity. Substance use disorder is a health condition, and the people living with it deserve care, not shame.",
             "Harm reduction is a bridge to treatment, not a replacement for it, and it does not encourage ongoing use. At THC Recovery, a life free of harmful substance use is the goal we work toward together; we simply do not make it the price of walking in the door."]),
         dict(type="cards", bg="mist", h="What it looks like", t="here.", items=[
             ["Medication-assisted treatment", "FDA-approved medications for opioid and alcohol use disorders, alongside counseling."],
             ["Naloxone education", "How to recognize an opioid overdose and use naloxone (Narcan), for you and the people around you."],
             ["Safer-use education", "Honest information that lowers risk while you are still using."],
             ["Therapy and case management", "Individual and group therapy, plus help with the practical things that make recovery harder."],
             ["Relapse prevention planning", "A plan for high-risk moments, written with you, so a slip does not have to become a spiral."],
             ["Family and aftercare support", "Education for the people who love you, and support after your program ends."]]),
         dict(type="steps", h="Progress", t="you can count.", items=[
             ["Using less, or less often", "Fewer days of use, smaller amounts, or avoiding the riskiest combinations."],
             ["Using more safely", "Never using alone, carrying naloxone, testing for fentanyl, not mixing depressants."],
             ["Starting treatment", "Therapy, a structured program or medication-assisted treatment."],
             ["Stopping", "Abstinence, when and if you are ready, with support to keep it."]]),
         dict(type="text", h="Why it", t="matters.", p=[
             "Relapse rates for substance use disorders are estimated at 40% to 60%, similar to other chronic conditions such as diabetes, hypertension and asthma. A return to use is a reason to adjust treatment, not a reason to give up on it.",
             "Overdose remains a leading cause of death in the United States, and fentanyl in the drug supply makes every use riskier. Staying connected to care, and having naloxone nearby, saves lives."]),
     ],
     faqs=[
         ["Is harm reduction only for opioids?", "No. It applies to alcohol, stimulants, prescription drugs and other substances too."],
         ["Does harm reduction mean you are OK with my drug use?", "No. It means we will not refuse to help you because you are not ready to stop completely. We will work with you toward healthier goals, and those goals can change as you do."],
         ["Can my family be involved?", "Yes. Family members can get education and support. We also help families tell the difference between supporting someone and enabling them."],
         ["Can harm reduction be combined with mental health treatment?", "Yes. Many of our clients are treated for anxiety, depression or trauma at the same time."],
         ["I use medical cannabis. Can I still come?", "Yes. Tell our admissions team about it during your assessment, so your treatment plan takes it into account. <!-- CONFIRM: the cannabis policy wording with the client -->"],
         ["Can my goals change?", "Yes. Many people start with a goal of using less and decide later to stop completely. Your plan follows you."],
     ],
     sources=[["National Institute on Drug Abuse: Treatment and Recovery", "https://nida.nih.gov/publications/drugs-brains-behavior-science-addiction/treatment-recovery"],
              ["SAMHSA: Harm Reduction", "https://www.samhsa.gov/find-help/harm-reduction"]],
     related=["medication-assisted-treatment/", "relapse-prevention-therapy/", "admissions/"])

page(path="licensing-and-accreditation/", section="About", title="Licensing and accreditation", nav="Licensing & accreditation",
     kick="About · licensing", h1="Licensed,", accent="and accountable.",
     lead="The Healthier Choice Recovery is licensed by the California Department of Health Care Services (DHCS) to provide outpatient substance use disorder treatment.",
     ghost="licensed", mood="day", no_interlude=True,
     summary="Our DHCS license, NPI and accreditation.",
     facts=[["DHCS license", DHCS_LICENSE], ["License expires", DHCS_EXPIRES], ["NPI", NPI], ["Accreditation", "The Joint Commission" if JOINT_COMMISSION else "In progress"]],
     blocks=[
         dict(type="info", h="Our", t="credentials.", n=2, items=[
             ["California DHCS", f"<p>License number <b>{DHCS_LICENSE}</b>, valid through {DHCS_EXPIRES}. The Department of Health Care Services licenses and certifies alcohol and drug treatment programs in California.</p><p style=\"margin-top:10px\"><a href=\"https://www.dhcs.ca.gov/\">California DHCS website</a></p>"],
             ["National Provider Identifier", f"<p>NPI <b>{NPI}</b>. The NPI is the federal identifier health plans use to recognize a provider.</p>"],
             ["The Joint Commission", "<p>The Joint Commission is an independent, nonprofit organization that accredits health care organizations against national standards for quality and safety.</p>"],
             ["Privacy", "<p>Your calls, records and treatment are kept confidential under HIPAA and federal confidentiality rules for substance use treatment records.</p>"]]),
     ],
     related=["about-us/", "insurance-coverage/", "contact/"])

page(path="insurance-coverage/", section="About", title="Insurance coverage", nav="Insurance",
     kick="Insurance and cost", h1="Check your coverage,", accent="free.",
     lead="We work with most major private insurance plans, and insurance may cover up to 100% of treatment, depending on your plan. We check your benefits for free and explain any costs before you commit.",
     ghost="covered", mood="dawn", no_interlude=True,
     summary="Plans we accept, what is not accepted, and a free benefits check.",
     facts=[["Benefits check", "Free and confidential"], ["Most major plans", "Accepted"], ["Not accepted", "Medi-Cal or Medicare"], ["No insurance?", "Ask about cash pay and financing"]],
     blocks=[
         dict(type="insurance", h="Verify your", t="insurance.", lead="Share your plan details and our admissions team will call you back with your benefits. It takes about two minutes."),
         dict(type="chips", bg="mist", h="Plans we", t="work with.", lead="Coverage depends on your specific plan. If yours is not listed, call us: we may still be able to help.", items=INSURERS),
         dict(type="text", h="What it", t="costs.", p=[
             "The cost of treatment depends on your plan and the level of care you need. Partial hospitalization costs more than outpatient care, and every plan has its own deductible and co-insurance.",
             "We are not able to accept Medi-Cal (California's Medicaid program) or Medicare. If you do not have private insurance, ask our team about cash-pay rates and financing."]),
     ],
     faqs=[
         ["Is checking my insurance really free?", "Yes. There is no cost and no commitment. We contact your insurance company and explain what is covered."],
         ["Will my employer find out?", "No. Your insurance check and your treatment are confidential."],
         ["Do you accept Medi-Cal or Medicare?", "No. We work with private insurance plans, and offer cash-pay and financing options."],
     ],
     related=["admissions/", "treatment-programs/", "faqs/"])

# ───────────────────────────── PROGRAMS ─────────────────────────────
page(path="treatment-programs/", section="Programs", title="Treatment programs", nav="All programs",
     kick="Treatment programs", h1="Three levels of care,", accent="one plan.",
     lead="We offer partial hospitalization, intensive outpatient and outpatient programs, plus dual diagnosis treatment, medication-assisted treatment and support for families. You can move between levels as you progress.",
     ghost="programs", mood="day",
     summary="PHP, IOP and outpatient care, and how they fit together.",
     blocks=[
         dict(type="programs", h="Levels", t="of care.", paths=LEVELS),
         dict(type="finder", bg="mist", h="Not sure", t="which fits?"),
         dict(type="programs", h="Support", t="alongside treatment.", paths=SUPPORT),
         dict(type="links", bg="mist", h="Therapies", t="we use.", paths=["cognitive-behavioral-therapy/", "dialectical-behavior-therapy/", "emdr-therapy/"], link=["All therapies", "therapies/"]),
     ])

page(path="partial-hospitalization-program/", section="Programs", title="Partial hospitalization program (PHP)", nav="Partial hospitalization (PHP)", big="PHP",
     group="Levels of care",
     kick="Programs · level 1", h1="Our most structured", accent="day program.",
     lead="Partial hospitalization gives you a full day of treatment, up to five days a week, and you go home or to sober living each evening.",
     ghost="PHP", mood="dawn", health=True,
     summary="A full day of treatment, up to five days a week, home each evening.",
     facts=[["Hours a day", "4 to 8, depending on your plan"], ["Days a week", "Up to 5"], ["You sleep", "At home or in sober living"], ["Steps down to", "IOP, then outpatient"]],
     blocks=[
         dict(type="text", h="Who PHP", t="is for.", p=[
             "<span class=big>PHP is for people who need more support than weekly therapy can give, but who do not need to stay overnight in a hospital or residential program.</span>",
             "It often fits when substance use or mental health is getting in the way of most of your day, when you have tried less intensive care and it has not been enough, or when you are stepping down from a residential stay or detox."]),
         dict(type="cards", bg="mist", h="What a", t="day includes.", items=[
             ["Group therapy", "Skills groups and process groups with peers who understand."],
             ["Individual therapy", "Regular one-to-one sessions with your therapist."],
             ["CBT and DBT skills", "Practical tools for cravings, stress and difficult emotions."],
             ["Psychoeducation", "How addiction, mental health and recovery work, in plain terms."],
             ["Medical and psychiatric care", "Access to our medical doctor and psychiatrist, including medication when it helps."],
             ["Holistic groups", "Mindfulness, yoga, art and music, for the parts of recovery talk cannot reach."]]),
         dict(type="text", h="After", t="PHP.", p=[
             "Most people step down to our intensive outpatient program as they get stronger, then to outpatient care. Moving down a level is a sign of progress, and your therapist plans each step with you."],
              link=["About IOP", "intensive-outpatient-program/"]),
     ],
     faqs=[
         ["Is PHP the same as inpatient rehab?", "No. In PHP you receive treatment during the day and go home or to sober living at night."],
         ["Can I work while in PHP?", "PHP takes up most of the day, so most people take time off or reduce their hours. IOP and outpatient care are easier to fit around work."],
         ["How long does PHP last?", "It depends on your progress and your plan. Your team reviews it with you regularly."],
         ["Is PHP covered by insurance?", "Many private plans cover PHP. We check your benefits for free."],
     ],
     related=["intensive-outpatient-program/", "sober-living-resources/", "insurance-coverage/"])

page(path="intensive-outpatient-program/", section="Programs", title="Intensive outpatient program (IOP)", nav="Intensive outpatient (IOP)", big="IOP",
     group="Levels of care",
     kick="Programs · level 2", h1="Real treatment,", accent="around your life.",
     lead="Our intensive outpatient program gives you several sessions a week, planned around work, school and family. Many people start here, and many step down to it from PHP.",
     ghost="IOP", mood="day", health=True,
     summary="Several sessions a week, planned around work, school and family.",
     facts=[["Sessions", "Several a week"], ["Fits around", "Work, school and family"], ["You sleep", "At home or in sober living"], ["Steps down to", "Outpatient care"]],
     blocks=[
         dict(type="text", h="Who IOP", t="is for.", p=[
             "<span class=big>IOP is for people who need real structure and support, but are able to keep up with daily life between sessions.</span>",
             "It works well as a first step for many people, and as the next step after PHP. You practice new skills in your real life, then bring what happened back to your groups and your therapist."]),
         dict(type="cards", bg="mist", h="What", t="IOP includes.", items=[
             ["Group therapy", "The heart of IOP: learning from and with other people in recovery."],
             ["Individual therapy", "One-to-one sessions to work on what matters most to you."],
             ["Relapse prevention", "Spotting triggers early and planning for high-risk moments."],
             ["Medication support", "Access to our medical team and psychiatrist when you need it."]]),
     ],
     faqs=[
         ["Can I keep working during IOP?", "Yes. IOP is designed to fit around work, school and family."],
         ["How is IOP different from PHP?", "PHP is most of the day, up to five days a week. IOP is fewer hours, spread over several days."],
         ["How long is IOP?", "It depends on your progress. Your team reviews your plan with you regularly."],
     ],
     related=["partial-hospitalization-program/", "outpatient-program/", "relapse-prevention-therapy/"])

page(path="outpatient-program/", section="Programs", title="Outpatient program (OP)", nav="Outpatient (OP)", big="OP",
     group="Levels of care",
     kick="Programs · level 3", h1="Steady support,", accent="lighter schedule.",
     lead="Outpatient care gives you regular therapy on a lighter schedule. It is a good first step for some people, and the next step after IOP for many others.",
     ghost="OP", mood="dusk", health=True,
     summary="Regular therapy on a lighter schedule, often a step down from IOP.",
     facts=[["Schedule", "Lighter than IOP"], ["Often follows", "IOP"], ["Good for", "Keeping momentum"], ["Can step up", "If you need more support"]],
     blocks=[
         dict(type="text", h="Who outpatient", t="care is for.", p=[
             "<span class=big>Outpatient care is for people with a stable routine who want ongoing support, and for people finishing a more intensive program.</span>",
             "You keep meeting with your therapist and, if it helps, a group. If things get harder, you can step back up to IOP without starting over."]),
         dict(type="list", bg="mist", h="What", t="it includes.", items=["Individual therapy", "Group therapy, if it helps you", "Relapse prevention planning", "Medication management with our medical team", "Help planning aftercare and community support"]),
     ],
     related=["intensive-outpatient-program/", "aftercare-support/", "individual-therapy/"])

page(path="dual-diagnosis-treatment/", section="Programs", title="Dual diagnosis treatment", nav="Dual diagnosis", big="Dual",
     group="Support",
     kick="Programs · co-occurring care", h1="Substance use and mental health,", accent="treated together.",
     lead="Many people who struggle with substance use also live with anxiety, depression, trauma or another mental health condition. Dual diagnosis treatment cares for both at the same time, with one team and one plan.",
     ghost="both", mood="dusk", health=True,
     summary="Mental health and substance use, treated together by one team.",
     facts=[["One team", "Therapists, a psychiatrist and a doctor"], ["One plan", "For both conditions"], ["Available in", "PHP, IOP and outpatient"], ["Common pairings", "Anxiety, depression, PTSD"]],
     blocks=[
         dict(type="text", h="Why treat", t="both at once.", p=[
             "<span class=big>When only one condition is treated, the other often pulls people back. Anxiety can drive drinking; drinking can deepen depression.</span>",
             "Integrated care looks at how the two affect each other, so the skills you learn and any medication you take work on both."]),
         dict(type="chips", bg="mist", h="Conditions we", t="often see.", items=["Depression", "Anxiety", "PTSD and trauma", "Bipolar disorder", "ADHD", "Panic attacks", "Insomnia"]),
         dict(type="selfcheck", tool="phq9", h="A quick", t="mood check."),
     ],
     faqs=[["Do I need a diagnosis before I come?", "No. Our team will assess you and explain what we find."],
           ["Will I have to take psychiatric medication?", "Only if you and our psychiatrist agree it would help. Many people benefit from therapy alone."]],
     related=["trauma-ptsd-therapy/", "medication-assisted-treatment/", "partial-hospitalization-program/"])

page(path="medication-assisted-treatment/", section="Programs", title="Medication-assisted treatment (MAT)", nav="Medication-assisted treatment", big="MAT",
     group="Support",
     kick="Programs · MAT", h1="Medication,", accent="plus support.",
     lead="Medication-assisted treatment combines FDA-approved medications with counseling to treat opioid and alcohol use disorders. It eases cravings and withdrawal, and lowers the risk of overdose.",
     ghost="MAT", mood="day", health=True, crisis=True,
     summary="FDA-approved medications with counseling, for opioid and alcohol use disorders.",
     facts=[["For", "Opioid and alcohol use disorders"], ["Combined with", "Therapy and support"], ["Helps with", "Cravings and withdrawal"], ["Prescribed by", "Our medical team"]],
     blocks=[
         dict(type="text", h="How MAT", t="works.", p=[
             "<span class=big>Medications for opioid use disorder steady brain chemistry, so cravings and withdrawal stop running the day. That gives therapy room to work.</span>",
             "For opioid use disorder, the main medications are buprenorphine, naltrexone and methadone. Methadone is only dispensed through licensed opioid treatment programs; we can coordinate with one if it is the right fit. For alcohol use disorder, naltrexone and acamprosate are common options.",
             "Our medical team talks through the options with you, including how each one works, side effects and how long you might take it."]),
         dict(type="cards", bg="mist", h="What MAT", t="is not.", items=[
             ["Not trading one addiction for another", "Taken as prescribed, these medications treat a medical condition, the same way insulin treats diabetes."],
             ["Not a shortcut", "Medication works best alongside therapy and support, and that is how we use it."],
             ["Not forever, unless it helps", "Some people take MAT for months, some for years. The decision is yours and your doctor's."]]),
         dict(type="text", h="Withdrawal", t="safety.", p=[WITHDRAWAL_WARN, "If you have been using opioids, carry naloxone (Narcan) and make sure the people around you know how to use it. Ask us for naloxone education."]),
     ],
     sources=[["SAMHSA: Medications for Substance Use Disorders", "https://www.samhsa.gov/substance-use/treatment/options"],
              ["NIDA: Opioids", "https://nida.nih.gov/research-topics/opioids"]],
     related=["opioid-addiction/", "fentanyl-addiction/", "alcohol-addiction/"])

page(path="aftercare-support/", section="Programs", title="Aftercare support", nav="Aftercare support", big="Next",
     group="Support",
     kick="Programs · aftercare", h1="Recovery keeps going,", accent="so do we.",
     lead="Finishing a program is a milestone, not an ending. Aftercare keeps you connected: ongoing therapy, alumni and peer support, and a plan for the moments that test you.",
     ghost="after", mood="dusk",
     summary="Ongoing therapy, peer support and a plan for after your program.",
     blocks=[
         dict(type="list", h="What aftercare", t="can include.", items=["Step-down outpatient sessions", "A written relapse prevention plan", "Connections to community and peer support groups", "Sober living referrals, if you want them", "Check-ins with your care team", "Medication follow-up with your prescriber"]),
     ],
     related=["relapse-prevention-therapy/", "sober-living-resources/", "outpatient-program/"])

page(path="family-support/", section="Programs", title="Family support", nav="Family support", big="Family",
     group="Support",
     kick="Programs · families", h1="Addiction affects the whole family.", accent="So does recovery.",
     lead="Family members can get education, support and practical guidance, so they can help without burning out, and support without enabling.",
     ghost="family", mood="dawn",
     summary="Education and support for the people who love someone in treatment.",
     blocks=[
         dict(type="cards", h="How we help", t="families.", items=[
             ["Family sessions", "With your loved one's consent, sessions that bring family into the plan."],
             ["Education", "What addiction is, how treatment works and what to expect along the way."],
             ["Boundaries", "How to support someone without enabling their use."],
             ["Naloxone training", "How to recognize an overdose and respond."]]),
         dict(type="text", bg="mist", h="Calling for", t="someone else?", p=["You can call us for a family member or friend. We will listen, explain the options and help you think about how to talk with them."],
              link=["How admissions works", "admissions/"]),
     ],
     related=["admissions/", "harm-reduction-model/", "faqs/"])

page(path="sober-living-resources/", section="Programs", title="Sober living resources", nav="Sober living resources", big="Home",
     group="Support",
     kick="Programs · sober living", h1="A steadier place", accent="to come home to.",
     lead="Sober living homes offer a substance-free, structured place to live while you attend outpatient treatment. We can help you find options in the Los Angeles area.",
     ghost="home", mood="dusk",
     summary="Help finding structured, substance-free housing during treatment.",
     blocks=[
         dict(type="text", h="Why some people", t="choose sober living.", p=[
             "If home is not a safe or steady place to recover right now, sober living can give you routine, accountability and people who are working toward the same thing.",
             "Many PHP and IOP clients live in sober living during treatment. Ask our admissions team about options near Sherman Oaks."]),
     ],
     related=["partial-hospitalization-program/", "aftercare-support/", "clinic-locations/"])

# ───────────────────────────── THERAPIES ─────────────────────────────
page(path="therapies/", section="Therapies", title="Therapies we use", nav="All therapies",
     kick="Therapies", h1="Evidence-based therapy,", accent="fitted to you.",
     lead="Your plan draws on several proven therapies, chosen for what you are working on. Here is what each one is, in plain terms.",
     ghost="therapy", mood="dawn",
     summary="The therapies behind our programs, explained simply.",
     blocks=[dict(type="links", h="Our", t="therapies.", paths=THERAPIES)])


def therapy(slug, title, nav, h1, accent, lead, summary, what, helps, looks, mood="day", faqs=None, big=None):
    page(path=f"{slug}/", section="Therapies", title=title, nav=nav, kick="Therapies", h1=h1, accent=accent, lead=lead, ghost=big or nav.split()[0].lower(),
         mood=mood, summary=summary, health=True, big=big, group="Therapies",
         blocks=[
             dict(type="text", h="What it", t="is.", p=what),
             dict(type="list", bg="mist", h="What it", t="helps with.", items=helps),
             dict(type="text", h="What it", t="looks like here.", p=looks),
         ],
         faqs=faqs or [], related=[x for x in THERAPIES if x != f"{slug}/"][:3])


therapy("cognitive-behavioral-therapy", "Cognitive behavioral therapy (CBT)", "CBT", "Change the thought,", "change the pattern.",
        "CBT helps you notice the thoughts and beliefs that drive substance use and difficult feelings, and practice new ways to respond.",
        "Practical skills for the thoughts that drive use.",
        ["<span class=big>Thoughts, feelings and actions feed each other. CBT works on that loop, one situation at a time.</span>",
         "It is structured, goal-focused and practical. You learn skills in session and try them in your week."],
        ["Cravings and triggers", "Anxiety and depression", "Negative self-talk", "Problem solving under stress"],
        ["CBT runs through our groups and individual sessions in PHP, IOP and outpatient care. Expect worksheets, real examples from your life, and practice between sessions."], big="CBT")
therapy("dialectical-behavior-therapy", "Dialectical behavior therapy (DBT)", "DBT", "Hold on through", "the hard moments.",
        "DBT teaches skills to ride out intense emotions and urges without making things worse, while building a life that feels worth living.",
        "Skills for intense emotions, urges and relationships.",
        ["<span class=big>DBT balances acceptance and change: accepting where you are, while working to change what is not working.</span>",
         "It teaches four skill sets: mindfulness, distress tolerance, emotion regulation and interpersonal effectiveness."],
        ["Intense or fast-changing emotions", "Urges to use or self-harm", "Conflict in relationships", "Impulsive decisions"],
        ["DBT skills are taught in group, then practiced with your therapist. Many people keep a skills card on their phone for hard moments."], mood="dusk", big="DBT")
therapy("motivational-interviewing", "Motivational interviewing", "Motivational interviewing", "Find your own", "reasons.",
        "Motivational interviewing is a conversation, not a lecture. It helps you explore mixed feelings about change and find reasons that are yours.",
        "A respectful conversation about change, on your terms.",
        ["<span class=big>Most people feel two ways about changing. That is normal, and it is where motivational interviewing starts.</span>",
         "Your therapist listens, reflects and asks questions that help you hear your own reasons, without pressure or judgment."],
        ["Feeling stuck or unsure about change", "Starting treatment", "Staying engaged when it gets hard"],
        ["It shapes how our whole team talks with you, from the first admissions call onward."], mood="dawn", big="MI")
therapy("relapse-prevention-therapy", "Relapse prevention", "Relapse prevention", "Plan for the moments", "that test you.",
        "Relapse prevention helps you spot your personal warning signs and high-risk situations early, and decide in advance what you will do.",
        "Spot warning signs early and plan what to do.",
        ["<span class=big>Relapse is usually a process, not a single moment. It often starts with stress, isolation or old routines, long before the first drink or use.</span>",
         "You build a written plan: your triggers, your early signs, the people you will call and the steps you will take."],
        ["High-risk situations", "Early warning signs", "Getting back on track after a slip"],
        ["Every client leaves with a relapse prevention plan, built with their therapist and updated as life changes."], big="Plan")
therapy("trauma-ptsd-therapy", "Trauma and PTSD therapy", "Trauma & PTSD", "Care that understands", "what happened.",
        "Many people who struggle with substance use have lived through trauma. Trauma-informed therapy treats that history with care, at a pace that feels safe.",
        "Trauma-informed care, at a pace that feels safe.",
        ["<span class=big>Substances can become a way to cope with memories, fear and numbness. Treating the trauma makes recovery more stable.</span>",
         "Trauma-informed care means safety, choice and trust come first. You decide what to share and when."],
        ["PTSD symptoms such as flashbacks and nightmares", "Hypervigilance and anxiety", "Numbness and avoidance", "Using to cope with memories"],
        ["Depending on your needs, trauma work may include CBT-based approaches, EMDR and skills for grounding yourself when memories come up."], mood="dusk", big="Safe")
therapy("life-skills-therapy", "Life skills", "Life skills", "The everyday", "parts of recovery.",
        "Life skills work helps with the practical things that make recovery easier to keep: routines, money, work, communication and taking care of yourself.",
        "Routines, money, work and the practical side of recovery.",
        ["<span class=big>Recovery happens in ordinary days. Life skills make those days more manageable.</span>"],
        ["Daily routines and sleep", "Budgeting and paperwork", "Job searching and work stress", "Healthy communication"],
        ["Life skills groups run alongside therapy in our programs, with practical tasks you can use right away."], mood="dawn", big="Life")
therapy("individual-therapy", "Individual therapy", "Individual therapy", "One-to-one,", "at your pace.",
        "Individual therapy is your private time with a licensed therapist, to work on what matters most to you.",
        "Private sessions with your own therapist.",
        ["<span class=big>Some things are easier to say to one person. Individual therapy is where your plan comes together.</span>"],
        ["Personal goals and setbacks", "Mental health symptoms", "Relationships and family", "Planning your next step"],
        ["Every client has a primary therapist. How often you meet depends on your level of care."], big="1:1")
therapy("group-therapy", "Group therapy", "Group therapy", "You are not", "the only one.",
        "Group therapy brings people in recovery together, guided by a therapist, to learn skills and support each other.",
        "Learn and heal alongside people who understand.",
        ["<span class=big>Hearing someone describe exactly what you have felt is one of the most powerful parts of treatment.</span>",
         "Groups are confidential, respectful and led by a licensed clinician."],
        ["Feeling isolated", "Practicing new skills", "Giving and getting honest feedback"],
        ["Groups are a core part of PHP and IOP. They range from skills-based groups to process groups where you talk through what is happening."], mood="dusk", big="Group")
therapy("emdr-therapy", "EMDR therapy", "EMDR", "Process memories,", "without reliving them.",
        "Eye movement desensitization and reprocessing (EMDR) helps the brain process distressing memories, so they lose some of their emotional charge.",
        "A structured therapy that helps process distressing memories.",
        ["<span class=big>EMDR uses guided eye movements or tapping while you briefly focus on a memory, helping it settle like other memories do.</span>",
         "It is structured, follows set phases, and starts with making sure you have skills to stay grounded."],
        ["Trauma and PTSD", "Distressing memories", "Anxiety linked to past events"],
        ["EMDR is offered as part of individual therapy, when you and your therapist agree it fits."], big="EMDR")
therapy("holistic-therapy", "Holistic therapy", "Holistic therapy", "Mind, body,", "and everything in between.",
        "Holistic therapies such as yoga, mindfulness, art and music support the whole person, alongside evidence-based treatment.",
        "Yoga, mindfulness, art and music, alongside therapy.",
        ["<span class=big>Some of recovery happens without words. Holistic therapies give you other ways to calm the body, notice feelings and express yourself.</span>"],
        ["Stress and restlessness", "Sleep", "Expressing feelings", "Finding healthy ways to unwind"],
        ["Holistic groups such as yoga, mindfulness, art and music are part of our day programs."], mood="dawn", big="Whole")

# ───────────────────────────── ADDICTIONS ─────────────────────────────
ATAGS = [("all", "All"), ("alcohol", "Alcohol"), ("opioids", "Opioids"), ("stimulants", "Stimulants"), ("sedatives", "Sedatives"), ("other", "Other")]

page(path="addictions/", section="Addictions", title="Addictions we treat", nav="All addictions",
     kick="Addictions we treat", h1="Whatever you use,", accent="we can help.",
     lead="We treat alcohol, opioid, stimulant, prescription drug and polysubstance use, together with the mental health conditions that often come with them.",
     ghost="help", mood="dusk",
     summary="Alcohol, opioids, stimulants, prescription drugs and more.",
     blocks=[dict(type="conditions"),
             dict(type="text", bg="mist", h="Do not stop", t="suddenly on your own.", p=[WITHDRAWAL_WARN], link=["How we help with withdrawal", "medication-assisted-treatment/"])])


def addiction(slug, name, nav, tags, big, lead, summary, what, signs, risks, how, faqs, sources, mood="day", crisis=False, tool=None, urgent=(), group="Substances"):
    blocks = [
        dict(type="text", h="Understanding", t=f"{name.lower()}.", p=what),
        dict(type="signs", bg="mist", h="Signs it may be", t="time for help.", items=signs, urgent=list(urgent),
             rules=[[4, "It may be time to talk to someone.", "Several of these together are worth taking seriously. A confidential call can help you sort out what kind of support fits."],
                    [1, "Keep an eye on it.", "One or two signs do not mean addiction, but they are worth noticing. If they grow, call us."]]),
    ]
    if tool:
        blocks.append(dict(type="selfcheck", tool=tool, h="A quick", t="self-check."))
    blocks += [
        dict(type="text", h="Risks to", t="know about.", p=risks),
        dict(type="cards", bg="mist", h="How we", t="treat it.", items=how),
    ]
    page(path=f"{slug}/", section="Addictions", title=f"{name} treatment", nav=nav, kick="Addictions we treat", h1=f"{name},", accent="treated with respect.",
         lead=lead, ghost=big, mood=mood, summary=summary, health=True, crisis=crisis, tags=tags, group=group, big=big,
         blocks=blocks, faqs=faqs, sources=sources, related=["treatment-programs/", "dual-diagnosis-treatment/", "admissions/"])


HOW_STD = [["A safe start", "An assessment of what you use, how much and how often, so we can plan for withdrawal safely."],
           ["The right level of care", "PHP, IOP or outpatient, with the option to step up or down."],
           ["Therapy that works", "CBT, DBT, motivational interviewing and relapse prevention, in groups and one-to-one."],
           ["Mental health care", "Treatment for anxiety, depression or trauma at the same time."]]

addiction("alcohol-addiction", "Alcohol addiction", "Alcohol", "alcohol sedatives", "Alcohol",
          "Alcohol use disorder is common, treatable and nothing to be ashamed of. We help people cut back or stop drinking safely, and build a life that does not revolve around it.",
          "Help to cut back or stop drinking, safely.",
          ["<span class=big>Alcohol use disorder means drinking has become hard to control, even when it is causing problems.</span>",
           "It can develop slowly, and it often sits alongside anxiety, depression or sleep problems."],
          ["Drinking more, or for longer, than you meant to", "Trying to cut down and not managing it", "Needing more to feel the same effect", "Shaking, sweating or anxiety when you stop", "Drinking to steady yourself in the morning", "Missing work, school or family commitments", "Keeping drinking despite health or relationship problems", "Hiding how much you drink"],
          ["Alcohol withdrawal can be dangerous, and can cause seizures in people who drink heavily every day. Do not stop suddenly on your own: call us, and we will help you plan a safe start, including medical detox if you need it."],
          HOW_STD[:1] + [["Medication", "Naltrexone or acamprosate can reduce cravings for some people."]] + HOW_STD[1:],
          [["Do I need detox before starting?", "Possibly. If you drink heavily every day, you may need medically supervised withdrawal first. Our team will assess this with you."],
           ["Can I just cut back?", "For some people, yes. Harm reduction means we can start with your goals and adjust together."]],
          [["NIAAA: Alcohol's Effects on Health", "https://www.niaaa.nih.gov/alcohols-effects-health"]], tool="auditc", urgent=[3, 4])

addiction("opioid-addiction", "Opioid addiction", "Opioids", "opioids", "Opioids",
          "Opioid use disorder is a medical condition with effective treatment. Medication-assisted treatment and therapy together lower the risk of overdose and help people stay in recovery.",
          "Medication-assisted treatment and therapy for opioid use disorder.",
          ["<span class=big>Opioids include prescription painkillers such as oxycodone and hydrocodone, and illegal drugs such as heroin and fentanyl.</span>",
           "Regular use changes the brain's reward and stress systems, which is why stopping is so hard without support."],
          ["Taking more than prescribed, or without a prescription", "Running out of prescriptions early", "Withdrawal symptoms such as aches, sweating and stomach upset", "Cravings that are hard to ignore", "Doctor shopping or buying pills", "Using to feel normal, not to feel good", "Pulling away from family and friends", "Having needed naloxone (Narcan)"],
          ["Overdose risk is high, especially after a break from using, when tolerance drops. Fentanyl is now common in the illegal drug supply, including in counterfeit pills.",
           "Carry naloxone, never use alone, and call 911 if someone will not wake up or is breathing slowly."],
          [["Medication-assisted treatment", "Buprenorphine, naltrexone or methadone, with counseling."]] + HOW_STD[1:] + [["Naloxone education", "For you and the people around you."]],
          [["Will I be judged for my use?", "No. Opioid use disorder is a medical condition, and we treat it that way."],
           ["Is MAT required?", "No, but it is one of the most effective treatments for opioid use disorder, and we will talk it through with you."]],
          [["NIDA: Opioids", "https://nida.nih.gov/research-topics/opioids"], ["SAMHSA National Helpline", "https://www.samhsa.gov/find-help/national-helpline"]],
          mood="dusk", crisis=True, urgent=[7], group="Opioids")

addiction("fentanyl-addiction", "Fentanyl addiction", "Fentanyl", "opioids", "Fentanyl",
          "Fentanyl is a powerful synthetic opioid, and it is now in much of the illegal drug supply. Treatment works, and staying connected to care is one of the best protections against overdose.",
          "Treatment for fentanyl use, with overdose prevention at the center.",
          ["<span class=big>Fentanyl is many times stronger than heroin or morphine, so a very small amount can cause an overdose.</span>",
           "Many people use fentanyl without knowing it, in counterfeit pills or mixed into other drugs."],
          ["Using pills bought outside a pharmacy", "Increasing tolerance", "Strong withdrawal within hours of last use", "Cravings that shape the day", "Close calls, or needing naloxone", "Money, work or legal problems from use"],
          ["Fentanyl overdose can happen quickly. Carry naloxone, never use alone, and use fentanyl test strips if you are still using.",
           "If someone is unresponsive, call 911, give naloxone and stay with them."],
          [["Medication-assisted treatment", "Buprenorphine and other medications, started safely by our medical team."]] + HOW_STD[1:],
          [["Can fentanyl withdrawal be managed as an outpatient?", "Often, with medication and close medical support. Our team will tell you if a higher level of care is safer to start."]],
          [["NIDA: Fentanyl", "https://nida.nih.gov/research-topics/fentanyl"]], mood="dusk", crisis=True, urgent=[4], group="Opioids")

addiction("heroin-addiction", "Heroin addiction", "Heroin", "opioids", "Heroin",
          "Heroin use disorder is treatable. Medication, therapy and steady support help people stop using and rebuild their lives.",
          "Medication and therapy for heroin use disorder.",
          ["<span class=big>Heroin is an opioid. Today, much of what is sold as heroin also contains fentanyl, which raises the risk of overdose sharply.</span>"],
          ["Needing more to feel the same effect", "Withdrawal when you stop", "Using despite health problems", "Injection-related infections", "Financial or legal problems from use", "Needing naloxone"],
          ["Overdose risk is highest after a break from use. Carry naloxone and never use alone. Sharing needles spreads HIV and hepatitis C."],
          [["Medication-assisted treatment", "To ease withdrawal and cravings."]] + HOW_STD[1:],
          [["Is it too late to get help?", "No. People recover from heroin addiction at every age and stage."]],
          [["NIDA: Heroin", "https://nida.nih.gov/research-topics/heroin"]], mood="dusk", crisis=True, urgent=[5], group="Opioids")

addiction("prescription-drug-addiction", "Prescription drug addiction", "Prescription drugs", "opioids sedatives stimulants", "Rx",
          "Prescription painkillers, sedatives and stimulants can lead to addiction, even when they started with a real prescription. Treatment helps you get back in control.",
          "Help with painkillers, sedatives and stimulants.",
          ["<span class=big>Medicines that help when taken as prescribed can become a problem when the dose creeps up or the reasons change.</span>"],
          ["Taking more or more often than prescribed", "Running out early", "Getting prescriptions from more than one doctor", "Taking someone else's medication", "Feeling you cannot get through the day without it", "Withdrawal when you stop"],
          [WITHDRAWAL_WARN],
          HOW_STD + [["Working with your doctors", "With your consent, we coordinate with the clinicians who prescribe for you."]],
          [["What if I still need medication for pain or anxiety?", "We will work with you and your doctors on safer ways to manage it."]],
          [["NIDA: Prescription Medicines", "https://nida.nih.gov/research-topics/prescription-medicines"]], group="Prescription drugs")

addiction("benzodiazepine-addiction", "Benzodiazepine addiction", "Benzodiazepines", "sedatives", "Benzos",
          "Benzodiazepines such as alprazolam (Xanax), clonazepam and lorazepam can cause dependence, even at prescribed doses. Coming off them safely takes a careful, medically guided plan.",
          "A careful, medically guided plan for benzodiazepine dependence.",
          ["<span class=big>Benzodiazepines calm the brain quickly. Over time, the brain adjusts, and stopping can cause rebound anxiety, insomnia and, in some cases, seizures.</span>"],
          ["Needing a higher dose for the same effect", "Anxiety between doses", "Taking more than prescribed", "Mixing with alcohol or opioids", "Memory gaps", "Feeling unable to stop"],
          ["Never stop benzodiazepines suddenly on your own: withdrawal can cause seizures. A slow, supervised taper is the safe way.",
           "Mixing benzodiazepines with alcohol or opioids greatly increases the risk of overdose."],
          [["A supervised taper", "Planned with our medical team, at a pace that is safe for you."]] + HOW_STD[1:],
          [["How long does a taper take?", "It depends on the medication, the dose and how long you have taken it. It is often weeks to months."]],
          [["FDA: Benzodiazepine boxed warning", "https://www.fda.gov/drugs/drug-safety-and-availability/fda-requiring-boxed-warning-updated-improve-safe-use-benzodiazepine-drug-class"]],
          mood="dusk", urgent=[3], group="Prescription drugs")

addiction("xanax-addiction", "Xanax addiction", "Xanax", "sedatives", "Xanax",
          "Xanax (alprazolam) is a fast-acting benzodiazepine. Dependence can build quickly, and counterfeit Xanax bars may contain fentanyl. We help people come off it safely.",
          "Safe, supervised help coming off Xanax.",
          ["<span class=big>Xanax works fast and wears off fast, which can create a cycle of relief and rebound anxiety.</span>"],
          ["Taking it more often to manage anxiety", "Buying bars outside a pharmacy", "Mixing with alcohol", "Anxiety or panic when a dose wears off", "Trouble sleeping without it"],
          ["Do not stop Xanax suddenly: withdrawal can cause seizures. Pills bought outside a pharmacy may contain fentanyl."],
          [["A supervised taper", "With our medical team, at a safe pace."], ["Anxiety treatment", "CBT and other tools to manage anxiety without relying on Xanax."]] + HOW_STD[1:2],
          [], [["FDA: Benzodiazepine boxed warning", "https://www.fda.gov/drugs/drug-safety-and-availability/fda-requiring-boxed-warning-updated-improve-safe-use-benzodiazepine-drug-class"]],
          mood="dusk", urgent=[1], group="Prescription drugs")

addiction("adderall-addiction", "Adderall addiction", "Adderall", "stimulants", "Adderall",
          "Adderall and other prescription stimulants can be misused to study, work or stay awake. Over time, that can turn into dependence. We help people step back and find steadier ways to function.",
          "Help with prescription stimulant misuse.",
          ["<span class=big>Prescription stimulants are effective medicines for ADHD. Taken in higher doses or without a prescription, they can lead to dependence.</span>"],
          ["Taking more than prescribed, or without a prescription", "Feeling unable to work or study without it", "Sleep problems", "Anxiety, irritability or a racing heart", "Crashing when it wears off"],
          ["High doses can cause heart problems, anxiety and paranoia. Pills bought outside a pharmacy may contain methamphetamine or fentanyl."],
          HOW_STD[1:] + [["ADHD care", "If you have ADHD, we help you and your doctors find a safer plan."]],
          [], [["NIDA: Prescription Stimulants", "https://nida.nih.gov/research-topics/prescription-medicines"]], group="Stimulants")

addiction("meth-addiction", "Meth addiction", "Meth", "stimulants", "Meth",
          "Methamphetamine use disorder is treatable. Behavioral therapies, steady routines and support for mental health help people stop and stay stopped.",
          "Therapy-led treatment for methamphetamine use.",
          ["<span class=big>Meth is a powerful stimulant. It floods the brain with dopamine, and recovery takes time while the brain rebalances.</span>"],
          ["Staying awake for long stretches", "Paranoia or hallucinations", "Weight loss and dental problems", "Intense cravings", "Depression and exhaustion after use"],
          ["Meth can cause heart problems, psychosis and overdose, and is increasingly mixed with fentanyl."],
          [["Behavioral therapy", "CBT and contingency-based approaches are among the most effective treatments for stimulant use."]] + HOW_STD[1:],
          [], [["NIDA: Methamphetamine", "https://nida.nih.gov/research-topics/methamphetamine"]], mood="dusk", group="Stimulants")

addiction("cocaine-addiction", "Cocaine addiction", "Cocaine", "stimulants", "Cocaine",
          "Cocaine use can move quickly from occasional to compulsive. Treatment helps you understand the pattern, manage cravings and protect your health.",
          "Help with cocaine use and cravings.",
          ["<span class=big>Cocaine's high is short, which can lead to using again and again in a single session.</span>"],
          ["Using more often or in larger amounts", "Spending more than you can afford", "Anxiety or paranoia", "Chest pain or a racing heart", "Using with alcohol"],
          ["Cocaine strains the heart and can cause heart attack or stroke, even in young people. Fentanyl contamination is increasingly common."],
          HOW_STD[1:],
          [], [["NIDA: Cocaine", "https://nida.nih.gov/research-topics/cocaine"]], group="Stimulants")

addiction("kratom-addiction", "Kratom addiction", "Kratom", "other opioids", "Kratom",
          "Kratom is sold as a supplement, but regular use can lead to dependence and withdrawal similar to opioids. We help people come off it safely.",
          "Help with kratom dependence and withdrawal.",
          ["<span class=big>Kratom acts on some of the same brain receptors as opioids. It is legal to buy in many places, which can make dependence easy to miss.</span>"],
          ["Using several times a day", "Withdrawal symptoms between doses", "Needing more for the same effect", "Using to manage pain or mood", "Trouble stopping"],
          ["Kratom is not regulated, so strength and contents vary. Combining it with other substances adds risk."],
          HOW_STD,
          [], [["NIDA: Kratom", "https://nida.nih.gov/research-topics/kratom"]], group="Other")

addiction("polysubstance-abuse-treatment", "Polysubstance use", "Polysubstance use", "other alcohol opioids stimulants sedatives", "Mixed",
          "Many people use more than one substance, together or one after another. Polysubstance use raises the risks, and treatment needs to account for all of it.",
          "Treatment when more than one substance is involved.",
          ["<span class=big>Using more than one substance is common, and it makes both withdrawal and overdose harder to predict.</span>"],
          ["Mixing alcohol with pills", "Using stimulants and depressants together", "Switching substances when one is unavailable", "Using one substance to manage the effects of another"],
          ["Combining depressants, such as alcohol, benzodiazepines and opioids, sharply increases the risk of overdose. " + WITHDRAWAL_WARN],
          HOW_STD,
          [], [["CDC: Polysubstance Use Facts", "https://www.cdc.gov/stop-overdose/caring/polysubstance-use.html"]], tool="cageaid", crisis=True, group="Other")

# ───────────────────────────── AREAS SERVED ─────────────────────────────
AREAS = [
    ("sherman-oaks", "Sherman Oaks", "Our office is here, on Morrison Street near Sepulveda Boulevard, just off the 101 and the 405."),
    ("encino", "Encino", "Head east on Ventura Boulevard or the 101; we are just past the 405."),
    ("studio-city", "Studio City", "Head west on Ventura Boulevard or the 101 toward the 405."),
    ("van-nuys", "Van Nuys", "Head south on Sepulveda Boulevard or the 405 to Ventura Boulevard."),
    ("north-hollywood", "North Hollywood", "Take the 170 south to the 101 west, toward the 405."),
    ("san-fernando-valley", "the San Fernando Valley", "We are in the south Valley, where the 101 meets the 405."),
    ("woodland-hills", "Woodland Hills", "Take the 101 east toward Sherman Oaks."),
    ("calabasas", "Calabasas", "Take the 101 east through the Valley to Sherman Oaks."),
    ("burbank", "Burbank", "Take the 134 west to the 101 west, toward the 405."),
    ("glendale", "Glendale", "Take the 134 west to the 101 west, toward the 405."),
    ("pasadena", "Pasadena", "Take the 134 west through Glendale and Burbank to the 101."),
    ("santa-clarita", "Santa Clarita", "Take the 5 south to the 405 south, into the Valley."),
    ("west-hollywood", "West Hollywood", "Head north over the hills through Laurel Canyon, or take the 101 north."),
    ("beverly-hills", "Beverly Hills", "Head north over the hills, or take the 405 north to the Valley."),
    ("los-angeles", "Los Angeles", "From downtown and central LA, take the 101 north into the Valley."),
    ("santa-monica", "Santa Monica", "Take the 405 north through the Sepulveda Pass."),
    ("culver-city", "Culver City", "Take the 405 north through the Sepulveda Pass."),
    ("inglewood", "Inglewood", "Take the 405 north to the Valley."),
    ("torrance", "Torrance", "Take the 405 north, through the Westside and the Sepulveda Pass."),
    ("long-beach", "Long Beach", "Take the 405 north. For a longer commute, many PHP clients choose sober living closer to our office."),
]

page(path="clinic-locations/", section="Areas served", title="Our location and areas served", nav="Location & areas served",
     kick="Location", h1="Sherman Oaks,", accent="serving all of LA.",
     lead="Our treatment center is in Sherman Oaks, where the 101 meets the 405. People come to us from across the San Fernando Valley, the Westside and greater Los Angeles.",
     ghost="valley", mood="dusk", no_interlude=True,
     summary="Our Sherman Oaks office and the areas we serve.",
     facts=[["Address", STREET + ", Sherman Oaks"], ["Admissions", "Open 24/7"], ["Programs here", "PHP, IOP and outpatient"], ["Getting here", "Off the 101 and 405"]],
     blocks=[
         dict(type="campus", items=[dict(sub="Our treatment center", name="Sherman Oaks", addr=ADDRESS,
                                         note="Outpatient care in a contemporary, comfortable space. You come for treatment, then go home or to sober living.",
                                         lines=[["Admissions", f'<a href="{ADM[1]}">{ADM[0]}</a>, any time, day or night'], ["Programs", "PHP, IOP and outpatient, plus dual diagnosis and MAT"], ["Parking", "Ask admissions when you call <!-- CONFIRM parking details -->"]],
                                         programs=LEVELS + ["dual-diagnosis-treatment/", "medication-assisted-treatment/"], map=MAP)]),
         dict(type="links", bg="mist", h="Areas", t="we serve.", lead=AREAS_NOTE, paths=[f"{s}-ca-rehab/" for s, _, _ in AREAS]),
     ],
     related=["admissions/", "sober-living-resources/", "contact/"])

for slug, city, route in AREAS:
    here = slug == "sherman-oaks"
    cityc = city[0].upper() + city[1:]
    page(path=f"{slug}-ca-rehab/", section="Areas served", group="Areas served", title=f"Rehab for {cityc} residents" if not here else "Rehab in Sherman Oaks",
         nav=cityc, kick="Areas served", h1=f"Outpatient rehab near {city}," if not here else "Outpatient rehab", accent="without judgment." if not here else "in Sherman Oaks.",
         lead=(f"The Healthier Choice Recovery welcomes people from {city}. Our outpatient programs let you keep living at home while you get real, structured treatment for substance use and mental health."
               if not here else "Our treatment center is in Sherman Oaks, with partial hospitalization, intensive outpatient and outpatient programs for substance use and mental health."),
         ghost=slug.split("-")[0], mood=("dawn", "day", "dusk")[len(slug) % 3], summary=f"Outpatient addiction treatment for {city}." if not here else "Our home neighborhood, where the 101 meets the 405.",
         facts=[["Our office", "Sherman Oaks"], ["Programs", "PHP, IOP and outpatient"], ["Insurance", "Most private plans"], ["Admissions", "Open 24/7"]],
         blocks=[
             dict(type="text", h="Getting", t="here.", p=[route, AREAS_NOTE if not here else "", f"Our address is {ADDRESS}."], link=["Get directions", MAP]),
             dict(type="programs", bg="mist", h="Programs open to", t=f"{city} residents." if not here else "you.", paths=LEVELS),
             dict(type="text", h="Why outpatient", t="care can work.", p=[
                 "Outpatient treatment lets you keep your home, your family and, in IOP and outpatient care, often your job or school. You come to us for treatment, then go back to your life and practice what you learned.",
                 "If home is not a good place to recover right now, ask about sober living options closer to our office."], link=["Sober living resources", "sober-living-resources/"]),
         ],
         faqs=([[f"Do you have an office in {city}?", f"No. Our office is in Sherman Oaks. People from {city} come to us for outpatient treatment, and some choose to live in nearby sober living during treatment."]] if not here else []) + [
             ["Do you take my insurance?", "We work with most major private insurance plans, and check your benefits for free. We do not accept Medi-Cal or Medicare."],
             ["How soon can I start?", "Call us any time. Our admissions team will talk through your options and, if it is a good fit, set a start date."]],
         related=["clinic-locations/", "admissions/", "insurance-coverage/"], no_interlude=True)

# ───────────────────────────── GET HELP ─────────────────────────────
page(path="admissions/", section="Get help", title="Admissions", nav="Admissions",
     kick="Admissions", h1="Starting is simpler", accent="than it feels.",
     lead="Call us any time, day or night, for yourself or someone you love. A real person will listen, check your insurance for free and explain what comes next.",
     ghost="start", mood="dawn",
     summary="How to start, step by step, and what to bring.",
     facts=[["Admissions line", f'<a href="{ADM[1]}">{ADM[0]}</a>, 24/7'], ["Insurance check", "Free and confidential"], ["Abstinence required?", "No: harm reduction"], ["Phones", "Allowed, silenced in sessions"]],
     blocks=[
         dict(type="steps", h="Getting started,", t="step by step.", items=[
             ["Call or send a message", f'Call <a href="{ADM[1]}">{ADM[0]}</a> any time. You can call for yourself or for someone else.'],
             ["Free insurance check", 'Share your plan details by phone or with our <a href="{r}insurance-coverage/#verify">online form</a>. We explain your coverage and costs before you commit.'],
             ["A short assessment", "A conversation about substance use, mental health, medical history and your goals, so we can recommend the right program."],
             ["Your treatment plan", "Together we choose a level of care (PHP, IOP or outpatient) and build a plan around your needs and schedule."],
             ["Your first day", "You get a start date, directions and a list of what to bring. On day one you settle in, meet your care team and begin."]]),
         dict(type="checklist", bg="mist", key="thc-bring", h="What to", t="bring.", note="You can start without everything on this list. Your ticks are saved on this device only.",
              groups=[["Papers", ["Insurance card, front and back", "Photo ID"]], ["Health", ["A list of the medications you take", "Any mental health diagnoses or past treatment"]],
                      ["Your week", ["A general history of your substance use", "Your availability: work, school and family"]]]),
         dict(type="finder", h="Which program", t="might fit?"),
         dict(type="text", bg="mist", h="Withdrawal", t="safety.", p=[WITHDRAWAL_WARN, "Our medical staff can help manage withdrawal and post-acute symptoms, and will tell you if a medical detox is needed first."]),
     ],
     faqs=[
         ["Is my call confidential?", "Yes. Calls and records are confidential under HIPAA."],
         ["Do I have to commit to abstinence?", "No. We use a harm reduction approach."],
         ["Can I keep working or going to school?", "Yes, in IOP and outpatient care. PHP takes most of the day."],
         ["Can I bring my phone or laptop?", "Yes. They need to be silenced during groups, therapy and other clinical time."],
         ["Can I call for a family member?", "Yes. We can explain options and help you think about how to talk with them."],
         ["Do you accept Medi-Cal or Medicare?", "No. We work with private insurance, and offer cash-pay and financing options."],
     ],
     related=["insurance-coverage/", "treatment-programs/", "faqs/"])

page(path="faqs/", section="Get help", title="Frequently asked questions", nav="FAQs",
     kick="Questions", h1="Honest answers", accent="to common questions.",
     lead="About cost, programs, privacy, medical care and what treatment is like. If your question is not here, call us any time.",
     ghost="answers", mood="day", no_interlude=True,
     summary="Cost, programs, privacy, withdrawal and more.",
     faqs=[
         ["How much does rehab cost?", 'It depends on your insurance plan and the level of care. Insurance may cover up to 100% of treatment. We also offer cash-pay and financing. <a href="{r}insurance-coverage/">Check your coverage</a>.'],
         ["What levels of care do you offer?", "Partial hospitalization (PHP), our most structured day program; intensive outpatient (IOP); and outpatient (OP), often a step down from IOP or a first step."],
         ["What is a harm reduction model?", 'An approach that lowers the risks of substance use and keeps you connected to care, even if you are not ready to stop completely. <a href="{r}harm-reduction-model/">More about our approach</a>.'],
         ["Will I have access to medical care?", "Yes. Our team includes a medical doctor, a psychiatrist and therapists, supported by interventionists and admissions staff."],
         ["Can I bring my phone or laptop?", "Yes. We encourage you to stay in touch with your life outside. Phones are silenced during clinical activities, and some groups ask you to put them away."],
         ["Can I leave if I change my mind?", "Yes. It is always your decision. Leaving early can make treatment less effective, so we will talk it through with you first."],
         ["Do you treat mental health conditions too?", "Yes. We treat depression, anxiety, PTSD and other conditions alongside substance use."],
         ["How is my privacy protected?", "We follow HIPAA and federal confidentiality rules. We do not share your records without your consent, except in limited situations such as a medical emergency."],
         ["What if I have withdrawal symptoms?", "Our medical staff can provide medications and other care to manage withdrawal safely. Do not stop alcohol, benzodiazepines or opioids suddenly on your own."],
         ["Do you accept Medi-Cal or Medicare?", "No. We work with private insurance, and offer cash-pay and financing options."],
         ["How do I choose the right rehab?", "Look at the kind of treatment you need, the level of care, location, cost, licensing, and whether the program treats mental health too. Talking with a professional helps. We are happy to answer questions, even if we turn out not to be the right fit."],
     ],
     related=["admissions/", "insurance-coverage/", "harm-reduction-model/"])

page(path="contact/", section="Get help", title="Contact us", nav="Contact",
     kick="Contact", h1="Talk to a real person,", accent="any time.",
     lead="Call our admissions line 24 hours a day, or send a message and we will get back to you.",
     ghost="hello", mood="dawn", no_interlude=True,
     summary="Phone, address, directions and a contact form.",
     blocks=[dict(type="contact")],
     related=["admissions/", "clinic-locations/", "insurance-coverage/"])
