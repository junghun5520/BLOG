from flask import Flask, request, redirect, url_for, send_from_directory, render_template_string
import os
from datetime import datetime

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

HTML = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>나의 사진 블로그</title>
    <style>
        body { font-family: Arial; background:#f4f4f4; margin:0; }
        header { background:#222; color:white; padding:15px; text-align:center; }
        .container { width:90%; margin:auto; }
        .upload { background:white; padding:15px; margin:20px 0; border-radius:10px; }
        .gallery { display:grid; grid-template-columns:repeat(auto-fill, minmax(220px,1fr)); gap:15px; }
        .card { background:white; padding:10px; border-radius:10px; box-shadow:0 2px 6px rgba(0,0,0,0.2); }
        img { width:100%; border-radius:10px; }
        .date { font-size:12px; color:#666; }
        button { margin-top:8px; padding:6px 10px; border:none; background:#e74c3c; color:white; border-radius:6px; cursor:pointer; }
    </style>
</head>
<body>
<header><h1>📸 나의 사진 블로그</h1></header>
<div class="container">
    <div class="upload">
        <form method="POST" action="/upload" enctype="multipart/form-data">
            <input type="file" name="photo" required>
            <button type="submit">업로드</button>
        </form>
    </div>
    <div class="gallery">
        {% for img, date in images %}
        <div class="card">
            <img src="/uploads/{{img}}">
            <div class="date">{{date}}</div>
            <form method="POST" action="/delete/{{img}}">
                <button type="submit">삭제</button>
            </form>
        </div>
        {% endfor %}
    </div>
</div>
</body>
</html>
"""


def get_images():
    files = []
    for f in os.listdir(UPLOAD_FOLDER):
        path = os.path.join(UPLOAD_FOLDER, f)
        if os.path.isfile(path):
            t = datetime.fromtimestamp(os.path.getmtime(path)).strftime('%Y-%m-%d %H:%M')
            files.append((f, t))
    files.sort(key=lambda x: x[1], reverse=True)
    return files


@app.route('/')
def index():
    return render_template_string(HTML, images=get_images())


@app.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('photo')
    if file:
        filename = datetime.now().strftime('%Y%m%d%H%M%S_') + file.filename
        file.save(os.path.join(UPLOAD_FOLDER, filename))
    return redirect(url_for('index'))


@app.route('/delete/<name>', methods=['POST'])
def delete(name):
    path = os.path.join(UPLOAD_FOLDER, name)
    if os.path.exists(path):
        os.remove(path)
    return redirect(url_for('index'))


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)


if __name__ == '__main__':
    app.run(debug=True)
