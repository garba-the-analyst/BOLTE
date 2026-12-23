"""BOLTE Guild application: role-adaptive, stepped form. Pure HTML; guild.js drives it.
Every field exists in the static HTML so Netlify Forms can detect it; fields for roles
other than the chosen one are disabled by JS and never submitted."""

PROJECTS = ["AeroPulse-NG", "ARGUS", "GHOST UAS", "ORION", "ASOL", "DAF-V", "C4ISR-DFE", "HFP-X"]
DISC = ["Aerospace and flight", "Radio and signals", "Embedded and electronics", "Software engineering",
        "AI and machine learning", "Cybersecurity", "Data and simulation", "Mechanical design and CAD",
        "Life sciences and chemistry", "Defence and security practice", "Logistics and operations",
        "Law and policy", "Design and communications", "Other"]


def chips(name, items, minimum=0, label=""):
    c = "".join(
        f'<label class="chip"><input type="checkbox" name="{name}" value="{i}" data-label="{label}"><span>{i}</span></label>'
        for i in items)
    m = f' data-min="{minimum}"' if minimum else ""
    return f'<div class="chips" role="group"{m}>{c}</div>'


def fld(name, label, typ="text", req=False, ac="", hint=""):
    if hint == "Optional":
        label, hint = label + " (optional)", ""
    a = f' autocomplete="{ac}"' if ac else ""
    r = " required" if req else ""
    h = f'<small class="hint">{hint}</small>' if hint else ""
    return (f'<div class="fw"><div class="fl{" has-h" if hint else ""}"><input id="f-{name}" type="{typ}" name="{name}" placeholder=" " data-label="{label}"{r}{a}>'
            f'<label for="f-{name}">{label}{" *" if req else ""}</label><em class="fx"></em></div>{h}</div>')


def sel(name, label, opts, req=False):
    o = "".join(f"<option>{x}</option>" for x in opts)
    r = " required" if req else ""
    return (f'<div class="fl fl-sel"><select id="f-{name}" name="{name}" data-label="{label}"{r}><option value=""></option>{o}</select>'
            f'<label for="f-{name}">{label}{" *" if req else ""}</label><em class="fx"></em></div>')


def area(name, label, req=False, rows=4, hint=""):
    r = " required" if req else ""
    h = f'<small class="hint">{hint}</small>' if hint else ""
    return (f'<div class="fw"><div class="fl fl-area{" has-h" if hint else ""}"><textarea id="f-{name}" name="{name}" rows="{rows}" placeholder=" " data-label="{label}"{r}></textarea>'
            f'<label for="f-{name}">{label}{" *" if req else ""}</label><em class="fx"></em></div>{h}</div>')


def step(sid, roles, title, helper, body, kicker=""):
    return (f'<section class="gs" data-step="{sid}" data-roles="{roles}" data-title="{title}" aria-labelledby="t-{sid}">'
            f'<header class="gs-h"><h2 id="t-{sid}" tabindex="-1">{helper[0]}</h2><p>{helper[1]}</p></header>'
            f'<div class="gs-b">{body}</div><p class="gs-err" role="alert"></p></section>')


def role_card(val, title, text, icon):
    return (f'<label class="rc"><input type="radio" name="track" value="{val}" data-label="Applying as">'
            f'<span class="rc-box"><span class="rc-ic" aria-hidden="true">{icon}</span>'
            f'<b>{title}</b><span>{text}</span><i class="rc-tick" aria-hidden="true"></i></span></label>')


IC_PROJ = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="16" r="3"/><path d="M16 3v6M16 23v6M3 16h6M23 16h6M7 7l4 4M21 21l4 4M25 7l-4 4M11 21l-4 4"/></svg>'
IC_COMM = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="12" r="4"/><circle cx="22" cy="13" r="3"/><path d="M3 26c0-5 3.5-8 8-8s8 3 8 8M20 20c3-1 8 .5 9 6"/></svg>'
IC_PART = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18l6-6 5 3 5-3 6 6-9 9z"/><path d="M12 24l-3-3M16 27l-3-3"/></svg>'


