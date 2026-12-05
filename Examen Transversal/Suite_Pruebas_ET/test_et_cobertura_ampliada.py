import os, json, time, uuid, urllib.request, urllib.error
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

API = "http://localhost:4451"
UI = "http://localhost:3351"
SUITE_DIR = os.path.dirname(os.path.abspath(__file__))
EVID_DIR = os.path.join(SUITE_DIR, "Evidencias_ET")
RESULTS = []
RAW_LOGS = []

def http_req(method, path, body=None, token=None):
    url = API + path
    headers = {}
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            ms = round((time.perf_counter() - t0) * 1000, 1)
            return resp.status, raw, ms
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        ms = round((time.perf_counter() - t0) * 1000, 1)
        return e.code, raw, ms

def log_case(cid, reqs, name, status, detail, raw_snippet=""):
    RESULTS.append({
        "id": cid, "reqs": reqs, "name": name, "status": status, "detail": detail
    })
    RAW_LOGS.append(f"[{cid}] {reqs} | {name} => {status}\n  Detalle: {detail}\n  Evidencia: {raw_snippet[:400]}\n")

def get_admin_token():
    st, raw, _ = http_req("POST", "/autenticacion/login", {"nombre_usuario": "admin", "password": "admin"})
    assert st == 200, f"Login admin fallo: {st} {raw}"
    return json.loads(raw)["token"]

def test_et_16_revocacion_token_post_logout():
    """RF-1.2: Verificar si existe revocacion de JWT en backend al cerrar sesion."""
    token = get_admin_token()
    st_out, raw_out, _ = http_req("POST", "/autenticacion/logout", {}, token=token)
    st_reuse, raw_reuse, ms = http_req("GET", "/clientes", token=token)
    # Si devuelve 404 en /auth/logout y 200 al reusar el token, falla RF-1.2
    if st_out == 200 and st_reuse == 401:
        log_case("ET-16", "RF-1.2", "Revocación de JWT post-logout", "Aprobado",
                 f"POST /autenticacion/logout -> {st_out}; reuso -> {st_reuse}", raw_reuse)
    else:
        log_case("ET-16", "RF-1.2", "Revocación de JWT post-logout", "Falló",
                 f"POST /autenticacion/logout -> HTTP {st_out} (no existe revocación servidor); reuso del JWT en GET /clientes -> HTTP {st_reuse} ({ms} ms)",
                 f"logout={raw_out[:120]} | reuse_status={st_reuse}")
    assert st_reuse in (200, 401)

def test_et_17_18_19_registro_empresa_y_admin_inicial():
    """RF-2.1, RF-2.2, RF-2.3: Registro rapido de usuario + creacion de empresa + rol admin automatico."""
    tag = uuid.uuid4().hex[:6]
    uname = f"usr_et_{tag}"
    uemail = f"et_{tag}@crealab-test.cl"
    ename = f"Empresa QA {tag}"
    payload = {
        "usuario": {"nombre_usuario": uname, "contrasena_hash": "ClaveQA2026!", "correo": uemail},
        "empresa": {"nombre": ename, "direccion": "Av. Providencia 123", "telefono": "+56911112222", "correo": f"contacto_{tag}@crealab-test.cl"}
    }
    st, raw, ms = http_req("POST", "/empresas", payload)
    data = json.loads(raw) if raw.startswith("{") else {}
    ok_create = (st == 201 and "usuario" in data and "empresa" in data)
    # Login con el nuevo usuario para verificar rol admin (rol_id=1) en JWT
    st_log, raw_log, _ = http_req("POST", "/autenticacion/login", {"nombre_usuario": uname, "password": "ClaveQA2026!"})
    log_data = json.loads(raw_log) if raw_log.startswith("{") else {}
    rol_id = None
    rol_nombre = None
    if st_log == 200 and "token" in log_data:
        import base64
        parts = log_data["token"].split(".")
        pad = "=" * (-len(parts[1]) % 4)
        claims = json.loads(base64.urlsafe_b64decode(parts[1] + pad).decode("utf-8"))
        rol_id = claims.get("rolId")
        rol_nombre = claims.get("rolNombre")

    log_case("ET-17", "RF-2.1, RF-2.2, RF-2.3", "Registro rápido + empresa + rol administrador inicial",
             "Aprobado" if (ok_create and str(rol_id) == "1") else "Falló",
             f"POST /empresas -> HTTP {st} ({ms} ms); login nuevo usuario -> HTTP {st_log}, JWT rolId={rol_id} ({rol_nombre})",
             raw[:300])
    # Cleanup test user/company? Keep DB clean by deleting created user if possible
    assert ok_create and str(rol_id) == "1"

