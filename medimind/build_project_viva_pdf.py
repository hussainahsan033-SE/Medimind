#!/usr/bin/env python3
"""Generate MediMind PROJECT-SPECIFIC Viva PDF — deep questions on the app itself."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle, HRFlowable)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER

NAVY   = colors.HexColor("#0f2a3f")
TEAL   = colors.HexColor("#0f9c78")
PURPLE = colors.HexColor("#6d3fc0")
DARK   = colors.HexColor("#1a2230")
GREY   = colors.HexColor("#5d6878")
LIGHT  = colors.HexColor("#eef6f3")
LINE   = colors.HexColor("#d4dae2")

styles = getSampleStyleSheet()
H_TITLE = ParagraphStyle('HTitle', parent=styles['Title'], fontName='Helvetica-Bold',
                         fontSize=25, textColor=NAVY, spaceAfter=6, leading=29)
H_SUB   = ParagraphStyle('HSub', parent=styles['Normal'], fontName='Helvetica',
                         fontSize=12, textColor=GREY, alignment=TA_CENTER, spaceAfter=4)
SECTION = ParagraphStyle('Section', parent=styles['Heading1'], fontName='Helvetica-Bold',
                         fontSize=14.5, textColor=colors.white, leading=18, leftIndent=8)
QUEST   = ParagraphStyle('Quest', parent=styles['Normal'], fontName='Helvetica-Bold',
                         fontSize=11.5, textColor=NAVY, spaceBefore=10, spaceAfter=3, leading=15)
ANS     = ParagraphStyle('Ans', parent=styles['Normal'], fontName='Helvetica',
                         fontSize=10.5, textColor=DARK, spaceAfter=4, leading=15, alignment=TA_LEFT)
BULLET  = ParagraphStyle('Bullet', parent=ANS, leftIndent=16, bulletIndent=4, spaceAfter=2)
TOC     = ParagraphStyle('Toc', parent=styles['Normal'], fontName='Helvetica',
                         fontSize=11, textColor=DARK, leading=20, leftIndent=10)
NOTE    = ParagraphStyle('Note', parent=styles['Normal'], fontName='Helvetica-Oblique',
                         fontSize=9.5, textColor=GREY, leading=13)
CODE    = ParagraphStyle('Code', parent=styles['Normal'], fontName='Courier',
                         fontSize=9, textColor=NAVY, leading=12, leftIndent=14, spaceAfter=4)

def banner(text):
    t = Table([[Paragraph(text, SECTION)]], colWidths=[170*mm])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),TEAL),
        ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
        ('LEFTPADDING',(0,0),(-1,-1),6)]))
    return t

def qa(q, parts):
    flow = [Paragraph("Q: " + q, QUEST)]
    for typ, txt in parts:
        if typ == 'p':   flow.append(Paragraph(txt, ANS))
        elif typ == 'b': flow.append(Paragraph("•&nbsp;&nbsp;" + txt, BULLET))
        elif typ == 'c': flow.append(Paragraph(txt, CODE))
    return flow

story = []

# ===== COVER =====
story.append(Spacer(1, 55))
story.append(Paragraph("MediMind", H_TITLE))
story.append(Paragraph("Project Viva — In-Depth Question &amp; Answer Guide", H_SUB))
story.append(Spacer(1, 8))
story.append(Paragraph("Implementation decisions · feature internals · architecture · defense questions", H_SUB))
story.append(Spacer(1, 18))
story.append(HRFlowable(width="60%", thickness=1.2, color=LINE, hAlign='CENTER'))
story.append(Spacer(1, 16))
story.append(Paragraph(
    "This guide focuses entirely on <b>MediMind itself</b> — the questions an examiner asks once they "
    "stop testing definitions and start probing your actual work: why you made each choice, how each "
    "feature works under the hood, how the pieces fit together, and how you would defend or extend the "
    "project. Pair it with the AI-concepts guide for full coverage.", ANS))
story.append(Spacer(1, 14))
story.append(Paragraph("<b>Contents</b>", QUEST))
for it in [
    "1.  Project Motivation &amp; Scope",
    "2.  Front-End Architecture &amp; Code Structure",
    "3.  Feature Deep-Dive (page by page)",
    "4.  AI Integration in MediMind",
    "5.  Backend, Data &amp; Database Design",
    "6.  Security, Privacy &amp; Ethics",
    "7.  Diagrams (Use-Case &amp; Architecture)",
    "8.  Testing, Challenges &amp; Future Work",
    "9.  Defense / 'Gotcha' Questions",
]:
    story.append(Paragraph(it, TOC))
story.append(PageBreak())

# ===== 1. MOTIVATION =====
story.append(banner("1 · Project Motivation &amp; Scope")); story.append(Spacer(1,4))

story += qa("Why did you choose to build a healthcare app specifically?", [
    ('p',"Healthcare is a domain where people face real anxiety and where good information has high impact. "
         "Many people self-diagnose by searching online and get scared by worst-case results. MediMind "
         "tackles that by giving structured, calm, AI-assisted guidance and a clear next step, which is "
         "both a genuinely useful problem and a strong showcase for combining AI with a clean UI."),
])
story += qa("Who is the target audience of MediMind?", [
    ('p',"Everyday users who feel unwell and want to understand their symptoms before deciding whether to "
         "see a doctor. Because it supports English and Urdu by voice and text, it is aimed at a broad "
         "local audience, including people who are more comfortable speaking than typing."),
])
story += qa("What is the scope of what you actually built versus the full vision?", [
    ('p',"I built the complete <b>front end</b> — 15 pages including landing, auth, dashboard, symptom chat "
         "and analysis, voice assistant, reports, medicine, appointments, doctors, emergency, profile, plus "
         "How-it-Works and About. The AI, booking, and SOS interactions are working front-end demos. The "
         "backend, database, and external services are designed (shown in the architecture diagram) as the "
         "next build phase. Being clear about this boundary is important and honest."),
])
story += qa("What makes MediMind different from just searching symptoms on Google?", [
    ('b',"It asks intelligent follow-up questions instead of returning a flat list of pages."),
    ('b',"It returns a structured report with probability percentages and a severity level."),
    ('b',"It gives clear recommended actions and a 'when to seek emergency care' section."),
    ('b',"It connects directly to verified doctors and tracks medicine and appointments in one place."),
])

# ===== 2. FRONTEND =====
story.append(banner("2 · Front-End Architecture &amp; Code Structure")); story.append(Spacer(1,4))

story += qa("How is your project organized? Walk me through the folder structure.", [
    ('p',"At the root are the HTML pages (one per screen). A <b>css/</b> folder holds a single shared "
         "<b>styles.css</b>, a <b>js/</b> folder holds a shared <b>app.js</b>, and a <b>diagrams/</b> folder "
         "holds the use-case and architecture diagrams. Keeping one stylesheet and one script shared across "
         "all pages means a change is made in one place, not fifteen."),
])
story += qa("How does the sidebar appear on every page without copying it into each file?", [
    ('p',"The sidebar and top bar are generated by JavaScript. Each page has an empty app container and calls "
         "a single function, passing which nav item is active and the page title. app.js builds the HTML from "
         "a central NAV list and injects it. So the navigation lives in one place."),
    ('c',"MediMind.shell({ active: 'dashboard', title: 'Good morning, Ahsan' });"),
])
story += qa("How does your theming / colour system work?", [
    ('p',"All colours, spacing, and the gradients live as CSS variables in a :root block at the top of "
         "styles.css — for example --accent for the teal and --bg for the dark navy. Every component "
         "references these variables, so changing one value re-themes the whole site. This is how the "
         "consistent dark theme is maintained."),
])
story += qa("How did you make the site responsive for mobile?", [
    ('p',"Using CSS media queries at breakpoints (around 1100px, 860px, and 760px). On phones the sidebar "
         "hides, multi-column grids collapse to a single column, the auth gradient panel hides, and the "
         "landing nav collapses into a hamburger menu toggled by a small JavaScript click handler. Wide "
         "rows like the date picker scroll horizontally instead of breaking."),
])
story += qa("Why did you fix the sidebar so the profile stays at the bottom?", [
    ('p',"Originally the sidebar was a fixed full height, so on shorter screens the profile footer was pushed "
         "off-screen. I made the nav items a scrollable region between the fixed logo and the fixed footer, "
         "so the footer is always pinned at the bottom and only the middle scrolls when space is tight."),
])
story += qa("Why plain HTML/CSS/JS instead of React, Vue, or Angular?", [
    ('p',"For this scope it keeps the app lightweight, with no build step, instant to open and easy to edit. "
         "It also proves command of core web fundamentals. The code is deliberately structured — shared CSS "
         "tokens and a shared nav script — so it could be migrated to a component framework later if needed."),
])
story.append(PageBreak())

# ===== 3. FEATURE DEEP DIVE =====
story.append(banner("3 · Feature Deep-Dive (page by page)")); story.append(Spacer(1,4))

story += qa("Explain the Dashboard. What is the Health Score and how is it shown?", [
    ('p',"The dashboard is the landing screen after sign-in. It shows an SOS banner, quick-action cards, "
         "upcoming appointments, and a sidebar of metrics. The Health Score (87/100) is drawn as an SVG "
         "ring — a circle with stroke-dasharray and stroke-dashoffset to fill the arc proportionally. The "
         "metrics (heart rate, steps, sleep, water) each show a value and a percentage change."),
])
story += qa("How does the Symptom Chat work?", [
    ('p',"It is a chat interface with AI and user message bubbles. The user types a symptom; a send handler "
         "appends their bubble and then a demo AI reply. The AI messages include clickable symptom chips and "
         "end with a report card that links to the Reports page. In the real version the input would be sent "
         "to an LLM API and the reply rendered from its response."),
])
story += qa("How does the Symptom Analysis page work — the slider and body map?", [
    ('p',"Users pick symptom chips, set a severity with a custom slider, choose a duration, and add notes. "
         "The severity slider is built from divs — a track, a fill, and a draggable knob — with a click "
         "handler that converts the cursor position into a percentage and updates the label between Mild, "
         "Moderate, and Severe. The body map is an inline SVG with the head/throat region highlighted."),
])
story += qa("How does the AI Voice Assistant work and how is language switching handled?", [
    ('p',"The page shows an animated listening orb, a live transcript, and English/Urdu language pills. "
         "Clicking a pill toggles the active language. In production it uses speech-to-text to transcribe "
         "speech, sends the text to the LLM, and uses text-to-speech to speak the reply — the bilingual "
         "support is the key accessibility feature."),
])
story += qa("What is on the Reports page?", [
    ('p',"The AI Health Report: a gradient hero with the headline finding (e.g. 'Likely Viral Infection'), a "
         "severity assessment, a list of possible conditions each with a probability bar (Influenza 82%, "
         "Common Cold 54%, COVID-19 28%), recommended actions, a specialist-booking card, and a 'when to seek "
         "ER' warning. It can be downloaded or shared."),
])
story += qa("How does the Medicine page track doses?", [
    ('p',"It shows active prescription cards (Paracetamol, Vitamin D3, Amoxicillin) with dosage, frequency, "
         "and a course-progress bar, plus Skip / Mark-Taken actions. Below is a daily schedule timeline with "
         "each dose marked Taken, Due now, or Upcoming using colour-coded status pills. Tabs switch between "
         "Active, Past, and Reminders."),
])
story += qa("How does appointment booking work?", [
    ('p',"The user filters doctors by specialty, picks a doctor, then selects a date, an available time slot, "
         "and a visit type (video or in-clinic, each with its own price), and adds a reason. The selection is "
         "summarized before a Confirm button. Unavailable slots are visually disabled. Selecting options uses "
         "small JS handlers that toggle an active class within each group."),
])
story += qa("What does the Emergency SOS feature do?", [
    ('p',"It shows a large pulsing SOS button, emergency contacts (family, ambulance, hospital) with call "
         "buttons, a live-location panel, and a medical summary for responders. Tapping SOS triggers an alert. "
         "In production it would send SMS/push notifications and share real GPS coordinates via the browser "
         "Geolocation API."),
])
story += qa("Why are there two pages (Doctors and Emergency) that weren't in the original design?", [
    ('p',"Both appeared in the sidebar navigation but had no design, which would leave dead links. I built "
         "them to complete the navigation — a Doctors directory of bookable specialists and an Emergency page "
         "styled to match the red SOS theme — so every menu item leads somewhere real."),
])
story.append(PageBreak())

# ===== 4. AI INTEGRATION =====
story.append(banner("4 · AI Integration in MediMind")); story.append(Spacer(1,4))

story += qa("Where exactly does AI fit into MediMind?", [
    ('b',"Symptom Chat — understands free-text symptoms and asks follow-ups."),
    ('b',"Symptom Analysis — interprets selected symptoms, severity, and duration."),
    ('b',"Voice Assistant — speech understanding and spoken replies in English/Urdu."),
    ('b',"Health Report — generates the structured probability breakdown and advice."),
])
story += qa("How would you connect MediMind to a real AI model?", [
    ('p',"The front end sends the user's text to a backend endpoint, which calls an LLM provider's API (such "
         "as Anthropic or OpenAI) with a carefully designed prompt and the conversation history. The model "
         "returns its response, which the backend passes back to the UI to render. The API key stays on the "
         "server, never in the browser."),
])
story += qa("How would you make the AI return a structured report instead of free text?", [
    ('p',"By instructing the model in the prompt to respond only in a fixed JSON format — for example a list "
         "of conditions with probability values and a severity field — then parsing that JSON on return and "
         "mapping it onto the UI components (the probability bars and severity badge). This is structured "
         "output via prompt design."),
])
story += qa("What AI settings would you choose for MediMind and why?", [
    ('p',"A low temperature (around 0.2) so medical guidance is consistent and not 'creative', a moderate "
         "top-p, and a sensible max-tokens limit to keep reports concise. In a health context, reliability "
         "and reproducibility matter far more than variety."),
])
story += qa("How do you stop the AI from giving dangerous or wrong medical advice?", [
    ('b',"Frame all output as guidance, never a definitive diagnosis."),
    ('b',"Always show a disclaimer and a clear 'seek emergency care' section."),
    ('b',"Show confidence levels so users know it is probabilistic."),
    ('b',"Always offer to connect to a verified human doctor."),
    ('b',"Use a low temperature and, ideally, ground answers in a vetted medical knowledge base."),
])
story += qa("What is a hallucination and why is it especially risky here?", [
    ('p',"A hallucination is confident but false output from the model. In a medical app this could mislead a "
         "worried user, so MediMind never presents AI output as final truth — it shows probabilities, warns "
         "about emergencies, and routes users to real doctors."),
])

# ===== 5. BACKEND / DATA =====
story.append(banner("5 · Backend, Data &amp; Database Design")); story.append(Spacer(1,4))

story += qa("What backend would you use and how would it be organized?", [
    ('p',"A REST API split into focused services: Auth, Symptom &amp; Report, Appointment, Medicine/Reminder, "
         "and Notification/SOS, sitting behind an API gateway that handles routing and rate limiting. The "
         "front end talks to it over HTTPS exchanging JSON. This service split is shown in the architecture "
         "diagram's application layer."),
])
story += qa("What database tables would MediMind need? Describe the schema.", [
    ('b',"<b>Users</b> — id, name, email, password hash, phone, DOB, gender, blood group."),
    ('b',"<b>Medical_Profile</b> — user_id, height, weight, allergies, chronic conditions."),
    ('b',"<b>Reports</b> — id, user_id, date, summary, severity, conditions (JSON of name+probability)."),
    ('b',"<b>Medicines</b> — id, user_id, name, dosage, frequency, time, duration, progress."),
    ('b',"<b>Doses</b> — id, medicine_id, scheduled_time, status (taken/due/upcoming)."),
    ('b',"<b>Doctors</b> — id, name, specialty, rating, experience, fee."),
    ('b',"<b>Appointments</b> — id, user_id, doctor_id, datetime, visit_type, status, reason."),
    ('b',"<b>Emergency_Contacts</b> — id, user_id, name, relation, phone."),
])
story += qa("Would you use SQL or NoSQL, and why?", [
    ('p',"A relational SQL database (e.g. PostgreSQL or MySQL) fits well because the data is highly "
         "structured and relational — users have profiles, reports, medicines, and appointments with clear "
         "foreign-key links. A NoSQL store could complement it for flexible report JSON or caching sessions."),
])
story += qa("What are the key relationships between tables?", [
    ('p',"One user has one medical profile, and many reports, medicines, appointments, and emergency contacts "
         "(one-to-many). Each medicine has many scheduled doses. Each appointment links a user to a doctor "
         "(many-to-many resolved through the appointments table)."),
])
story += qa("How would you store the AI health report in the database?", [
    ('p',"As a row in the Reports table with scalar fields (date, severity, summary) plus the list of possible "
         "conditions and their probabilities stored as a JSON column, since that part is variable-length. "
         "This keeps queries simple while preserving the full breakdown."),
])
story.append(PageBreak())

# ===== 6. SECURITY =====
story.append(banner("6 · Security, Privacy &amp; Ethics")); story.append(Spacer(1,4))

story += qa("How would you handle authentication and sessions?", [
    ('p',"Passwords are hashed (e.g. bcrypt), never stored in plain text. On login the server issues a signed "
         "JWT the client sends with each request. The app also offers Google and enterprise SSO, plus optional "
         "two-factor authentication in the profile settings for extra security."),
])
story += qa("What is the difference between the Google and SSO buttons on your login?", [
    ('p',"Both are single sign-on. The Google button is consumer SSO using a personal Google account; the "
         "generic SSO button represents enterprise SSO via an identity provider (like Okta or Microsoft "
         "Entra) — useful if a clinic or hospital manages staff access centrally."),
])
story += qa("How do you protect sensitive health data?", [
    ('b',"Encrypt data in transit (HTTPS) and at rest."),
    ('b',"Hash passwords and never expose API keys in the browser."),
    ('b',"Apply access control so users only see their own records."),
    ('b',"Offer two-factor authentication and a 'download my data' option."),
    ('b',"Never sell user data — privacy is a stated core value."),
])
story += qa("What ethical issues did you consider for an AI health app?", [
    ('b',"AI must support, never replace, professional medical judgment."),
    ('b',"Bias in training data could make predictions unfair to some groups."),
    ('b',"Clear consent and a visible medical disclaimer are essential."),
    ('b',"There must be human oversight and accountability for outcomes."),
])
story += qa("Why is the Emergency feature sensitive from a privacy view?", [
    ('p',"It shares the user's live location and medical summary with contacts. That data is highly personal, "
         "so it should only be shared on an explicit SOS action, transmitted securely, and limited to the "
         "saved emergency contacts and responders."),
])

# ===== 7. DIAGRAMS =====
story.append(banner("7 · Diagrams (Use-Case &amp; Architecture)")); story.append(Spacer(1,4))

story += qa("Explain your use-case diagram. Who are the actors?", [
    ('p',"There are four actors. The <b>Patient/User</b> performs most use cases — register, chat/analyze "
         "symptoms, use voice, view reports, book appointments, track medicine, view the dashboard, and "
         "trigger SOS. The <b>Verified Doctor</b> appears in browsing and booking. The <b>AI Engine</b> "
         "powers the chat, voice, and report generation. <b>Emergency Contacts</b> receive the SOS alert."),
])
story += qa("What do «include» and «extend» mean in your use-case diagram?", [
    ('b',"<b>«include»</b> — a use case always uses another as part of it (e.g. 'Generate Report' includes "
         "'View Condition Breakdown')."),
    ('b',"<b>«extend»</b> — an optional behaviour that may add to a use case under certain conditions (e.g. "
         "booking a doctor may extend from viewing a report)."),
])
story += qa("Explain the layers of your architecture diagram.", [
    ('b',"<b>Client layer</b> — the HTML/CSS/JS pages you built."),
    ('b',"<b>Application/API layer</b> — auth, symptom/report, appointment, medicine, and notification services."),
    ('b',"<b>AI layer</b> — the LLM engine, speech services, and a medical knowledge base."),
    ('b',"<b>Data layer</b> — databases for users, reports, medicines, appointments, plus a cache."),
    ('b',"<b>External services</b> — SMS, email, maps, payments, video calling, and the LLM provider API."),
])
story += qa("Which part of the architecture exists today versus is planned?", [
    ('p',"Only the client layer is fully built. The API, AI, data, and external-service layers are the "
         "designed next steps — the diagram represents the complete target architecture, with today's work "
         "being the top row."),
])
story.append(PageBreak())

# ===== 8. TESTING / CHALLENGES =====
story.append(banner("8 · Testing, Challenges &amp; Future Work")); story.append(Spacer(1,4))

story += qa("How did you test the application?", [
    ('p',"Manually across pages and screen sizes — checking that navigation links work, the layout reflows "
         "correctly on desktop, tablet, and mobile, interactive elements (chat send, slider, tabs, slot "
         "selection, toggles) behave as expected, and the responsive breakpoints don't break any page."),
])
story += qa("What was the most challenging part of building MediMind?", [
    ('p',"Keeping a consistent, polished design across many pages while staying in plain HTML/CSS/JS. I solved "
         "it with a shared stylesheet of design tokens and a shared script that renders the navigation, so "
         "every page stays consistent and is easy to update. Getting the responsive layout right on mobile "
         "was a second challenge, fixed with carefully chosen breakpoints."),
])
story += qa("If you had more time, what would you add next?", [
    ('b',"Build the real backend and connect the AI features to a live LLM API."),
    ('b',"Implement the database and persist users, reports, medicines, and appointments."),
    ('b',"Integrate wearables for live health metrics."),
    ('b',"Add doctor-side dashboards and real-time chat."),
    ('b',"Expand languages and pursue health-data compliance."),
])
story += qa("How would MediMind scale if it had thousands of users?", [
    ('p',"By separating concerns into independent backend services that can scale individually, caching "
         "frequent reads, using a managed database with read replicas, and putting the app behind a load "
         "balancer. LLM calls would be rate-limited and queued to control cost and latency."),
])

# ===== 9. DEFENSE / GOTCHA =====
story.append(banner("9 · Defense / 'Gotcha' Questions")); story.append(Spacer(1,4))

story += qa("Your app gives medical advice — isn't that dangerous?", [
    ('p',"MediMind deliberately does not give a diagnosis. It provides informational guidance with confidence "
         "levels, always shows a disclaimer and emergency guidance, and routes users to verified doctors. The "
         "AI assists the user's decision; it never makes a medical decision for them."),
])
story += qa("What happens if the AI is wrong?", [
    ('p',"That is exactly why the output is framed as probabilities, not certainty, with a clear 'when to seek "
         "emergency care' section and a prompt to consult a real doctor. Human oversight is built into the "
         "design — the AI is a triage aid, not the final authority."),
])
story += qa("The AI features only show demo responses — is anything real?", [
    ('p',"The complete front end is real and functional — navigation, layout, and all UI interactions work. "
         "The AI responses are placeholders because connecting a live model needs a backend with a secured API "
         "key, which is the planned next phase. The architecture for that is fully designed."),
])
story += qa("Why should the percentages in the report be trusted?", [
    ('p',"In the current version they are illustrative. In production they would come from the model's reasoning "
         "over the symptoms, ideally cross-checked against a curated medical knowledge base, and always "
         "presented as estimates — never as a confirmed diagnosis."),
])
story += qa("How is this different from existing apps like Ada or WebMD?", [
    ('p',"MediMind combines several things in one calm interface: conversational and voice-based symptom input "
         "in English and Urdu, a structured probability report, medicine tracking, doctor booking, and "
         "emergency SOS. The bilingual voice support and the all-in-one health hub are its main "
         "differentiators for a local audience."),
])
story += qa("What did you personally learn from this project?", [
    ('p',"How to structure a multi-page front end for maintainability using shared CSS tokens and a shared nav "
         "script, how to design a responsive UI across devices, how AI generation parameters like temperature "
         "affect output, and how to think about the architecture, data model, security, and ethics of an "
         "AI-powered product end to end."),
])

story.append(Spacer(1, 14))
story.append(HRFlowable(width="100%", thickness=0.8, color=LINE))
story.append(Spacer(1, 8))
story.append(Paragraph(
    "Answering tip: for any 'how does it work' question, name the page, describe the user action, then say "
    "what happens in the code (a JS handler / an SVG / a CSS variable) and how it would connect to the "
    "backend in production. That progression — UI → code → real system — is exactly what examiners want.", NOTE))

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8); canvas.setFillColor(GREY)
    canvas.drawString(20*mm, 12*mm, "MediMind — Project Viva Guide")
    canvas.drawRightString(190*mm, 12*mm, f"Page {doc.page}")
    canvas.setStrokeColor(LINE); canvas.line(20*mm, 15*mm, 190*mm, 15*mm)
    canvas.restoreState()

doc = SimpleDocTemplate("/home/claude/medimind/MediMind_Project_Viva_QA.pdf", pagesize=A4,
                        topMargin=20*mm, bottomMargin=20*mm, leftMargin=20*mm, rightMargin=20*mm,
                        title="MediMind Project Viva Q&A", author="MediMind")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("PDF created")