def guild_form(wa=""):
    S = []
    S.append(step("role", "*", "Role", ("How would you like to take part?", "Pick one. The next questions fit your choice, and nothing else."),
        '<div class="rcs">'
        + role_card("contributor", "Join a project", "Put your skills to work on one or more BOLTE projects.", IC_PROJ)
        + role_card("volunteer", "Join the community", "Give time to research, reviews and testing as an enthusiast, student or professional.", IC_COMM)
        + role_card("partner", "Partner with BOLTE", "Apply on behalf of a university, laboratory, company or institution.", IC_PART)
        + '</div>'))
    S.append(step("you", "contributor volunteer", "About you", ("Tell us who you are.", "We use this to reach you and to understand your background."),
        '<div class="g2">' + fld("name", "Full name", "text", True, "name") + fld("email", "Email", "email", True, "email") + '</div>'
        '<div class="g2">' + fld("phone", "Phone or WhatsApp", "tel", False, "tel", "Optional") + fld("location", "City and country", "text", True, "address-level2") + '</div>'
        '<div class="g2">' + fld("occupation", "Current role or course of study", "text", True) + fld("links", "Links to your work", "text", False, "", "Optional: LinkedIn, GitHub, portfolio, papers") + '</div>'))
    S.append(step("projects", "contributor", "Projects", ("Which projects do you want to work on?", "Choose any that fit. You can change your mind later."),
        chips("projects", PROJECTS + ["Open to any project"], 1, "Projects")
        + sel("project_role", "How would you like to contribute", ["Hands-on contributor", "Technical reviewer or adviser", "Research support", "Testing and field trials"], True)
        + area("why", "Why do you want to work on these projects", True, 4, "A few sentences is enough.")))
    S.append(step("skills", "contributor", "Skills", ("What can you bring?", "Be specific. We match people to work from this."),
        '<p class="lbl">Disciplines</p>' + chips("disciplines", DISC, 1, "Disciplines")
        + '<div class="g2">' + sel("experience", "Years of relevant experience", ["Student or none", "Under 2 years", "2 to 5 years", "5 to 10 years", "More than 10 years"], True)
        + sel("qualification", "Highest qualification", ["Secondary", "Diploma or OND", "HND", "Bachelor's degree", "Master's degree", "Doctorate", "Professional certification only", "Other"], True) + '</div>'
        '<div class="g2">' + fld("field", "Field of study or practice", "text", True) + fld("institution", "Institution or employer", "text", False, "", "Optional") + '</div>'
        + fld("certs", "Certifications, licences or registrations", "text", False, "", "Optional: for example COREN, CISSP, PMP")
        + fld("tools", "Tools, languages and methods you use", "text", True, "", "For example Python, Rust, MATLAB, SolidWorks, GNU Radio")
        + area("best_work", "The piece of work you are proudest of", True, 4, "What you built or found, what you did yourself, and the result.")))
    S.append(step("interests", "volunteer", "Interests", ("What draws you in?", "Tell us the areas you care about. No experience is needed."),
        '<p class="lbl">Areas of interest</p>' + chips("interests", DISC, 1, "Areas of interest")
        + '<p class="lbl">Projects you would follow <span>optional</span></p>' + chips("v_projects", PROJECTS, 0, "Projects")
        + area("v_contribute", "What would you like to contribute or learn", True, 4, "A few sentences is enough.")))
    S.append(step("background", "volunteer", "Background", ("A little about your background.", "This helps us pair you with the right people."),
        sel("v_status", "Where are you right now", ["Student", "Early in my career", "Working professional", "Independent or retired", "Other"], True)
        + '<div class="g2">' + sel("v_qualification", "Highest qualification", ["Secondary", "Diploma or OND", "HND", "Bachelor's degree", "Master's degree", "Doctorate", "Other"], False)
        + fld("v_field", "Field of study or work", "text", False, "", "Optional") + '</div>'
        + fld("v_tools", "Tools or skills you already use", "text", False, "", "Optional")))
    S.append(step("time", "contributor volunteer", "Availability", ("When and how can you take part?", "Be honest. A small, steady contribution beats a big one that fades."),
        '<div class="g2">' + sel("hours", "Hours each week", ["1 to 3", "4 to 8", "9 to 15", "More than 15"], True)
        + sel("start", "When could you start", ["Now", "Within a month", "In one to three months", "Later"], True) + '</div>'
        '<p class="lbl">How can you work</p>' + chips("mode", ["Remotely", "In person in Abuja", "In person in Minna"], 1, "How you can work")
        + '<label class="tg"><input type="checkbox" name="open_to_roles" value="yes" data-label="Open to paid roles"><span class="tg-sw" aria-hidden="true"></span><span>I would like to be considered for paid BOLTE roles when they open.</span></label>'))
    S.append(step("org", "partner", "Organisation", ("Tell us about your organisation.", "And who we should speak to."),
        '<div class="g2">' + fld("org", "Organisation name", "text", True) + sel("org_type", "Type of organisation", ["University or research institute", "Laboratory", "Technology company", "Defence or security institution", "Government agency", "Non-profit", "Investor or funder", "Other"], True) + '</div>'
        '<div class="g2">' + fld("org_site", "Website", "text", False, "url", "Optional") + fld("org_location", "City and country", "text", True) + '</div>'
        '<div class="g2">' + fld("contact_name", "Your name", "text", True, "name") + fld("contact_role", "Your role there", "text", True) + '</div>'
        '<div class="g2">' + fld("contact_email", "Work email", "email", True, "email") + fld("contact_phone", "Phone or WhatsApp", "tel", False, "tel", "Optional") + '</div>'))
    S.append(step("collab", "partner", "Collaboration", ("How could we work together?", "Tell us what you can offer and what you have in mind."),
        '<p class="lbl">What your organisation could offer</p>' + chips("offer", ["Laboratory or workshop access", "Test site or range", "Funding", "Data or datasets", "Expert advice", "Manufacturing", "Introductions and policy support", "Other"], 1, "Could offer")
        + sel("timeline", "When would you like to start", ["Just exploring", "Within three months", "Within a year"], True)
        + area("collab", "What would you like to do with BOLTE", True, 5, "The project or area, and what a first step could look like.")))
    review = ('<div class="rv-list" id="review" aria-live="polite"></div>'
        '<div class="agree">'
        '<label class="ck"><input type="checkbox" name="consent_data" value="yes" required data-label="Data consent"><i aria-hidden="true"></i><span>I agree that BOLTE may store and use these answers to review my application and contact me, as described in the <a class="link" href="legal.html">privacy notice</a>.</span></label>'
        '<label class="ck" data-roles="contributor volunteer"><input type="checkbox" name="ack_voluntary" value="yes" required data-label="Voluntary"><i aria-hidden="true"></i><span>I understand that Guild work is voluntary and unpaid, and gives me no employment, ownership or equity unless BOLTE agrees otherwise in writing.</span></label>'
        '<label class="ck" data-roles="partner"><input type="checkbox" name="ack_authority" value="yes" required data-label="Authority"><i aria-hidden="true"></i><span>I am authorised to apply for this organisation, and I understand that any partnership needs a written agreement with BOLTE.</span></label>'
        '<label class="ck"><input type="checkbox" name="ack_confid" value="yes" required data-label="Confidentiality"><i aria-hidden="true"></i><span>I will not share classified, restricted or third-party confidential information with BOLTE, and I will keep BOLTE\'s non-public work private.</span></label>'
        '<label class="ck"><input type="checkbox" name="ack_true" value="yes" required data-label="Accuracy"><i aria-hidden="true"></i><span>The information I have given is accurate.</span></label>'
        '</div>'
        + sel("heard", "How did you hear about us", ["A BOLTE member", "Social media", "A university or event", "Search", "Other"], False))
    S.append(step("review", "*", "Review", ("Check your answers.", "Then send. You can go back and change anything."), review))

    return f'''<div class="gc" id="guild" data-wa="{wa}">
<form class="gf2" name="guild-application" method="POST" action="guild-thanks.html" data-netlify="true" netlify-honeypot="bot-field" novalidate>
<input type="hidden" name="form-name" value="guild-application">
<p class="gf-hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<aside class="gc-rail" aria-label="Progress">
<div class="gc-brand"><span class="gc-dot"></span>BOLTE Guild application</div>
<p class="gc-as" id="gc-as">Choose how you want to take part.</p>
<ol class="gc-steps" id="gc-steps"></ol>
<div class="gc-meter" aria-hidden="true"><i id="gc-bar"></i></div>
<p class="gc-time" id="gc-time">About 5 minutes</p>
</aside>
<div class="gc-main">
<div class="gc-top"><span id="gc-kicker">Step 1</span><div class="gc-mbar" aria-hidden="true"><i id="gc-mbar"></i></div></div>
<div class="gc-stage" id="gc-stage">
{"".join(S)}
</div>
<div class="gc-nav">
<button type="button" class="gb gb-ghost" id="gc-back" hidden>Back</button>
<span class="gc-sp"></span>
<button type="button" class="gb gb-main" id="gc-next">Continue</button>
<button type="submit" class="gb gb-main gb-send" id="gc-send" hidden><span>Send application</span><i class="gb-spin" aria-hidden="true"></i></button>
</div>
</div>
<div class="gc-done" id="gc-done" hidden>
<div class="done-ring" aria-hidden="true"><i></i><i></i><i></i><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l8 8 14-16"/></svg></div>
<h2>Application received.</h2>
<p>Thank you. We read every application. If there is a place for you, we will email you. If not now, we keep your details on file for future projects, and you can ask us to delete them at any time.</p>
<div class="done-wa" id="done-wa"></div>
<p><a class="btn btn-primary" href="index.html">Back to the home page</a></p>
</div>
</form>
<noscript><p class="gf-h">This form works best with JavaScript on. All sections are shown below. Fill in only the ones for your role.</p></noscript>
</div>'''
