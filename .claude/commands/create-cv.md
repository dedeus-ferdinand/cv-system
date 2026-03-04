# /create-cv — Step 3: Quality Checks + Assemble Final CV

Run automatic quality checks on the bullets, then assemble the final CV as both markdown and a styled .docx file.

**Argument:** `$ARGUMENTS` (Company name — must match folder in Jobs/)

## Prerequisites
- `Jobs/$ARGUMENTS/bullets.md` must exist. If not, tell Carlos to run `/write-bullets $ARGUMENTS` first.

## Instructions

### 1. Read All Inputs
- `Jobs/$ARGUMENTS/bullets.md` — customized bullets from Step 2
- `Jobs/$ARGUMENTS/analysis.md` — JD analysis for context
- `Jobs/$ARGUMENTS/jd.md` — original job description
- `CV_Achievements_Master.md` — for reference
- `CV_Principles_and_Format.md` — format rules

### 2. Run 4 Automatic Quality Checks

#### Check 1: Straight Line (P2)
Read the bullets top to bottom. Does Carlos's career read as a logical progression toward THIS specific role? Flag any role whose bullets feel disconnected from the narrative.

#### Check 2: Intrigue (P5)
For each bullet, ask: "Would a hiring manager want to ask 'how did you do that?'" Flag bullets that are too generic or don't create curiosity.

#### Check 3: One-Line Rule
Flag any bullet over ~130 characters. Suggest a tighter version.

#### Check 4: Action Verb Strength
Flag bullets starting with weak verbs: Assisted, Helped, Participated, Contributed, Supported, Involved, Worked on, Was responsible for, Managed (when used generically). Suggest stronger alternatives.

### 3. Present Quality Check Results
Display findings in a table:

| # | Check | Issue | Bullet | Suggested Fix |
|---|-------|-------|--------|---------------|

If all checks pass, say so explicitly.

**Wait for Carlos's approval** before assembling the CV. He may want to revise bullets first.

### 4. Assemble `cv.md`
After approval, create `Jobs/$ARGUMENTS/cv.md` using this exact format:

```markdown
**Carlos Eduardo Pomarino**
**Amsterdam, NL · +31 6 87362742 · carlosepomarino@gmail.com · linkedin.com/in/carlosepomarino**
{One-line tagline customized to this role}

**Experience**

**The AI Guys, Amsterdam**
**Senior Product Manager · Nov 2025 - Present**
- Bullet
- Bullet

**Phenix Capital Group, Amsterdam**
**Senior Product Manager · July 2024 - Oct 2025**
- Bullet
- Bullet

**Think Paladar, Amsterdam**
**Freelance Product Manager · September 2025**
- Bullet

**Qualus, Lima**
**Senior Product Manager (Co-founder) · July 2017 - Dec 2022**
- Bullet
- Bullet

**Belcorp, Lima**
**Category Innovation Analyst · May 2016 - June 2017**
- Bullet

**Alicorp, Lima**
**Financial Planning Analyst · Sep 2014 - Oct 2015**
- Bullet

**Education**
**RSM Erasmus University, Rotterdam · Full Time MBA, Marketing Specialization · 2023**
**Universidad del Pacifico, Lima · Economics Bachelor, Finance Specialization · 2009-2014**
```

**Tagline rules:**
- One punchy line summarizing Carlos's identity
- Customized to match the target role
- Examples: "AI & Data Product Leader. Built 0-to-1 products at startups and scale-ups across fintech, PE, and SaaS."

**Format rules:**
- Company + City on one bold line
- Role + Period on the next bold line
- Bullets are NOT bold, use dash prefix
- Think Paladar and Whiskeybase: include only if they appeared in bullets.md
- Education: one bold line per degree (school, city · degree · years)
- No Skills section in the CV body (those go in the header area or are woven into bullets)

### 5. Generate the .docx File
Run the `cv_generator.py` script to convert cv.md into a styled .docx:

```bash
python cv_generator.py "Jobs/$ARGUMENTS/cv.md" "Jobs/$ARGUMENTS/cv.docx"
```

If `python-docx` is not installed, install it first:
```bash
pip install python-docx
```

### 6. Confirm Completion
Tell Carlos:
- `cv.md` has been saved to `Jobs/$ARGUMENTS/cv.md`
- `cv.docx` has been saved to `Jobs/$ARGUMENTS/cv.docx`
- Suggest: **"Open the .docx to verify formatting. If you want to optimize for ATS, run `/ats-optimize $ARGUMENTS`."**

## Important
- The tagline is critical — it's the first thing a recruiter reads. Make it count.
- The .docx must replicate Sally Torrance's styling exactly (fonts, colors, sizes defined in cv_generator.py).
- If cv_generator.py fails, troubleshoot the error and fix it. Don't skip the .docx generation.
- NEVER modify `CV_Achievements_Master.md`.
