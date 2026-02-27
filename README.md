# file-to-md

Convert documents to Markdown — directly in your browser. No uploads, no accounts, no installation required.

**Supported formats:** PDF · DOCX · PPTX · XLSX · TXT

---

## Privacy & Security

**Your files never leave your device.**

All conversion happens inside your browser using WebAssembly and JavaScript. Nothing is uploaded to any server — not the file contents, not the converted Markdown, not anything. This holds true whether you open the file locally, serve it with Python, or access it from GitHub Pages.

The only network activity is a one-time download of the open-source libraries (pdf.js, Pyodide, and a few Python packages) that power the conversion engine. These are cached by your browser after the first load.

---

## Quick Start

### Browser-only (recommended — no install needed)

Open `index.html` directly in any modern browser, or deploy it to any static host:

```
GitHub Pages · Netlify · Vercel · S3 · any web server
```

**Or serve it locally:**
```bash
python -m http.server 8000
# then open http://localhost:8000
```

**First load takes 20–30 seconds** while the browser downloads and caches the conversion libraries (~14 MB total). Subsequent loads are fast.

### Flask backend (local server, optional)

If you have Python installed and want faster startup with no first-load delay:

```bash
pip install -r requirements.txt
python app.py
# open http://localhost:5000
```

The Flask version uses the same conversion logic but runs it as a local server process instead of in-browser WebAssembly.

---

## Usage

1. **Drop files** onto the drop zone, or click it to browse
2. Files convert one at a time — a status badge updates as each finishes
3. Each result card shows character count and line count
4. **Preview** — view the Markdown output inline
5. **Copy** — copy the Markdown to your clipboard
6. **Download .md** — save an individual Markdown file
7. **Download All — ZIP** — appears when 2 or more files have converted; downloads all as a single `.zip`

---

## How It Works

### PDF conversion

PDFs are converted using [pdf.js](https://mozilla.github.io/pdf.js/) — the same engine that powers Firefox's built-in PDF viewer. It extracts text with position and font metadata, then reconstructs readable Markdown by:

- Grouping characters into lines by vertical position
- Grouping lines into paragraphs by the gap between them
- Inferring headings from font size (relative to the document's median body size)
- Merging soft-wrapped lines into single paragraphs
- De-hyphenating words split across line breaks
- Detecting and formatting bullet lists

### DOCX / PPTX / XLSX / TXT conversion

Office formats are handled by Python libraries running in [Pyodide](https://pyodide.org/) — a full Python runtime compiled to WebAssembly. Libraries used:

| Format | Library |
|---|---|
| DOCX | `python-docx` |
| PPTX | `python-pptx` |
| XLSX | `openpyxl` |
| TXT | Python built-in |

These libraries run entirely in your browser's sandbox — no Python installation needed on your machine.

---

## Browser Support

Any modern browser (Chrome, Firefox, Edge, Safari). Requires JavaScript enabled. Works on desktop and mobile, though large files may be slow on mobile devices.

---

## Local Development

```bash
# No build step needed — it's a single HTML file
python -m http.server 8000
```

The Flask backend (`app.py`) requires Python 3.9+ and the packages in `requirements.txt`:

```bash
pip install -r requirements.txt
python app.py
```

---

## Tech Stack

- **[pdf.js](https://mozilla.github.io/pdf.js/)** — PDF parsing and text extraction
- **[Pyodide](https://pyodide.org/)** — Python runtime in WebAssembly
- **[JSZip](https://stuk.github.io/jszip/)** — client-side ZIP generation
- **[python-docx](https://python-docx.readthedocs.io/)** — DOCX parsing
- **[python-pptx](https://python-pptx.readthedocs.io/)** — PPTX parsing
- **[openpyxl](https://openpyxl.readthedocs.io/)** — XLSX parsing
- **[Flask](https://flask.palletsprojects.com/)** — backend server (Option B only)
