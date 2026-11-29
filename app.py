from flask import Flask, render_template, request, jsonify
from datetime import datetime
import sqlite3

app = Flask(__name__)

def bilow_db():
    conn = sqlite3.connect('helloupp.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS fariimaha
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, qol TEXT, magac TEXT, qoraal TEXT, wakhti TEXT)''')
    conn.commit()
    conn.close()

bilow_db()

@app.route('/')
def bogga_hore():
    return render_template('index.html')

@app.route('/fariimaha/<qol>', methods=['GET'])
def hel_fariimaha(qol):
    conn = sqlite3.connect('helloupp.db')
    c = conn.cursor()
    c.execute("SELECT magac, qoraal, wakhti FROM fariimaha WHERE qol=? ORDER BY id ASC LIMIT 50", (qol,))
    xog = [{"magac": r[0], "qoraal": r[1], "wakhti": r[2]} for r in c.fetchall()]
    conn.close()
    return jsonify(xog)

@app.route('/dir', methods=['POST'])
def dir_fariin():
    xog = request.json
    qol = xog.get('qol', 'Guud').strip() or 'Guud'
    magac = xog.get('magac', 'Marti').strip() or 'Marti'
    qoraal = xog.get('qoraal', '').strip()
    if qoraal:
        wakhti = datetime.now().strftime("%H:%M")
        conn = sqlite3.connect('helloupp.db')
        c = conn.cursor()
        c.execute("INSERT INTO fariimaha (qol, magac, qoraal, wakhti) VALUES (?, ?, ?, ?)", (qol, magac, qoraal, wakhti))
        conn.commit()
        conn.close()
    return jsonify({"xaalad": "ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