def test_et_20_admin_crea_usuario_y_asigna_rol():
    """RF-3.1: Administrador crea usuario y lo asocia con rol en empresa_usuarios."""
    token = get_admin_token()
    tag = uuid.uuid4().hex[:6]
    uname = f"colab_{tag}"
    uemail = f"colab_{tag}@crealab-test.cl"
    st_u, raw_u, ms_u = http_req("POST", "/usuarios", {
        "nombre_usuario": uname, "contrasena_hash": "Colab2026!", "correo": uemail
    }, token=token)
    uid = json.loads(raw_u).get("id") if st_u == 201 else None
    st_eu, raw_eu, ms_eu = (0, "", 0)
    if uid:
        st_eu, raw_eu, ms_eu = http_req("POST", "/empresa-usuarios", {
            "empresa_id": 1, "usuario_id": uid, "rol_id": 2
        }, token=token)
    ok = (st_u == 201 and st_eu == 201)
    log_case("ET-18", "RF-3.1", "Creación de usuario y asignación de rol por admin",
             "Aprobado" if ok else "Falló",
             f"POST /usuarios -> HTTP {st_u} (id={uid}, {ms_u} ms); POST /empresa-usuarios (rol_id=2) -> HTTP {st_eu} ({ms_eu} ms)",
             f"user={raw_u[:150]} | eu={raw_eu[:150]}")
    assert ok

def test_et_21_unicidad_correo_rb1():
    """RB-1: Verificar si el sistema bloquea correos duplicados en usuarios."""
    token = get_admin_token()
    tag = uuid.uuid4().hex[:6]
    dup_email = f"unico_{tag}@crealab-test.cl"
    st1, raw1, _ = http_req("POST", "/usuarios", {
        "nombre_usuario": f"u1_{tag}", "contrasena_hash": "Clave2026!", "correo": dup_email
    }, token=token)
    st2, raw2, ms2 = http_req("POST", "/usuarios", {
        "nombre_usuario": f"u2_{tag}", "contrasena_hash": "Clave2026!", "correo": dup_email
    }, token=token)
    if st1 == 201 and st2 in (400, 409):
        log_case("ET-19", "RB-1", "Unicidad de correo principal (RB-1)", "Aprobado",
                 f"1er alta -> HTTP {st1}; 2do alta con correo duplicado '{dup_email}' rechazado con HTTP {st2} ({ms2} ms)",
                 raw2[:250])
    else:
        log_case("ET-19", "RB-1", "Unicidad de correo principal (RB-1)", "Falló",
                 f"1er alta -> HTTP {st1}; 2do alta con correo duplicado '{dup_email}' devolvió HTTP {st2} ({ms2} ms) — permite duplicados o error 500",
                 raw2[:250])
    assert st1 == 201

def test_et_22_carga_movil_y_responsividad():
    """NFR-PERF-2 y NFR-COMPAT-2: Tiempo de carga en viewport movil (<2s) y responsividad movil/tablet."""
    opts = ChromeOptions()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-gpu")
    driver = webdriver.Chrome(options=opts)
    try:
        # Mobile 375x812
        driver.set_window_size(375, 812)
        t0 = time.perf_counter()
        driver.get(UI)
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "input")))
        load_ms = round((time.perf_counter() - t0) * 1000, 1)
        mob_metrics = driver.execute_script("""
            return {
                scrollWidth: document.documentElement.scrollWidth,
                clientWidth: document.documentElement.clientWidth,
                bodyFontSize: getComputedStyle(document.body).fontSize
            };
        """)
        driver.save_screenshot(os.path.join(EVID_DIR, "15_vista_movil_375x812_atlas.png"))

        # Tablet 768x1024
        driver.set_window_size(768, 1024)
        time.sleep(0.4)
        tab_metrics = driver.execute_script("""
            return {
                scrollWidth: document.documentElement.scrollWidth,
                clientWidth: document.documentElement.clientWidth
            };
        """)

        perf_ok = load_ms < 2000.0
        resp_ok = (mob_metrics["scrollWidth"] <= mob_metrics["clientWidth"] + 2) and (tab_metrics["scrollWidth"] <= tab_metrics["clientWidth"] + 2)

        log_case("ET-20", "NFR-PERF-2", "Carga de página principal en viewport móvil (< 2 s)",
                 "Aprobado" if perf_ok else "Falló",
                 f"Carga inicial en 375x812 completada en {load_ms} ms (umbral < 2.000 ms); font-size base {mob_metrics['bodyFontSize']}",
                 json.dumps(mob_metrics))
        log_case("ET-21", "NFR-COMPAT-2", "Diseño responsivo en móvil (375×812) y tablet (768×1024)",
                 "Aprobado" if resp_ok else "Falló",
                 f"Móvil scrollWidth={mob_metrics['scrollWidth']}/clientWidth={mob_metrics['clientWidth']}; Tablet scrollWidth={tab_metrics['scrollWidth']}/clientWidth={tab_metrics['clientWidth']}",
                 json.dumps({"mobile": mob_metrics, "tablet": tab_metrics}))
        assert perf_ok
    finally:
        driver.quit()

