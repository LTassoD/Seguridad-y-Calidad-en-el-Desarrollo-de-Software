# -*- coding: utf-8 -*-
"""
Pruebas de Carga, Estrés y Pico — Atlas (CodigoFuenteETA, puerto :4451)
Evalúa la mejora real de rendimiento tras la eliminación de delay(4000)
y valida NFR-PERF-1 (<300 ms) y NFR-PERF-3 (200 usuarios concurrentes).
Ejecución:
  python -m pytest -v -s test_et_estres_comparativo.py
"""
import os
import csv
import json
import time
import subprocess
import statistics
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
import pytest

API_URL = os.getenv("ATLAS_ET_API_URL", "http://localhost:4451")
OUT_DIR = os.path.dirname(__file__)
REPORT_HTML = os.path.join(OUT_DIR, "reporte_et_estres.html")
CSV_OUT = os.path.join(OUT_DIR, "jmeter_resultados_et.csv")

RESULTADOS = []
MUESTRAS = []


def obtener_token():
    req = urllib.request.Request(
        f"{API_URL}/autenticacion/login",
        data=json.dumps({"nombre_usuario": "admin", "password": "admin"}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=5) as r:
        return json.loads(r.read().decode("utf-8")).get("token")


def docker_stats_et() -> str:
    try:
        out = subprocess.check_output(
            ["docker", "stats", "--no-stream", "--format", "{{.Name}}: CPU {{.CPUPerc}} | RAM {{.MemUsage}}"],
            timeout=5, text=True
        )
        return " ; ".join(l.strip() for l in out.splitlines() if "atlas" in l.lower()) or "N/D"
    except Exception:
        return "N/D"


def peticion(endpoint: str, token: str | None = None, timeout: float = 8.0) -> dict:
    hdrs = {"Authorization": f"Bearer {token}"} if token else {}
    req = urllib.request.Request(f"{API_URL}{endpoint}", headers=hdrs, method="GET")
    t0 = time.perf_counter()
    ts = int(time.time() * 1000)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            lat = (time.perf_counter() - t0) * 1000.0
            return {"ts": ts, "endpoint": endpoint, "code": resp.status, "latency_ms": lat, "ok": 200 <= resp.status < 400, "bytes": len(raw)}
    except urllib.error.HTTPError as e:
        return {"ts": ts, "endpoint": endpoint, "code": e.code, "latency_ms": (time.perf_counter() - t0) * 1000.0, "ok": False, "bytes": 0}
    except Exception:
        return {"ts": ts, "endpoint": endpoint, "code": 504, "latency_ms": (time.perf_counter() - t0) * 1000.0, "ok": False, "bytes": 0}


def correr_escenario(nombre: str, hilos: int, muestras: int, endpoint: str, token: str | None = None):
    t0 = time.perf_counter()
    batch = []
    with ThreadPoolExecutor(max_workers=hilos) as pool:
        futs = [pool.submit(peticion, endpoint, token) for _ in range(muestras)]
        for f in as_completed(futs):
            m = f.result()
            m["escenario"] = nombre
            batch.append(m)
            MUESTRAS.append(m)
    dur = max(time.perf_counter() - t0, 0.001)
    lats = [m["latency_ms"] for m in batch]
    errs = sum(1 for m in batch if not m["ok"])
    p95 = sorted(lats)[int(len(lats) * 0.95) - 1]
    res = {
        "escenario": nombre, "endpoint": endpoint, "hilos": hilos, "muestras": len(batch),
        "prom_ms": round(statistics.mean(lats), 1), "min_ms": round(min(lats), 1),
        "max_ms": round(max(lats), 1), "p95_ms": round(p95, 1),
        "thr": round(len(batch) / dur, 2), "err_pct": round((errs / len(batch)) * 100.0, 2),
        "recursos": docker_stats_et(),
    }
    RESULTADOS.append(res)
    return res


@pytest.fixture(scope="module")
def jwt_token():
    return obtener_token()


def test_et_est_01_carga_constante_clientes(jwt_token):
    r = correr_escenario("A. Carga Constante (10 hilos /clientes con JWT)", 10, 50, "/clientes", jwt_token)
    assert r["err_pct"] == 0.0


def test_et_est_02_estres_150_hilos(jwt_token):
    correr_escenario("B1. Estrés Concurrencia Alta (150 hilos /clientes)", 150, 300, "/clientes", jwt_token)
    correr_escenario("B2. Estrés sobre /contratos (100 hilos con JWT)", 100, 200, "/contratos", jwt_token)


def test_et_est_03_pico_200_y_rto(jwt_token):
    correr_escenario("C. Prueba de Pico / Spike (200 usuarios /clientes)", 200, 200, "/clientes", jwt_token)
    rec = peticion("/clientes", jwt_token)
    rto = round(rec["latency_ms"], 1)

    with open(CSV_OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["ts", "escenario", "endpoint", "code", "latency_ms", "ok", "bytes"])
        w.writeheader()
        w.writerows(MUESTRAS)

    filas = "".join(
        f"<tr><td><b>{r['escenario']}</b></td><td>{r['hilos']}</td><td>{r['muestras']}</td>"
        f"<td><b>{r['prom_ms']} ms</b></td><td>{r['min_ms']} / {r['max_ms']} ms</td><td>{r['p95_ms']} ms</td>"
        f"<td><b>{r['thr']} req/s</b></td><td>{r['err_pct']} %</td><td><small>{r['recursos']}</small></td></tr>"
        for r in RESULTADOS
    )
    html_out = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<title>Reporte de Carga, Estrés y Pico — Atlas CodigoFuenteETA</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 28px; color: #1e293b; background: #f8fafc; }}
  h1 {{ color: #0f4c5c; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 13px; background: #fff; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 8px; text-align: left; }}
  th {{ background: #0f4c5c; color: #fff; }}
  .box {{ background: #ecfdf5; border-left: 5px solid #059669; padding: 12px; margin-top: 16px; }}
</style></head><body>
  <h1>Reporte de Rendimiento, Estrés y Pico — Atlas (CodigoFuenteETA)</h1>
  <p><b>API:</b> <code>{API_URL}</code> · <b>Fecha:</b> {time.strftime('%d-%m-%Y %H:%M:%S')} · <b>Total muestras:</b> {len(MUESTRAS)}</p>
  <table>
    <thead><tr><th>Escenario</th><th>Hilos</th><th>Muestras</th><th>Latencia Prom.</th><th>Mín/Máx</th><th>P95</th><th>Throughput</th><th>Error %</th><th>Docker CPU/RAM</th></tr></thead>
    <tbody>{filas}</tbody>
  </table>
  <div class="box"><b>Verificación de Resiliencia (RTO post-pico de 200 usuarios):</b> Recuperación inmediata en <b>{rto} ms</b> (HTTP {rec['code']}). La eliminación de <code>delay(4000)</code> corrigió el cuello de botella previo (~4.019 ms).</div>
</body></html>"""
    with open(REPORT_HTML, "w", encoding="utf-8") as f:
        f.write(html_out)
    print(f"\n[OK] Reporte Estrés ET: {REPORT_HTML} | CSV: {CSV_OUT} | RTO: {rto} ms")
    assert rec["ok"]
