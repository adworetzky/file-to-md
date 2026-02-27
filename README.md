# file-to-md

Batch-convert documents to Markdown via drag-and-drop.

**Supported formats:** PDF, DOCX, PPTX, XLSX, TXT

---

## Option B — Static / browser-only (no install needed)

Open `index.html` directly in any modern browser. No server, no Python install required.

**Or serve it locally:**
```bash
python -m http.server 8000
# open http://localhost:8000
```

**Or deploy to any static host** (GitHub Pages, Netlify, Vercel, etc.) by uploading `index.html`.

On first load the page downloads the Pyodide Python runtime (~10 MB) and installs markitdown from PyPI — this takes 20–30 seconds. Subsequent loads use the browser cache and are much faster.

> Files never leave your browser. Everything runs locally in the page.

---

## Option A — Flask backend (local server)

Requires Python installed locally. Faster conversion, no startup delay.

```bash
pip install -r requirements.txt
python app.py
```

Then open [http://localhost:5000](http://localhost:5000).

---

## Usage

1. Drag files onto the drop zone (or click to browse)
2. Each file converts independently — status, character count, and line count shown per file
3. Toggle **Preview** to see the Markdown inline
4. **Copy** copies the Markdown to clipboard
5. **↓ .md** downloads the individual Markdown file
6. **Download all as ZIP** appears when 2+ files have converted successfully

---

Conversion powered by [markitdown](https://github.com/microsoft/markitdown).
