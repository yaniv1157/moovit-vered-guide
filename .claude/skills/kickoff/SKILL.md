---
name: kickoff
description: Project kickoff — מדריך moovit. Reviews guide structure, annotation workflow, and deployment.
---

# Project Kickoff — מדריך לאפליקציה moovit עבור ורד

At the start of work on this project, follow these 5 steps:

## 1. Orient
Read, in order:
1. `.claude/PROJECT_CONTEXT.md` — project structure
2. `index.html` (first 50 lines) — guide content and layout
3. `annotate.py` — screenshot annotation tool if you need to work with assets

## 2. Understand the task
Classify what the user is asking for:

| Task type | What to do |
|---|---|
| Update guide text / steps | Edit sections in `index.html` |
| Add or replace screenshots | Place images in `assets/screenshots/`, run `python3 annotate.py` |
| Customize annotation (circles, labels) | Modify `annotate.py` parameters (radius, color, font) |
| Fix layout or styling | Edit embedded CSS in `index.html` |
| Deploy to Vercel | Push to Git; Vercel auto-deploys on push |
| Test locally | Open `index.html` in browser |

## 3. Report state
Tell the user:
1. Project status: HTML guide + Python annotation tool ready
2. What you loaded and why
3. Top 2–3 proposed next actions

## 4. Work flow
- For guide edits: update `index.html` directly
- For screenshot work: add files to `assets/screenshots/`, run annotation script
- Test in browser before pushing

## 5. Close the loop
After meaningful changes:
- Test HTML in multiple browsers (check Hebrew RTL rendering)
- If images were added, verify annotation script output in `assets/annotated/`
- Ensure Vercel config (`.vercel/`) is not modified unless intentional
