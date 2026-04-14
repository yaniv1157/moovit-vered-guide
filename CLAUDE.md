# Project Guidelines — מדריך לאפליקציה moovit עבור ורד

## Session kickoff (always)
Load `.claude/skills/kickoff/SKILL.md` at the start of every session.

## Tech Stack
- HTML with embedded CSS/JS (no frameworks)
- Python 3 for screenshot annotation
- Vercel deployment

## Quick Reference
- **Main page:** `index.html`
- **Annotation tool:** `python3 annotate.py`
- **Assets:** `assets/screenshots/` → `assets/annotated/`
- **Deployment:** Auto-deploy via Vercel on Git push

## Key Conventions
- All guide content is in a single HTML file
- Keep Hebrew RTL rendering consistent
- Test in Firefox and Chrome before committing
- Annotation script dependencies: Python 3, Pillow (PIL)

See `.claude/PROJECT_CONTEXT.md` for full structure.
