#!/usr/bin/env python3
"""Generate MediMind Viva Preparation PDF — AI concepts + project Q&A."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle, HRFlowable, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# ---------- palette ----------
NAVY   = colors.HexColor("#0f2a3f")
TEAL   = colors.HexColor("#0f9c78")
PURPLE = colors.HexColor("#6d3fc0")
DARK   = colors.HexColor("#1a2230")
GREY   = colors.HexColor("#5d6878")
LIGHT  = colors.HexColor("#eef6f3")
LINE   = colors.HexColor("#d4dae2")

styles = getSampleStyleSheet()

H_TITLE = ParagraphStyle('HTitle', parent=styles['Title'], fontName='Helvetica-Bold',
                         fontSize=26, textColor=NAVY, spaceAfter=6, leading=30)
H_SUB   = ParagraphStyle('HSub', parent=styles['Normal'], fontName='Helvetica',
                         fontSize=12, textColor=GREY, alignment=TA_CENTER, spaceAfter=4)
SECTION = ParagraphStyle('Section', parent=styles['Heading1'], fontName='Helvetica-Bold',
                         fontSize=15, textColor=colors.white, spaceBefore=4, spaceAfter=4,
                         leading=18, leftIndent=8)
QUEST   = ParagraphStyle('Quest', parent=styles['Normal'], fontName='Helvetica-Bold',
                         fontSize=11.5, textColor=NAVY, spaceBefore=10, spaceAfter=3, leading=15)
ANS     = ParagraphStyle('Ans', parent=styles['Normal'], fontName='Helvetica',
                         fontSize=10.5, textColor=DARK, spaceAfter=4, leading=15, alignment=TA_LEFT)
BULLET  = ParagraphStyle('Bullet', parent=ANS, leftIndent=16, bulletIndent=4, spaceAfter=2)
TOC     = ParagraphStyle('Toc', parent=styles['Normal'], fontName='Helvetica',
                         fontSize=11, textColor=DARK, leading=20, leftIndent=10)
NOTE    = ParagraphStyle('Note', parent=styles['Normal'], fontName='Helvetica-Oblique',
                         fontSize=9.5, textColor=GREY, leading=13)

def section_banner(text):
    t = Table([[Paragraph(text, SECTION)]], colWidths=[170*mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), TEAL),
        ('TOPPADDING', (0,0), (-1,-1), 7),
        ('BOTTOMPADDING', (0,0), (-1,-1), 7),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('ROUNDEDCORNERS', [4,4,4,4]),
    ]))
    return t

def qa(q, a_parts):
    """q = question string; a_parts = list of (type, text). type: 'p' or 'b'."""
    flow = [Paragraph("Q: " + q, QUEST)]
    for typ, txt in a_parts:
        if typ == 'p':
            flow.append(Paragraph(txt, ANS))
        elif typ == 'b':
            flow.append(Paragraph("•&nbsp;&nbsp;" + txt, BULLET))
    return flow

story = []

# ===================== COVER =====================
story.append(Spacer(1, 60))
story.append(Paragraph("MediMind", H_TITLE))
story.append(Paragraph("Viva / Project Defense — Question &amp; Answer Guide", H_SUB))
story.append(Spacer(1, 8))
story.append(Paragraph("AI &amp; Machine Learning Concepts · Large Language Models · Project-Specific Questions", H_SUB))
story.append(Spacer(1, 20))
story.append(HRFlowable(width="60%", thickness=1.2, color=LINE, hAlign='CENTER'))
story.append(Spacer(1, 20))

intro = ("This guide collects the questions most commonly asked in a viva for an AI-powered "
         "application project. It covers the fundamentals of how AI models are trained, key "
         "generation parameters such as <b>temperature</b>, <b>top-p</b>, and <b>tokens</b>, "
         "and a dedicated section on the MediMind app itself. Answers are written to be spoken "
         "aloud confidently — concise, correct, and example-backed.")
story.append(Paragraph(intro, ANS))
story.append(Spacer(1, 16))

# TOC
story.append(Paragraph("<b>Contents</b>", QUEST))
toc_items = [
    "1.  AI &amp; Machine Learning Fundamentals",
    "2.  How AI Models Are Trained",
    "3.  Large Language Models (LLMs)",
    "4.  Generation Parameters (Temperature, Top-p, Tokens…)",
    "5.  Model Evaluation &amp; Limitations",
    "6.  MediMind — Project-Specific Questions",
    "7.  Quick-Reference Parameter Table",
]
for it in toc_items:
    story.append(Paragraph(it, TOC))
story.append(PageBreak())

# ===================== SECTION 1 =====================
story.append(section_banner("1 · AI &amp; Machine Learning Fundamentals"))
story.append(Spacer(1, 4))

story += qa("What is Artificial Intelligence (AI)?", [
    ('p', "AI is the field of computer science focused on building systems that can perform tasks "
          "that normally require human intelligence — such as understanding language, recognizing "
          "patterns, reasoning, and making decisions. In MediMind, AI is used to interpret a user's "
          "symptoms and produce a structured health assessment."),
])

story += qa("What is the difference between AI, Machine Learning, and Deep Learning?", [
    ('b', "<b>AI</b> is the broadest term — any technique that makes machines act intelligently."),
    ('b', "<b>Machine Learning (ML)</b> is a subset of AI where the system learns patterns from data "
          "instead of being explicitly programmed with rules."),
    ('b', "<b>Deep Learning</b> is a subset of ML that uses multi-layered neural networks; it powers "
          "modern image recognition and large language models."),
])

story += qa("What are the main types of machine learning?", [
    ('b', "<b>Supervised learning</b> — trained on labelled data (input + correct answer), e.g. "
          "classifying an email as spam or not."),
    ('b', "<b>Unsupervised learning</b> — finds structure in unlabelled data, e.g. clustering similar "
          "patients together."),
    ('b', "<b>Reinforcement learning</b> — an agent learns by trial and error using rewards, e.g. "
          "game-playing AI or robotics."),
])

story += qa("What is a neural network?", [
    ('p', "A neural network is a computing model loosely inspired by the brain. It is made of layers "
          "of connected nodes (neurons). Each connection has a weight; the network multiplies inputs "
          "by these weights, adds them up, passes them through an activation function, and produces an "
          "output. Training adjusts the weights so the output gets closer to the desired result."),
])

story += qa("What is an activation function and why is it needed?", [
    ('p', "An activation function decides whether and how strongly a neuron 'fires', introducing "
          "non-linearity so the network can learn complex patterns. Without it, stacking layers would "
          "be no better than a single linear equation. Common examples are ReLU, Sigmoid, and Tanh."),
])

story += qa("What is the difference between a feature and a label?", [
    ('b', "A <b>feature</b> is an input variable the model uses to make a prediction (e.g. fever, "
          "cough, age)."),
    ('b', "A <b>label</b> is the correct output the model is trying to predict (e.g. the diagnosis "
          "'influenza')."),
])

story.append(PageBreak())

# ===================== SECTION 2 =====================
story.append(section_banner("2 · How AI Models Are Trained"))
story.append(Spacer(1, 4))

story += qa("How is an AI model trained? (Explain the general process.)", [
    ('p', "Training is the process of teaching a model to make good predictions by showing it data. "
          "The general loop is:"),
    ('b', "<b>1. Feed input data</b> through the model to get a prediction."),
    ('b', "<b>2. Compute the loss</b> — measure how wrong the prediction is using a loss function."),
    ('b', "<b>3. Backpropagation</b> — calculate how each weight contributed to the error."),
    ('b', "<b>4. Update weights</b> using an optimizer (e.g. gradient descent) to reduce the loss."),
    ('b', "<b>5. Repeat</b> over many examples and many passes (epochs) until performance is good."),
])

story += qa("What is a loss function?", [
    ('p', "A loss function measures the gap between the model's prediction and the true answer. "
          "Training tries to minimize this value. Examples: Mean Squared Error for regression, "
          "Cross-Entropy Loss for classification and language models."),
])

story += qa("What is gradient descent?", [
    ('p', "Gradient descent is the optimization algorithm that minimizes the loss. It computes the "
          "gradient (slope) of the loss with respect to each weight and nudges the weights in the "
          "direction that reduces the loss — like walking downhill to the lowest point. The step size "
          "is controlled by the learning rate."),
])

story += qa("What is the learning rate?", [
    ('p', "The learning rate controls how big each weight update is. Too high and training overshoots "
          "and becomes unstable; too low and training is very slow or gets stuck. It is one of the most "
          "important hyperparameters to tune."),
])

story += qa("What is an epoch, a batch, and an iteration?", [
    ('b', "<b>Epoch</b> — one full pass through the entire training dataset."),
    ('b', "<b>Batch</b> — a small subset of the data processed at once before updating weights."),
    ('b', "<b>Iteration</b> — one weight update (one batch processed)."),
])

story += qa("What is overfitting and underfitting?", [
    ('b', "<b>Overfitting</b> — the model memorizes the training data, including noise, and performs "
          "poorly on new data. Signs: high training accuracy, low test accuracy."),
    ('b', "<b>Underfitting</b> — the model is too simple to capture the pattern, so it performs poorly "
          "on both training and test data."),
    ('p', "Fixes for overfitting include more data, regularization, dropout, and early stopping."),
])

story += qa("What is the difference between training, validation, and test sets?", [
    ('b', "<b>Training set</b> — used to learn the weights."),
    ('b', "<b>Validation set</b> — used to tune hyperparameters and check progress during training."),
    ('b', "<b>Test set</b> — held back until the end to give an unbiased measure of performance."),
])

story += qa("What is the difference between parameters and hyperparameters?", [
    ('b', "<b>Parameters</b> are learned by the model during training — the weights and biases. A large "
          "model can have billions of these."),
    ('b', "<b>Hyperparameters</b> are set by the developer before training — learning rate, batch size, "
          "number of layers, number of epochs. They control <i>how</i> the model learns."),
])

story.append(PageBreak())

# ===================== SECTION 3 =====================
story.append(section_banner("3 · Large Language Models (LLMs)"))
story.append(Spacer(1, 4))

story += qa("What is a Large Language Model (LLM)?", [
    ('p', "An LLM is a deep learning model trained on huge amounts of text to predict the next token "
          "(word piece) in a sequence. By learning these patterns it can understand and generate "
          "human-like language. Examples include GPT, Claude, and Gemini. MediMind uses an LLM to power "
          "its symptom chat, voice assistant, and health-report generation."),
])

story += qa("What is the Transformer architecture?", [
    ('p', "The Transformer is the neural-network architecture behind modern LLMs, introduced in the "
          "2017 paper 'Attention Is All You Need'. Its key innovation is the <b>self-attention</b> "
          "mechanism, which lets the model weigh the importance of every word relative to the others, "
          "capturing context far better than older sequential models like RNNs."),
])

story += qa("What is self-attention?", [
    ('p', "Self-attention lets each token 'look at' all other tokens in the input and decide which ones "
          "are most relevant to it. For example, in 'the patient has a fever and feels tired,' attention "
          "links 'tired' and 'fever' as related symptoms. This is what gives Transformers their strong "
          "understanding of context."),
])

story += qa("What is a token?", [
    ('p', "A token is the basic unit of text an LLM processes — it can be a whole word, part of a word, "
          "or a punctuation mark. For example, 'headache' might be one token, while 'paracetamol' could "
          "be split into several. Models have a maximum number of tokens they can handle at once (the "
          "context window), and API usage is usually billed per token."),
])

story += qa("What is the context window?", [
    ('p', "The context window is the maximum amount of text (in tokens) a model can consider at one "
          "time, including both the input and the generated output. If a conversation exceeds it, the "
          "earliest parts must be dropped or summarized. A larger context window lets the model 'remember' "
          "more of the conversation."),
])

story += qa("What is pre-training vs fine-tuning?", [
    ('b', "<b>Pre-training</b> — the model learns general language patterns from a massive, broad text "
          "corpus. This is expensive and done once."),
    ('b', "<b>Fine-tuning</b> — the pre-trained model is further trained on a smaller, specialized dataset "
          "(e.g. medical conversations) to adapt it to a specific task."),
])

story += qa("What is RLHF (Reinforcement Learning from Human Feedback)?", [
    ('p', "RLHF is a technique used to align an LLM with human preferences. Humans rank different model "
          "responses, a reward model learns those preferences, and reinforcement learning then tunes the "
          "LLM to produce more helpful, honest, and harmless answers. It is a major reason modern chat "
          "assistants feel natural and safe."),
])

story += qa("What is a prompt, and what is prompt engineering?", [
    ('p', "A prompt is the input text given to an LLM. Prompt engineering is the practice of crafting that "
          "input — with clear instructions, examples, and structure — to get better, more reliable outputs. "
          "In MediMind, careful prompting makes the AI ask the right follow-up questions and return a "
          "structured report."),
])

story += qa("What are hallucinations in LLMs?", [
    ('p', "A hallucination is when an LLM produces information that sounds confident but is factually wrong "
          "or made up. This is a critical concern in a medical app, which is why MediMind frames its output "
          "as guidance, shows confidence levels, and always recommends consulting a real doctor."),
])

story.append(PageBreak())

# ===================== SECTION 4 =====================
story.append(section_banner("4 · Generation Parameters"))
story.append(Spacer(1, 4))

story += qa("What is temperature in an AI model?", [
    ('p', "Temperature is a parameter that controls the <b>randomness</b> of an LLM's output. It scales the "
          "probabilities before the model picks the next token."),
    ('b', "<b>Low temperature (e.g. 0–0.3)</b> — output is focused, deterministic, and repeatable. Best for "
          "factual or medical answers."),
    ('b', "<b>High temperature (e.g. 0.8–1.5)</b> — output is more diverse, creative, and surprising, but "
          "also more error-prone."),
    ('p', "For a health app like MediMind you would use a <b>low temperature</b> so the symptom analysis is "
          "consistent and reliable rather than creative."),
])

story += qa("What is Top-p (nucleus sampling)?", [
    ('p', "Top-p limits the model's choices to the smallest set of most-likely tokens whose probabilities "
          "add up to <i>p</i> (e.g. 0.9). The model then samples only from that 'nucleus'. It is an "
          "alternative to temperature for controlling diversity — lower p means safer, more predictable text."),
])

story += qa("What is Top-k sampling?", [
    ('p', "Top-k restricts the model to choosing only from the <i>k</i> most-likely next tokens (e.g. the "
          "top 40). Everything else is ignored. Smaller k makes output more focused; larger k allows more "
          "variety."),
])

story += qa("How are temperature, top-p, and top-k related?", [
    ('p', "All three control how 'adventurous' the model is when picking the next token. Temperature reshapes "
          "the whole probability distribution; top-k and top-p restrict <i>which</i> tokens are eligible. They "
          "are often used together — for deterministic answers you lower all of them."),
])

story += qa("What is max tokens / max length?", [
    ('p', "This parameter caps how many tokens the model is allowed to generate in its response. It prevents "
          "runaway output and controls cost and latency. It does not improve quality — it just sets a limit."),
])

story += qa("What are frequency penalty and presence penalty?", [
    ('b', "<b>Frequency penalty</b> — reduces the chance of repeating the same tokens, discouraging "
          "repetition."),
    ('b', "<b>Presence penalty</b> — encourages the model to introduce new topics it hasn't mentioned yet."),
])

story += qa("What is a 'seed' and what does deterministic output mean?", [
    ('p', "A seed fixes the random number generator so that, with the same prompt and settings, the model "
          "produces the same output every time. Combined with temperature 0, this gives deterministic, "
          "reproducible results — useful for testing."),
])

story.append(PageBreak())

# ===================== SECTION 5 =====================
story.append(section_banner("5 · Model Evaluation &amp; Limitations"))
story.append(Spacer(1, 4))

story += qa("How do you evaluate a classification model?", [
    ('b', "<b>Accuracy</b> — fraction of predictions that are correct."),
    ('b', "<b>Precision</b> — of the cases predicted positive, how many truly are."),
    ('b', "<b>Recall</b> — of the actual positive cases, how many the model caught."),
    ('b', "<b>F1-score</b> — the harmonic mean of precision and recall, useful when classes are imbalanced."),
])

story += qa("What is a confusion matrix?", [
    ('p', "A confusion matrix is a table showing true positives, false positives, true negatives, and false "
          "negatives. It gives a complete picture of where a classifier is making mistakes, beyond a single "
          "accuracy number."),
])

story += qa("Why is accuracy alone sometimes misleading?", [
    ('p', "With imbalanced data, accuracy can be high while the model is useless. If 95% of patients are "
          "healthy, a model that always predicts 'healthy' scores 95% accuracy but never detects illness. "
          "That's why precision, recall, and F1 matter."),
])

story += qa("What are the main limitations and ethical concerns of AI in healthcare?", [
    ('b', "<b>Not a substitute for doctors</b> — AI gives guidance, not a diagnosis."),
    ('b', "<b>Hallucinations / errors</b> — outputs can be wrong and must be treated cautiously."),
    ('b', "<b>Bias</b> — if training data under-represents a group, predictions can be unfair."),
    ('b', "<b>Privacy</b> — health data is sensitive and must be encrypted and protected."),
    ('b', "<b>Accountability</b> — there must be clear human oversight for medical decisions."),
])

story.append(PageBreak())

# ===================== SECTION 6 =====================
story.append(section_banner("6 · MediMind — Project-Specific Questions"))
story.append(Spacer(1, 4))

story += qa("What is MediMind and what problem does it solve?", [
    ('p', "MediMind is an AI-powered health companion web app. It solves the everyday uncertainty people "
          "feel about their health — 'is this serious, should I see a doctor?' — by letting users describe "
          "their symptoms in plain language and receive a clear, AI-backed health report, then connect to "
          "verified doctors if needed."),
])

story += qa("What are the main features of MediMind?", [
    ('b', "AI Symptom Chat with intelligent follow-up questions."),
    ('b', "Symptom Analysis with a severity slider and body map."),
    ('b', "Multilingual AI Voice Assistant (English and Urdu)."),
    ('b', "AI Health Reports with a condition-probability breakdown."),
    ('b', "Medicine tracking with a daily dose schedule and reminders."),
    ('b', "Doctor appointment booking (video or in-clinic)."),
    ('b', "Emergency SOS that alerts contacts and shares location."),
    ('b', "Health dashboard with score and daily metrics."),
])

story += qa("What technologies did you use to build MediMind?", [
    ('p', "The front end is built with plain <b>HTML, CSS, and JavaScript</b> — no heavy framework — so it is "
          "lightweight and easy to maintain. Styling uses CSS variables for a consistent dark theme, and a "
          "shared JavaScript file renders the sidebar and navigation across all pages. The AI features are "
          "designed to connect to an LLM via an API on the backend."),
])

story += qa("Why did you choose plain HTML/CSS/JS instead of a framework like React?", [
    ('p', "For this project's scope, plain HTML/CSS/JS keeps the app simple, fast to load, and easy to edit "
          "without a build step. It also demonstrates a solid understanding of core web fundamentals. The "
          "code is structured (shared CSS tokens and a shared nav script) so it could be migrated to a "
          "framework later if the project grows."),
])

story += qa("How does the AI symptom checker work in MediMind?", [
    ('p', "The user describes symptoms in natural language. The input is sent to an LLM with a carefully "
          "designed prompt that asks the model to gather details (fever, duration, related symptoms), then "
          "return a structured assessment. The app displays likely conditions with probability percentages, "
          "a severity level, and recommended actions."),
])

story += qa("Which AI parameters would you use for MediMind and why?", [
    ('p', "A <b>low temperature</b> (around 0.2) and a moderate <b>top-p</b> so the medical guidance is "
          "consistent and reliable rather than creative. A reasonable <b>max-tokens</b> limit keeps reports "
          "concise. Determinism matters more than variety in a health context."),
])

story += qa("How does MediMind handle accuracy and safety concerns?", [
    ('p', "MediMind presents results as guidance, not a diagnosis. Reports show confidence levels and an "
          "explicit 'when to seek emergency care' section, and the app always offers to connect the user with "
          "a verified doctor. A disclaimer makes clear it does not replace professional medical advice."),
])

story += qa("How is user data kept private and secure?", [
    ('p', "Health data is sensitive, so the design calls for encrypted storage, secure authentication (JWT / "
          "OAuth / SSO), and a policy of never selling user data. Two-factor authentication is offered in the "
          "profile settings for extra account security."),
])

story += qa("How does the multilingual voice assistant work?", [
    ('p', "The voice assistant uses speech-to-text to transcribe what the user says, sends the text to the "
          "LLM for understanding and response, then uses text-to-speech to reply. It supports English and "
          "Urdu so users can speak in whichever language is most natural to them."),
])

story += qa("What is the system architecture of MediMind?", [
    ('p', "It follows a layered architecture: a <b>client layer</b> (the HTML/CSS/JS pages), an "
          "<b>API/backend layer</b> (auth, symptom, appointment, medicine, and notification services), an "
          "<b>AI layer</b> (the LLM, speech services, and a medical knowledge base), a <b>data layer</b> "
          "(databases for users, reports, medicines, and appointments), and <b>external services</b> "
          "(SMS, email, maps, payments, video calling, and the LLM provider API)."),
])

story += qa("What are the future improvements you would make to MediMind?", [
    ('b', "Build out the real backend and connect the AI features to a live LLM API."),
    ('b', "Add wearable-device integration for live health metrics."),
    ('b', "Expand language support beyond English and Urdu."),
    ('b', "Add doctor-side dashboards and real-time chat with physicians."),
    ('b', "Achieve formal compliance with health-data regulations."),
])

story.append(PageBreak())

# ===================== SECTION 7: TABLE =====================
story.append(section_banner("7 · Quick-Reference Parameter Table"))
story.append(Spacer(1, 10))

data = [
    ["Parameter", "What it controls", "Typical use"],
    ["Temperature", "Randomness of output", "Low (0–0.3) for facts; high (0.8+) for creativity"],
    ["Top-p", "Smallest token set summing to p", "0.9 common; lower = safer output"],
    ["Top-k", "Number of candidate tokens (k)", "Lower k = more focused output"],
    ["Max tokens", "Length cap of the response", "Controls cost, latency, verbosity"],
    ["Frequency penalty", "Discourages repetition", "Raise to reduce repeated words"],
    ["Presence penalty", "Encourages new topics", "Raise to broaden the response"],
    ["Learning rate", "Step size during training", "A key hyperparameter to tune"],
    ["Epochs", "Passes over training data", "More can help, but risks overfitting"],
    ["Parameters", "Learned weights in the model", "Billions in a large LLM"],
]
tbl = Table(data, colWidths=[33*mm, 55*mm, 82*mm])
tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), NAVY),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,0), 10.5),
    ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
    ('FONTSIZE', (0,1), (-1,-1), 9.5),
    ('TEXTCOLOR', (0,1), (-1,-1), DARK),
    ('FONTNAME', (0,1), (0,-1), 'Helvetica-Bold'),
    ('TEXTCOLOR', (0,1), (0,-1), TEAL),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, LIGHT]),
    ('GRID', (0,0), (-1,-1), 0.5, LINE),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 7),
    ('BOTTOMPADDING', (0,0), (-1,-1), 7),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
]))
story.append(tbl)
story.append(Spacer(1, 20))
story.append(HRFlowable(width="100%", thickness=0.8, color=LINE))
story.append(Spacer(1, 8))
story.append(Paragraph(
    "Tip for the viva: when unsure, define the term in one sentence, give the trade-off (low vs high / "
    "more vs less), then tie it back to MediMind. That structure shows real understanding.", NOTE))

# ---------- footer with page numbers ----------
def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(GREY)
    canvas.drawString(20*mm, 12*mm, "MediMind — Viva Preparation Guide")
    canvas.drawRightString(190*mm, 12*mm, f"Page {doc.page}")
    canvas.setStrokeColor(LINE)
    canvas.line(20*mm, 15*mm, 190*mm, 15*mm)
    canvas.restoreState()

doc = SimpleDocTemplate("/home/claude/medimind/MediMind_Viva_QA.pdf", pagesize=A4,
                        topMargin=20*mm, bottomMargin=20*mm,
                        leftMargin=20*mm, rightMargin=20*mm,
                        title="MediMind Viva Q&A Guide", author="MediMind")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("PDF created")
