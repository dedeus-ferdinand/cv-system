# /create-cover-letter — Write a Tailored Cover Letter

Write a customized cover letter using the 4-paragraph format: every sentence has a purpose, 450 words hard max.

**Argument:** `$ARGUMENTS` (Company name — must match folder in Jobs/)

## Prerequisites
- `Jobs/$ARGUMENTS/bullets.md` must exist. If not, tell Carlos to run `/write-bullets $ARGUMENTS` first.
- `Jobs/$ARGUMENTS/analysis.md` must exist.

## Instructions

### 1. Read All Inputs
- `Jobs/$ARGUMENTS/analysis.md` — JD analysis (ideal candidate, requirements, ATS keywords, gaps)
- `Jobs/$ARGUMENTS/jd.md` — original job description
- `Jobs/$ARGUMENTS/bullets.md` — customized bullets (for consistency)
- `Jobs/$ARGUMENTS/cv.md` — if exists, for alignment
- `CV_Achievements_Master.md` — full achievement library + context
- `CV_Principles_and_Format.md` — writing principles

### 2. Ask Carlos Before Writing
Ask two questions before drafting:
1. **"Is there anything specific that motivates you about this company or role?"** — personal connection, product you've used, problem space you care about, someone you know there, etc.
2. **"Do you want to include a feature/strategy suggestion (optional P5) for extra impact?"** — only for high-priority applications.

### 3. Select Achievements to Feature
Choose which achievements to spotlight:
- **P1 proof point**: Most impressive, most recent achievement with hard metrics.
- **P2 deep dive**: The role MOST RELEVANT to this specific JD (could be any role — pick based on the JD, not default to the same role every time).
- **P3 supporting proof**: From a DIFFERENT role than P2, showing a different capability dimension.

**Consistency rule:** All experience/achievement claims must be traceable to `CV_Achievements_Master.md` or `bullets.md`. Never fabricate experiences or metrics. The cover letter CAN include motivations, personality, product observations, and "why this company" — things the CV can't do — but it must not contradict the CV or invent experience.

### 4. Write the Cover Letter

#### HEADER
```
{Today's date, formatted as "Month Dayth, Year"}
{Company Name}
Subject: Application for {Role Title} role

Dear {Company} Recruitment Team:
```

---

#### PARAGRAPH 1 — THE HOOK (3 sentences, ~100-120 words)

| # | Purpose | How to Write It |
|---|---------|----------------|
| S1 | **Identity + Intent + Differentiator** | Open with who Carlos is + the role + what makes him UNIQUE. Merge identity and intent into one sentence. No "I'm writing to express my deep interest." Start bold. Include a specialization recast for THIS specific role type. The differentiator should be something that sets Carlos apart from other PMs with similar experience (co-founder, 0→1 builder, AI-native PM, cross-cultural, etc.). |
| S2 | **Top proof point** | Most recent or most impressive achievement with hard metrics. One sentence, specific, quantified. Must be clearly Carlos's personal impact, not company-level. |
| S3 | **Company connection with product knowledge** | Prove Carlos has studied the company/product. Include a SPECIFIC observation — a feature, a market move, a product decision, something noticed from using or researching their product. Bridge from his experience to their vision. NOT a restatement of their About page or mission statement. |

---

#### PARAGRAPH 2 — THE DEEP DIVE (5 sentences, ~150-170 words)

| # | Purpose | How to Write It |
|---|---------|----------------|
| S1 | **Role context** | The most relevant role + what Carlos did + scope/scale (users, revenue, clients, team size). |
| S2 | **Delivery proof** | What he shipped + methods used + quantified results. Enforce: Carlos's personal impact, not company-level claims. A reader should never wonder "but what did YOU do?" |
| S3 | **How you work + vivid detail** | Methodology, approach, team leadership. Include one specific, memorable moment or approach that shows personality — something that makes Carlos feel real, not a generic PM. This is the "memorability" sentence. |
| S4 | **Bridge to JD** | Explicitly connect Carlos's experience → a SPECIFIC requirement from THIS JD. Use the JD's own language. Pattern: "This experience translates directly to {Company}'s need for someone who can [specific JD requirement], because I've [specific proof]." |
| S5 | **Gap fillers (woven naturally)** | Address remaining JD requirements or gaps identified in analysis.md. Do NOT use "I also bring..." — weave into the narrative naturally. Can be folded into S3 or S4 if that flows better. |

---

#### PARAGRAPH 3 — LEADERSHIP & TOOLKIT (3 sentences, ~80-100 words)

| # | Purpose | How to Write It |
|---|---------|----------------|
| S1 | **Leadership style** | How Carlos leads cross-functional teams. Specific methods (OKRs, sprint reviews, outcome-based roadmaps, discovery frameworks, etc.). Recast for what THIS role values. |
| S2 | **Supporting proof from a DIFFERENT role** | An achievement from a DIFFERENT role than P2's deep dive. Shows breadth. Choose a different capability dimension (e.g., if P2 was about building product, P3 could be about discovery, GTM, customer feedback loops, or team leadership). |
| S3 | **Toolkit drop** | Frameworks, methods, tools relevant to this JD. This is where ATS keywords land most densely. Pattern: "I'm proficient with [frameworks], [delivery methods], [tools]." |

