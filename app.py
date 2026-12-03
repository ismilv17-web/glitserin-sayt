"""Glitserin optik xossalari - kichik Flask sayti.
Ishga tushirish:  python app.py   ->  http://127.0.0.1:5000
"""
from flask import Flask, jsonify, render_template, request

import optika

app = Flask(__name__)


@app.after_request
def security_headers(resp):
    """Ommaviy serverga qo'yilganda xavfsizlik sarlavhalari."""
    resp.headers.setdefault('X-Content-Type-Options', 'nosniff')
    resp.headers.setdefault('X-Frame-Options', 'DENY')
    resp.headers.setdefault('Referrer-Policy', 'no-referrer')
    resp.headers.setdefault('Content-Security-Policy',
                            "default-src 'self'; script-src 'self' 'unsafe-inline'; "
                            "style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
                            "connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
    return resp


def num(name, default=None):
    try:
        v = float(request.args.get(name, ''))
    except ValueError:
        return default
    return v if v == v and abs(v) < 1e6 else default   # NaN / juda katta qiymatlarni rad etamiz


@app.get('/healthz')
def healthz():
    return 'ok'


@app.get('/')
def index():
    return render_template('index.html', lim=dict(
        lam_min=optika.LAM_MIN, lam_max=optika.LAM_MAX, t_min=optika.T_MIN, t_max=optika.T_MAX))


@app.get('/api/calc')
def calc():
    lam, t = num('lam'), num('t')
    if lam is None or t is None:
        return jsonify(error="To'lqin uzunligi (nm) va haroratni (°C) raqam bilan kiriting"), 400
    if lam <= 180 or lam >= 5000:
        return jsonify(error="To'lqin uzunligi 180 va 5000 nm orasida bo'lsin"), 400
    if not -50 <= t <= 150:
        return jsonify(error="Harorat -50 va 150 °C orasida bo'lsin"), 400
    return jsonify(n=optika.n(lam, t), n20=optika.n20(lam), dn_dT=optika.dn_dT(lam),
                   in_range=optika.in_range(lam, t))


@app.get('/api/curve')
def curve():
    """vs=T: n(T) berilgan lam da.  vs=lam: n(lam) berilgan T da."""
    vs = request.args.get('vs')
    if vs == 'T':
        lam = num('lam', 589.3)
        pts = [(t, optika.n(lam, t)) for t in range(int(optika.T_MIN), int(optika.T_MAX) + 1)]
    elif vs == 'lam':
        t = num('t', 20.0)
        pts = [(l, optika.n(l, t)) for l in range(int(optika.LAM_MIN), int(optika.LAM_MAX) + 1, 10)]
    else:
        return jsonify(error="vs=T yoki vs=lam bo'lsin"), 400
    return jsonify(points=[{'x': x, 'y': y} for x, y in pts])


@app.get('/api/table')
def table():
    """Nazariy jadval: berilgan lam da T1..T2 oralig'ida qadam bilan."""
    lam, t1, t2, step = num('lam'), num('t1'), num('t2'), num('step')
    if None in (lam, t1, t2, step):
        return jsonify(error="Barcha maydonlarni raqam bilan to'ldiring"), 400
    if step <= 0 or t2 < t1:
        return jsonify(error="Qadam musbat va oxirgi harorat boshlang'ichdan kichik bo'lmasin"), 400
    if lam <= 180 or lam >= 5000 or not (-50 <= t1 <= 150 and -50 <= t2 <= 150):
        return jsonify(error="Qiymatlar ruxsat etilgan oraliqdan tashqarida"), 400
    if (t2 - t1) / step > 300:
        return jsonify(error="Qatorlar juda ko'p. Qadamni kattaroq qiling"), 400
    rows, i = [], 0
    while True:
        t = round(t1 + i * step, 6)
        if t > t2 + 1e-9:
            break
        rows.append({'t': t, 'n': optika.n(lam, t), 'in_range': optika.in_range(lam, t)})
        i += 1
    return jsonify(lam=lam, rows=rows)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
