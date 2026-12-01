# Procurement: choosing health AI on evidence

Slides for Aman Dalmia's 5-minute procurement segment of **"Inside the AI Commons: What We Have Built and What Comes Next"** (AI Commons for Global Health session, GDHF Bangkok, 3 Dec 2026). The deck explains standard tests for health AI procurement and includes a Calibrate demo.

- `index.html`: the deck. Open it in a browser. → / space: next step · ← back · N: speaker notes · F: full screen. Add `?all` to the URL to show all build steps.
- `src/`: Python that writes the deck.
  - `shell.py`: AI Commons look (pill, title, cards) and Calibrate screen pieces (panel, chip, chat bubble), plus page shell and navigation
  - `slides_a.py`: slides 1–15 (problem, eval concepts, standard test)
  - `slides_b.py`: slides 16–22 (demo screens, thank you)
  - `build.py`: puts them together into `index.html`
  - `render.py`: screenshots every slide and flags overflow (needs Playwright + Chrome)
- `assets/`: AI Commons logos and the Calibrate QR code.

## Rebuild

```
npm install            # fonts that get embedded into the page
python3 src/build.py   # writes index.html
python3 src/render.py index.html out   # optional: screenshot check
```

Example data (vendors, scores, Hindi/Kannada text) is made up for illustration.