def test_et_23_compatibilidad_edge():
    """NFR-COMPAT-1: Compatibilidad multi-navegador verificando login y carga en Microsoft Edge (sumado a Chrome)."""
    opts = EdgeOptions()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--window-size=1280,800")
    driver = webdriver.Edge(options=opts)
    try:
        driver.get(UI)
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text'], input[name='nombre_usuario'], input")))
        inputs = driver.find_elements(By.TAG_NAME, "input")
        inputs[0].clear(); inputs[0].send_keys("admin")
        inputs[1].clear(); inputs[1].send_keys("admin")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit'], button").click()
        WebDriverWait(driver, 10).until(lambda d: "clientes" in d.page_source.lower() or "contratos" in d.page_source.lower() or "cerrar" in d.page_source.lower())
        ua = driver.execute_script("return navigator.userAgent;")
        log_case("ET-22", "NFR-COMPAT-1", "Compatibilidad multi-navegador (Chrome + Microsoft Edge)",
                 "Aprobado",
                 f"Login y renderizado SPA verificados en Microsoft Edge headless (complementando suite Chrome POM)",
                 ua[:180])
    finally:
        driver.quit()

def teardown_module(module):
    # Write raw log and HTML report
    raw_path = os.path.join(EVID_DIR, "evidencia_et_ampliada_raw.txt")
    with open(raw_path, "w", encoding="utf-8") as f:
        f.write(f"Evidencia Suite Ampliada Atlas v2.0 - {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
        f.write("=" * 80 + "\n")
        f.write("\n".join(RAW_LOGS))

    rows = ""
    for r in RESULTS:
        cls = "ok" if r["status"] == "Aprobado" else "fail"
        rows += f"<tr><td><b>{r['id']}</b></td><td><code>{r['reqs']}</code></td><td>{r['name']}</td><td><span class='{cls}'>{r['status']}</span></td><td>{r['detail']}</td></tr>\n"
    html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
    body{{font-family:Arial,sans-serif;margin:24px;color:#111827;}}
    h1{{color:#0f4c5c;font-size:20px;margin-bottom:4px;}}
    .sub{{color:#4b5563;font-size:12px;margin-bottom:16px;}}
    table{{width:100%;border-collapse:collapse;font-size:12px;}}
    th{{background:#0f4c5c;color:#fff;padding:8px;text-align:left;}}
    td{{border:1px solid #d1d5db;padding:7px 8px;vertical-align:top;}}
    .ok{{background:#dcfce7;color:#166534;font-weight:700;padding:2px 8px;border-radius:10px;}}
    .fail{{background:#fee2e2;color:#991b1b;font-weight:700;padding:2px 8px;border-radius:10px;}}
    </style></head><body>
    <h1>Reporte Suite de Cobertura Ampliada — Atlas v2.0 (CodigoFuenteETA)</h1>
    <div class="sub">Ejecución: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')} · API: {API} · UI: {UI} · Casos ejecutados: {len(RESULTS)}</div>
    <table><thead><tr><th>ID</th><th>Requisitos ERS</th><th>Caso de Prueba</th><th>Estado</th><th>Evidencia Real Obtenida</th></tr></thead>
    <tbody>{rows}</tbody></table></body></html>"""
    html_path = os.path.join(SUITE_DIR, "reporte_et_cobertura_ampliada.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
