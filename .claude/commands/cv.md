# /cv — Application Status Dashboard

Scan the `Jobs/` folder and display a status dashboard for all of Carlos's job applications.

## Instructions

1. **Scan the `Jobs/` directory** in the project root. List every subfolder (each represents one application).

2. **For each company folder**, check which of these files exist:
   - `jd.md` — Job description saved
   - `analysis.md` — JD analysis complete
   - `bullets.md` — Custom bullets written
   - `cv.md` — Final CV assembled
   - `cv.docx` — Styled DOCX generated

3. **Determine the status** of each application:
   | Files Present | Status | Next Step |
   |---|---|---|
   | None | New folder only | `/new-application {Company}` |
   | `jd.md` only | JD saved, not analyzed | `/new-application {Company}` (re-run) |
   | `jd.md` + `analysis.md` | Analyzed | `/write-bullets {Company}` |
   | + `bullets.md` | Bullets written | `/create-cv {Company}` |
   | + `cv.md` + `cv.docx` | Complete | `/ats-optimize {Company}` (optional) |

4. **Display a table** with columns: Company | Status | Next Step

5. If the `Jobs/` folder is empty or doesn't exist, display:
   ```
   No applications yet. Start with:
   /new-application {Company_Name}
   ```

6. **Always show the command quick-reference** at the bottom:
   ```
   ## Commands
   /new-application {Company}  — Paste JD, get deep analysis + ideal candidate profile
   /write-bullets {Company}    — Write ATS-optimized XYZ bullets from master CV
   /create-cv {Company}        — Quality checks + assemble final CV (.md + .docx)
   /ats-optimize {Company}     — Integrate missing ATS keywords (optional)
   /cv                         — This dashboard
   ```

## Important
- Company names use underscores for spaces (e.g., `The_AI_Guys`)
- Do NOT modify any files — this command is read-only
- Keep the output concise and scannable
