# /new-application — Step 1: Create Application & Analyze JD

Create a new application folder, save the job description, and produce a deep analysis with ideal candidate profile.

**Argument:** `$ARGUMENTS` (Company name — use underscores for spaces, e.g. `The_AI_Guys`)

## Instructions

### 1. Setup
- If `$ARGUMENTS` is empty, ask Carlos for the company name.
- Create the folder `Jobs/$ARGUMENTS/` if it doesn't exist.
- Ask Carlos to paste the full job description.
- Save the JD as `Jobs/$ARGUMENTS/jd.md` with the company name as the H1 header.

### 2. Read Reference Files
- Read `CV_Achievements_Master.md` — Carlos's full achievement library
- Read `CV_Principles_and_Format.md` — writing principles and XYZ format rules

### 3. Produce `analysis.md`
Write `Jobs/$ARGUMENTS/analysis.md` with these 4 sections:

#### Section 1: Ideal Candidate Profile
Write a 1-2 paragraph narrative describing who the perfect candidate is for this role. Cover: seniority level, domain expertise, leadership style, technical depth, soft skills, and cultural fit. This is not a list — it should read like a recruiter describing their dream hire.

#### Section 2: Key Requirements
Create two tables:

**Must-Haves** (hard requirements explicitly stated or strongly implied):
| # | Requirement | Where in JD |
|---|------------|-------------|

**Nice-to-Haves** (preferred/bonus qualifications):
| # | Requirement | Where in JD |
|---|------------|-------------|

#### Section 3: ATS Keywords
Extract keywords from the JD, grouped by category:

| Category | Keywords |
|----------|----------|
| Technical Skills | ... |
| Tools & Platforms | ... |
| Methodologies | ... |
| Domain / Industry | ... |
| Soft Skills | ... |
| Certifications | ... |

#### Section 4: Gap Analysis
Compare the JD requirements against Carlos's master CV. For each requirement:

**Strengths** — Requirements Carlos clearly meets:
| Requirement | Matching Achievement(s) from Master CV | Role |
|------------|----------------------------------------|------|

**Gaps** — Requirements where Carlos lacks direct evidence:
| Gap | P6 Flip Suggestion | Closest Experience |
|-----|--------------------|--------------------|

**Recast Opportunities (P1)** — Existing experience that can be reframed to match:
| JD Requirement | Carlos's Experience | How to Recast |
|---------------|--------------------|--------------|

### 4. Present for Validation
- Display the full `analysis.md` content to Carlos.
- Explicitly state: **"Review this analysis. Once you approve, run `/write-bullets $ARGUMENTS` to create customized bullets."**
- **HARD STOP** — Do NOT proceed to write bullets or do anything else. Wait for Carlos's feedback.

## Important
- This is purely analytical — do NOT write any CV bullets yet.
- Be thorough in the gap analysis — this drives the bullet writing in Step 2.
- Use exact keywords from the JD, not paraphrased versions.
- If the JD is in a language other than English, still write the analysis in English.
