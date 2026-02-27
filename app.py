import io
import os
import tempfile
import zipfile

from flask import Flask, jsonify, render_template, request, send_file
from markitdown import MarkItDown

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 100 * 1024 * 1024  # 100MB

md_converter = MarkItDown()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/convert", methods=["POST"])
def convert():
    files = request.files.getlist("files")
    if not files:
        return jsonify({"error": "No files uploaded"}), 400

    results = []
    for file in files:
        filename = file.filename or "unknown"
        _, ext = os.path.splitext(filename)
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
                file.save(tmp)
                tmp_path = tmp.name

            result = md_converter.convert(tmp_path)
            markdown = result.text_content or ""
            results.append(
                {
                    "filename": filename,
                    "markdown": markdown,
                    "char_count": len(markdown),
                    "line_count": markdown.count("\n") + (1 if markdown else 0),
                }
            )
        except Exception as e:
            results.append({"filename": filename, "error": str(e)})
        finally:
            if tmp is not None and os.path.exists(tmp.name):
                os.unlink(tmp.name)

    return jsonify(results)


@app.route("/download-zip", methods=["POST"])
def download_zip():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        seen_names = {}
        for item in data:
            filename = item.get("filename", "file")
            markdown = item.get("markdown", "")
            base = os.path.splitext(filename)[0]
            md_name = f"{base}.md"
            # Deduplicate names
            if md_name in seen_names:
                seen_names[md_name] += 1
                md_name = f"{base}_{seen_names[md_name]}.md"
            else:
                seen_names[md_name] = 0
            zf.writestr(md_name, markdown)

    buf.seek(0)
    return send_file(
        buf,
        mimetype="application/zip",
        as_attachment=True,
        download_name="converted.zip",
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