---

#### PARAGRAPH 4 — THE CLOSE (3 sentences, ~50-60 words)

| # | Purpose | How to Write It |
|---|---------|----------------|
| S1 | **Why this role — what Carlos brings THEM** | Personal motivation + what value he'll deliver to the company. Focus on what THEY gain. OK to mention growth alignment, but frame it as mutual — "I'll help you scale X" not "I want to grow into Y." |
| S2 | **Thank you** | Simple, one sentence. "Thank you for considering my application." |
| S3 | **Forward-looking close** | Collaborative and forward-looking. Use the company's own language, domain terms, or product vision. Pattern: "I'm looking forward to exploring how we can [company-specific goal] together." |

---

#### FOOTER
```
Yours sincerely,
{Full Name}
{Phone}
{Email}
```
Pull contact info from `CV_Achievements_Master.md` → CONTACT INFO section.

---

#### OPTIONAL P5 — FEATURE/STRATEGY SUGGESTION (only if Carlos said yes in Step 2)

Insert between P3 and P4. Keep to 2-4 sentences. A brief product observation, feature idea, or strategic insight relevant to the role. This shows quality thinking and that Carlos goes the extra mile.

Rules for P5:
- Frame as an observation or question, not a directive ("I noticed..." or "One area I'd be curious to explore..." — not "You should build...")
- Must be grounded in real product knowledge, not generic
- P5 words count toward the 450 max

---

### 5. Enforce Quality Rules

Before presenting to Carlos, verify ALL of the following:

| # | Check | Rule |
|---|-------|------|
| 1 | **Word count** | 450 words HARD MAX (body only: P1 through P4/P5, excluding header and footer). Count and display. If over, cut before presenting. |
| 2 | **Every sentence has a purpose** | No filler, no generic fluff. Every sentence must map to its defined purpose above. |
| 3 | **Experience claims traceable** | Every achievement/metric mentioned is in `CV_Achievements_Master.md` or `bullets.md`. |
| 4 | **No fabricated metrics** | Only real numbers from Carlos's experience. Never invent. |
| 5 | **Personal impact, not company-level** | Every achievement clearly shows what Carlos did, not what the team or company did. |
| 6 | **Company name bookends** | Company name appears in P1 and P4. |
| 7 | **ATS keywords integrated** | Keywords from analysis.md woven naturally, heaviest in P2-P3. |
| 8 | **One page** | Must fit on one page when printed/converted to PDF. |
| 9 | **CV consistency** | Does not contradict cv.md or bullets.md. Can add narrative/motivation but not conflicting facts. |
| 10 | **Roles diversified** | P2 deep dive and P3 supporting proof come from DIFFERENT roles. |

### 6. Present for Review

Display the full cover letter to Carlos, followed by a summary showing:
- **Word count** (must be ≤ 450)
- **Roles featured**: Which roles were used in P1, P2, P3 (and why)
- **ATS keywords integrated**: List which keywords from analysis.md were woven in
- **Gaps addressed**: Which gaps from analysis.md were covered in the letter

Explicitly state: **"Review this cover letter. Once you approve, I'll save it to `Jobs/$ARGUMENTS/cover_letter.md`."**

**HARD STOP** — Wait for Carlos's feedback. He may want to adjust tone, swap proof points, add personal motivation, or revise wording.

### 7. Save the File and Generate .docx

After Carlos approves:
1. Save as `Jobs/$ARGUMENTS/cover_letter.md`
2. Generate the styled .docx using `cover_letter_generator.py`:

```bash
python cover_letter_generator.py "Jobs/$ARGUMENTS/cover_letter.md" "Jobs/$ARGUMENTS/cover_letter.docx"
```

If `python-docx` is not installed, install it first:
```bash
pip install python-docx
```

3. Update `Jobs/$ARGUMENTS/status.json` — add `"cover_letter"` to the deliverables array if not already present.
4. Confirm both files were saved: `cover_letter.md` and `cover_letter.docx`.

## Cover Letter .docx Styling (Carlos's Preferences)

The `cover_letter_generator.py` script uses these styles — do NOT change them:

| Setting | Value |
|---------|-------|
| Font | Times New Roman, 11pt |
| Alignment | Justify (all paragraphs) |
| Margins | 1.27cm all around (narrow) |
| Line spacing | 1.15 |
| Subject line | Bold |
| Body paragraphs | 8pt space between paragraphs |
| Blank lines | One before salutation, one before closing |
| Signature name | Bold, blue (#0073CF) |
| Phone/email | Regular, black |

## Important
- **450 words is a HARD MAX** — no exceptions. Count every time. If over, cut.
- The cover letter COMPLEMENTS the CV — it adds narrative, motivation, and personality. It does not repeat the CV bullet-for-bullet.
- Motivation, personality, product observations, and "why this company" are encouraged — these are what the CV CAN'T do.
- Any experience/achievement claims must be real and traceable. No fabrication.
- NEVER modify `CV_Achievements_Master.md` — only READ.
- Tone: professional, confident, specific, direct. Like the Actuals cover letter. Not salesy, not humble-braggy, not generic.
- Source: Format based on Carlos's Actuals cover letter + improvements from Aakash Gupta's "Ace the Cover Letter" article.
