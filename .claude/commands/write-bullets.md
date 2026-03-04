# /write-bullets — Step 2: Write Customized XYZ Bullets

Pull achievements from the master CV and write ATS-aware, XYZ-format bullets customized for this specific role.

**Argument:** `$ARGUMENTS` (Company name — must match folder in Jobs/)

## Prerequisites
- `Jobs/$ARGUMENTS/analysis.md` must exist. If not, tell Carlos to run `/new-application $ARGUMENTS` first.

## Instructions

### 1. Read All Inputs
- `Jobs/$ARGUMENTS/analysis.md` — the JD analysis from Step 1
- `Jobs/$ARGUMENTS/jd.md` — the original job description
- `CV_Achievements_Master.md` — Carlos's full achievement library
- `CV_Principles_and_Format.md` — writing principles and format rules

### 2. Write Customized Bullets
For each role in Carlos's career (most recent to oldest), produce a set of bullets:

**Bullet allocation:**
- The AI Guys (Pertinence): 4-6 bullets (most recent, most relevant to PM roles)
- Phenix Capital Group: 4-5 bullets
- Think Paladar: 1-2 bullets (short freelance)
- Whiskeybase.com: 1-2 bullets (MBA project — include only if relevant)
- Qualus: 3-5 bullets (co-founder, long tenure)
- Belcorp: 1-2 bullets (pre-PM, but shows cross-functional leadership)
- Alicorp: 1-2 bullets (pre-PM, but shows analytical skills)

**For each bullet, apply:**
- **XYZ Formula**: Action Verb -> Specific Deliverable -> Quantified Business Impact
- **P1 (Recast)**: Frame experience in terms the target role values
- **P3 (Customize)**: Use language/terminology from the JD
- **P4 (ATS Keywords)**: Naturally integrate keywords from Section 3 of the analysis
- **P6 (Flip Gaps)**: Address gaps identified in Section 4 of the analysis
- **One-line max** — aim for under ~130 characters. Two lines ONLY if unavoidable.
- **Sally Torrance style** — bold, direct, intriguing, makes the reader want to ask "how?"
- **Strong action verbs**: Led, Drove, Owned, Shipped, Launched, Built, Grew, Scaled, Reduced, Defined

**For each bullet include a comment** (not in the final CV, but in bullets.md) showing:
- Source achievement from master CV
- Which principles were applied (P1, P3, P4, P6)
- Which ATS keywords were integrated

### 3. Write the Gaps & How They Were Addressed Section
After the bullets, include a table:

| Gap (from analysis) | Principle Applied | How It Was Addressed | Which Bullet |
|---------------------|-------------------|---------------------|--------------|

This shows Carlos exactly how each weakness was flipped or covered.

### 4. Format of `bullets.md`
```markdown
# Customized Bullets: {Company Name}
Generated from analysis.md on {date}

---

## The AI Guys, Amsterdam
**Senior Product Manager - Nov 2025 - Present**

- [Bullet text]
  <!-- Source: [original achievement] | Principles: P1, P4 | ATS: [keywords used] -->

...repeat for each role...

---

## Gaps & How They Were Addressed

| Gap | Principle | How Addressed | Bullet |
|-----|-----------|---------------|--------|
```

### 5. Present for Review
- Display the full bullets.md content to Carlos.
- Highlight any gaps that could NOT be addressed and explain why.
- Explicitly state: **"Review these bullets. Once you approve, run `/create-cv $ARGUMENTS` to assemble the final CV."**
- **HARD STOP** — Wait for Carlos's feedback. He may want to adjust wording, swap bullets, or add context.

## Important
- NEVER modify `CV_Achievements_Master.md` — only READ from it.
- Every bullet must trace back to a real achievement — no fabrication.
- Quantified impact is preferred, but don't invent numbers. If no metric exists, use scope/scale instead.
- Roles that aren't relevant to the target JD can be reduced to 1 bullet or omitted (but discuss with Carlos first).
- Think Paladar and Whiskeybase should only be included if they add value for this specific application.
