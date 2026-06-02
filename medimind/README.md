# MediMind — Web App

A faithful HTML / CSS / JavaScript build of the MediMind designs. No build tools,
no frameworks — just open any `.html` file in a browser.

## Pages
| File | Screen |
|------|--------|
| `index.html` | Landing page |
| `signin.html` | Sign In |
| `signup.html` | Sign Up |
| `dashboard.html` | Dashboard |
| `symptom-chat.html` | AI Symptom Chat |
| `symptom-analysis.html` | Symptom Analysis (severity slider + body map) |
| `voice-assistant.html` | AI Voice Assistant |
| `reports.html` | AI Health Report |
| `medicine.html` | Medicine tracking + schedule |
| `appointments.html` | Book Appointment |
| `doctors.html` | Doctors directory *(new — was in nav but not in designs)* |
| `emergency.html` | Emergency SOS *(new — matches the SOS theme)* |
| `profile.html` | Profile & Settings |

## Folder layout
```
medimind/
├── index.html, signin.html, ... (one file per page)
├── css/
│   └── styles.css      ← ALL styling + design tokens
└── js/
    └── app.js          ← sidebar + topbar + shared interactions
```

## How to edit

### Colors / theme
Open `css/styles.css`. Everything lives in the `:root` block at the top
(`--accent`, `--bg`, `--card`, gradients, etc.). Change a value once and the
whole site updates.

### Navigation (sidebar)
Open `js/app.js` and edit the `NAV` object. Add, rename, reorder, or change the
badge on any item in one place — it updates on every page. The signed-in user
shown in the sidebar footer is the `USER` object just below it.

### Page content
Each page's content lives between `<div id="page">` and `</div>`. The sidebar and
top bar are injected automatically by the `MediMind.shell({...})` call at the
bottom of each page — that call sets which nav item is highlighted, the page
title, the subtitle, and whether the search box shows.

## Connecting to real data / AI
The interactions (chat send, slider, tabs, SOS) are front-end demos. Hook them up
to your backend by replacing the demo handlers in each page's bottom `<script>`.
Auth pages currently just link to `dashboard.html`.

## Notes from the original designs
- The Profile screen used a different name order ("Yahya Hashir Ahsan") and three
  different emails than the rest of the app. I kept them as-is to match your
  designs — unify them in `profile.html` / `js/app.js` when ready.
- Fonts use **Plus Jakarta Sans** (loaded from Google Fonts).
