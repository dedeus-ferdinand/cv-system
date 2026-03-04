# /ats-optimize — Optional: Integrate Missing ATS Keywords

Integrate missing ATS keywords from an ATS checker into the CV while maintaining quality.

**Argument:** `$ARGUMENTS` (Company name — must match folder in Jobs/)

## Prerequisites
- `Jobs/$ARGUMENTS/cv.md` must exist. If not, tell Carlos to run `/create-cv $ARGUMENTS` first.

## Instructions

### 1. Get Missing Keywords
Ask Carlos to provide the list of missing keywords from the ATS checker website (e.g., Jobscan, Resume Worded, etc.). He can paste them directly.

### 2. Read Current CV
- Read `Jobs/$ARGUMENTS/cv.md` — current CV content
- Read `Jobs/$ARGUMENTS/analysis.md` — for context on what the JD expects
- Read `CV_Principles_and_Format.md` — to maintain format standards

### 3. For Each Missing Keyword
1. **Find the best integration point** — which bullet or section naturally fits this keyword?
2. **Draft the revised bullet** — integrate the keyword without forcing it
3. **Verify quality** — does it still follow XYZ formula? Is it still one line? Does it still intrigue?
4. **If a keyword cannot be integrated** — explain why (e.g., Carlos genuinely doesn't have this experience, or it would require fabrication)

### 4. Present Changes
Show a before/after diff table:

| # | Keyword | Original Bullet | Revised Bullet | Location |
|---|---------|-----------------|----------------|----------|

And a separate table for keywords that could NOT be integrated:

| Keyword | Reason It Was Skipped |
|---------|----------------------|

### 5. Wait for Approval
**HARD STOP** — Do NOT update any files until Carlos approves the changes.

### 6. Apply Changes
After approval:
- Update `Jobs/$ARGUMENTS/cv.md` with the revised bullets
- Re-run `cv_generator.py` to regenerate the .docx:

```bash
python cv_generator.py "Jobs/$ARGUMENTS/cv.md" "Jobs/$ARGUMENTS/cv.docx"
```

- Confirm both files have been updated.

## Important
- Quality over quantity — it's better to skip a keyword than to force it and ruin a bullet.
- Never fabricate experience to match a keyword.
- Maintain XYZ format, one-line rule, and Sally Torrance style throughout.
- Each revised bullet must still trace back to a real achievement.
- NEVER modify `CV_Achievements_Master.md`.
