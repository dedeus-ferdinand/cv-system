# How I Built an AI-Powered CV Application System with Claude Code

A complete guide to the system I use to go from "I found a job posting" to "tailored CV ready to send" in minutes — using Claude Code as an AI co-pilot.

---

## The Problem

Every job application needs a tailored CV. But customizing a CV properly is slow, repetitive work: re-reading the job description, figuring out which achievements to highlight, rewriting bullets to match the role's language, checking for ATS keywords, and formatting the final document. Multiply that by dozens of applications and it becomes a massive time sink.

I wanted a system that:
- Keeps all my achievements in one master file
- Analyzes each job description deeply before I write a single bullet
- Tailors my CV per application using a consistent methodology
- Enforces quality automatically (formatting, wording, narrative flow)
- Produces a polished Word document ready to send
- Tracks all my applications in one place

---

## The Solution: A 3-Step Pipeline in Claude Code

The system is built entirely with **Claude Code slash commands** (custom skills defined as markdown files in `.claude/commands/`). Each command is a step in the pipeline, reads the output of the previous step, and ends with a hard stop for my approval.

```
/new-application {Company}  →  /write-bullets {Company}  →  /create-cv {Company}  →  /ats-optimize {Company}
      Step 1                        Step 2                      Step 3                    Optional
```

Plus a `/cv` dashboard command to see the status of all applications at a glance.

---

## How It Works, Step by Step

### Step 1: `/new-application {Company}` — Analyze the Job Description

**What I do:** Paste the job description.
**What the system does:**

1. Creates a `Jobs/{Company}/` folder
2. Saves the JD as `jd.md`
3. Reads my master CV (all achievements across all roles)
4. Produces `analysis.md` with 4 sections:

| Section | What It Contains |
|---------|-----------------|
| **Ideal Candidate Profile** | 1-2 paragraph narrative of who the perfect hire is — seniority, domain, leadership style, technical depth, cultural fit |
| **Key Requirements** | Two tables: Must-Haves and Nice-to-Haves, each with the exact JD reference |
| **ATS Keywords** | Keywords extracted from the JD, grouped by category (Technical, Tools, Methodologies, Domain, Soft Skills, Certifications) |
| **Gap Analysis** | Three tables: Strengths (requirements I clearly meet), Gaps (where I lack evidence + how to flip them), Recast Opportunities (experience I can reframe) |

**Why this matters:** I don't start writing bullets blind. The gap analysis tells me exactly where I'm strong, where I need to reframe, and what keywords to integrate. This is the strategic foundation for everything that follows.

**Hard stop:** I review the analysis before moving on.

---

### Step 2: `/write-bullets {Company}` — Write Tailored Bullets

**What I do:** Run the command after approving the analysis.
**What the system does:**

1. Reads the analysis, JD, my master CV, and my format rules
2. For each role in my career, writes customized bullets:
   - Applies my **XYZ Formula**: `Action Verb → Specific Deliverable → Quantified Impact`
   - Recasts experience to match what THIS role values (Principle 1)
   - Uses the JD's exact terminology (Principle 3)
   - Integrates ATS keywords naturally (Principle 4)
   - Flips identified gaps into strengths (Principle 6)
3. Adds **traceability comments** on each bullet (hidden in the final CV):
   ```markdown
   - Led cross-functional discovery across 12 stakeholders to define product vision and North Star Metric
     <!-- Source: [original achievement] | Principles: P1, P3 | ATS: stakeholder management, product vision -->
   ```
4. Produces a **Gaps & How They Were Addressed** table showing how each weakness was covered

**Bullet allocation:** More bullets for recent/relevant roles, fewer for older roles. Short stints or less relevant roles get 1-2 bullets or are omitted.

**Hard stop:** I review every bullet and can adjust wording, swap bullets, or add context.

---

### Step 3: `/create-cv {Company}` — Quality Checks + Assemble Final CV

**What I do:** Run the command after approving the bullets.
**What the system does:**

**First, 4 automatic quality checks:**

| Check | What It Catches |
|-------|----------------|
| **Straight Line** (P2) | Does my career read as a logical progression toward THIS role? Flags disconnected roles. |
| **Intrigue** (P5) | Would a hiring manager want to ask "how did you do that?" Flags generic bullets. |
| **One-Line Rule** | Flags bullets over ~130 characters. Suggests tighter versions. |
| **Action Verb Strength** | Flags weak verbs (Assisted, Helped, Participated, etc.). Suggests stronger alternatives. |

