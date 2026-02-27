# file-to-md

PDF/DOCX/PPTX/XLSX/TXT → Markdown converter. Two variants in this repo.

## Option B — Static/browser (current default)

Open `index.html` directly in browser. No server or install needed.
```bash
python -m http.server 8000  # then open http://localhost:8000
```

## Option A — Flask server

```bash
pip install -r requirements.txt
python app.py  # http://localhost:5000
```

## Architecture

- `index.html` — standalone Pyodide app (Option B, no server required)
- `app.py` — Flask backend with `POST /convert` and `POST /download-zip` routes (Option A)
- `templates/index.html` — Flask-served frontend (Option A)
- `requirements.txt` — flask, markitdown[all]

## Key Gotcha: markitdown cannot run in Pyodide

Current markitdown depends on `magika` → `onnxruntime`, which has no WASM wheel and
fails even with `deps=False` or `add_mock_package` stubs (magika uses `onnxruntime`
at class-definition time, not just at call time).

`index.html` therefore calls format libraries directly:
- PDF → `pdfminer.six`
- DOCX → `python-docx`
- PPTX → `python-pptx`
- XLSX → `openpyxl`

If a future markitdown release drops the magika dep, revert to `MarkItDown().convert(path)`.

## Pyodide init (index.html)

Packages installed via micropip at page load: `python-docx`, `python-pptx`, `openpyxl`.
PDF is handled entirely by **pdf.js** (pdfjs-dist@3.11.174) in JavaScript — no Pyodide needed for PDFs.
Pyodide handles only DOCX, PPTX, XLSX, TXT.

## PDF conversion (index.html — pdf.js)

pdf.js `getTextContent()` per page → items with `{text, x, y, size}`.
Pipeline: group items into lines by Y-tolerance → group lines into paragraphs by vertical gap → join with de-hyphenation → detect headings by median font size → detect bullets.
Font size: `item.height > 0 ? item.height : Math.abs(item.transform[3])`.
Y-flip: `vp.height - item.transform[5]` converts PDF bottom-left origin to top-down.
Body size = median of all char sizes across the doc.
First load ~20–30s (CDN download + install). Subsequent loads are fast (browser cache).
All conversion runs client-side — no data leaves the browser.

## Embedded Python in JS template literals

`'\n'` inside backtick strings is interpreted as a newline by JS before Python sees it.
Use `chr(10)` instead of `'\n'` in any Python string literals inside JS template literals.

## micropip in Pyodide

Call `micropip.install()` from inside `pyodide.runPythonAsync()` with Python-level `await`.
Calling via `pyodide.pyimport('micropip')` from JS causes install failures.

## Python command on this machine

Use `py` not `python` (Windows py launcher). `python` resolves to Microsoft Store stub.
