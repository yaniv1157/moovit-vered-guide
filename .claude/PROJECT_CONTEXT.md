# מדריך לאפליקציה moovit עבור ורד — Project Context

**Type:** Interactive HTML guide with screenshot annotation — Moovit app tutorial for user named ורד (Ward)
**Stack:** HTML + embedded CSS/JS, Python annotation script
**Entry point:** `index.html` (complete guide page)
**Scripts:** `annotate.py` (PIL/Pillow-based screenshot annotation tool)

## Structure
```
index.html             — Complete Moovit guide (Hebrew, RTL)
annotate.py            — Python script to annotate screenshots with red circles + labels
assets/                — Screenshots and annotated versions
.gitignore, .vercel/   — Vercel deployment config
```

## Key Features
- Hebrew RTL guide to Moovit transit app
- Screenshot annotation system (numbered circles and labels)
- Assets directory for original and annotated images
- Vercel deployment ready

## Annotation Workflow
```bash
python3 annotate.py
# Reads from: assets/screenshots/
# Outputs to: assets/annotated/
```

## Status
Project has complete HTML guide and Python annotation tool. Ready for content updates and deployment.