Results are presented in a table with suggested fixes. I approve or revise before assembly.

**Then, assembly:**
- Creates `cv.md` with a customized one-line tagline, all experience sections, and education
- Runs `cv_generator.py` to produce a styled `cv.docx` with exact formatting (fonts, colors, margins, bullet styles)

**Hard stop:** I review the quality check results before the CV is assembled.

---

### Optional: `/ats-optimize {Company}` — Integrate Missing Keywords

**What I do:** After assembling the CV, I run it through an ATS checker website (Jobscan, Resume Worded, etc.) and paste the missing keywords back.
**What the system does:**

1. For each missing keyword, finds the best integration point in the CV
2. Rewrites the bullet to include the keyword without forcing it
3. Verifies the revised bullet still follows XYZ format, one-line rule, and quality standards
4. Shows a before/after diff table
5. Lists keywords that CANNOT be integrated (and explains why — e.g., I genuinely don't have that experience)

**Hard stop:** I approve every change before files are updated.

---

### Dashboard: `/cv` — See All Applications at a Glance

A read-only command that scans the `Jobs/` folder and shows:

| Company | Status | Next Step |
|---------|--------|-----------|
| Acme Corp | Bullets written | `/create-cv Acme_Corp` |
| BigTech | Complete | `/ats-optimize BigTech` (optional) |
| StartupX | Analyzed | `/write-bullets StartupX` |

Status is determined automatically from which files exist in each folder + a `status.json` for lifecycle tracking (creating → ready → sent → open process → rejected).

---

## The Architecture

### Project Structure

```
Applications/
├── .claude/
│   └── commands/               ← Slash command definitions (the pipeline)
│       ├── new-application.md
│       ├── write-bullets.md
│       ├── create-cv.md
│       ├── ats-optimize.md
│       └── cv.md
├── CLAUDE.md                   ← Project instructions (Claude reads this every session)
├── CV_Achievements_Master.md   ← Master achievement library (ALL roles, ALL bullets)
├── CV_Principles_and_Format.md ← XYZ formula, 6 principles, action verbs, format rules
├── cv_generator.py             ← Python script: cv.md → styled .docx
├── Jobs/
│   ├── Company_A/
│   │   ├── jd.md
│   │   ├── analysis.md
│   │   ├── status.json
│   │   ├── bullets.md
│   │   ├── cv.md
│   │   └── cv.docx
│   ├── Company_B/
│   │   └── ...
│   └── ...
└── (reference files: past CVs, notes, examples)
```

### Key Files Explained

| File | Role in the System |
|------|--------------------|
| **`CLAUDE.md`** | The brain. Contains all project context, format rules, career timeline, decisions, and changelogs. Claude reads this at the start of every session. |
| **`CV_Achievements_Master.md`** | The source of truth. Every achievement from every role, organized chronologically. Commands READ from this but NEVER modify it. Enriched separately during dedicated context-gathering sessions. |
| **`CV_Principles_and_Format.md`** | The rulebook. XYZ formula, 6 customization principles, action verb list, Sally Torrance style guide. |
| **`.claude/commands/*.md`** | The pipeline. Each file defines one slash command — its prerequisites, step-by-step instructions, expected outputs, and hard stops. |
| **`cv_generator.py`** | The formatter. Converts the markdown CV into a professionally styled Word document with specific fonts, colors, margins, and bullet formatting. |
| **`status.json`** | The tracker. Per-application lifecycle status + what deliverables are needed (CV only, CV + cover letter, etc.). |

---

## The Writing Methodology

### XYZ Formula (Every Bullet)

```
Action Verb → Specific Deliverable → Quantified Business Impact
```

Examples:
- "Drove security unit strategy with C-Level and grew the business from $80 to >$150M ARR in <2 years"
- "Launched a new B2B product line, grew it to $30M in its first year, and led the sales enablement rollout"
- "Reduced churn by 40% through proactive customer health scoring and intervention playbooks"

Rules: one line max, strong action verb, specific scope, quantified impact, no fluff, intriguing enough that the reader wants to ask "how?"

### 6 Customization Principles

These drive how the master CV gets tailored per application:

| # | Principle | What It Means |
|---|-----------|--------------|
| P1 | **Recast** | Frame past work in terms the target role values |
| P2 | **Straight Line** | Make career read as a logical progression toward this role |
| P3 | **Customize** | Mirror the JD's terminology and priorities in every bullet |
| P4 | **ATS Keywords** | Integrate exact phrases from the job posting naturally |
| P5 | **Intrigue** | Give just enough detail to spark curiosity — leave the full story for the interview |
| P6 | **Flip Weaknesses** | Reframe gaps as strengths ("small company" → "owned end-to-end") |

### Core Mindset

> Read every JD requirement as a question: "Do you have this skill? Have you done this?" Your CV bullets are the answers — each one proving, with a concrete example, that yes, you've done it. If a key requirement has no matching bullet, add one. If a bullet doesn't answer any requirement, it's not earning its place.

---

## Design Decisions and Why They Matter

### Master CV vs. Tailored CVs

The master CV (`CV_Achievements_Master.md`) contains EVERY achievement from every role — it can be 2+ pages. It's the library. For each application, the pipeline pulls from this library and creates a tailored 1-page CV. The master is enriched over time through context-gathering sessions (telling the story of each role to surface hidden achievements).

### Hard Stops at Every Step

No step auto-chains into the next. The system always presents its output and waits for approval. This is intentional — the AI does the heavy lifting, but I make every final call. It prevents runaway mistakes and keeps me in control of the narrative.

### Traceability

Every bullet in `bullets.md` has a hidden comment showing where it came from, which principles were applied, and which ATS keywords were woven in. This makes it easy to review, debug, and improve over time.

### Quality as a Gate, Not an Afterthought

Quality checks run BEFORE the CV is assembled, not after. If a bullet is weak, generic, or too long, it gets flagged and fixed before it ever makes it into the final document.

### CLAUDE.md as Persistent Memory

The `CLAUDE.md` file is loaded into every Claude Code session. It contains the full project context — career timeline, format rules, decisions made, changelogs, progress tracking. This means I never have to re-explain the project. Every session picks up exactly where the last one left off.

### Changelogs

Every change to the master CV or principles file is logged in `CLAUDE.md` with the date, what changed, why, and which roles were affected. This creates a clear audit trail and prevents regressions across sessions.

---

## How to Build Your Own Version

### 1. Set Up the Foundation

- Create your **master achievement file** — go role by role and list every achievement in XYZ format
- Create your **principles and format file** — define your bullet format, writing rules, and style preferences
- Create your **CLAUDE.md** — this is the project context file that Claude reads every session. Include your career timeline, format rules, key decisions, and any context the AI needs to do its job

### 2. Create the Slash Commands

Each command is a markdown file in `.claude/commands/`. The structure is:

```markdown
# /command-name — What It Does

Description of the command.

**Argument:** `$ARGUMENTS` (what the user passes in)

## Prerequisites
- What must exist before this command can run

## Instructions

### Step 1: ...
### Step 2: ...
### Step N: Present for Review
- Display output
- **HARD STOP** — wait for approval

## Important
- Guardrails and rules
```

The key is being very explicit in the instructions. Tell the AI exactly what to read, what to produce, what format to use, and where to stop.

### 3. Build the Pipeline Incrementally

Start with Step 1 (`/new-application`), get it working well, then build Step 2, and so on. Each step should produce a clean file that the next step can consume.

### 4. Add the Dashboard

The `/cv` dashboard is a simple read-only command that scans folders and reports status. It's surprisingly useful for keeping track of multiple applications.

### 5. Iterate

The system gets better over time. As you use it, you'll refine your principles, improve your command instructions, and enrich your master CV with better achievements. The changelogs in CLAUDE.md help track this evolution.

---

## Results

- Going from "found a job posting" to "tailored CV ready" takes **minutes instead of hours**
- Every CV is strategically customized — not a generic blast
- ATS keywords are integrated systematically, not randomly
- Quality is consistent because the checks are automated
- The master CV grows richer with each context-gathering session
- No achievement gets lost — everything is tracked and versioned

---

*Built with Claude Code. The entire system runs as markdown files and Python — no special tooling needed beyond a Claude Code subscription.*
