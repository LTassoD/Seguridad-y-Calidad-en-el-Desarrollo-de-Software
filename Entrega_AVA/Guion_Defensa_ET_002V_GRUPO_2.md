# Guion de Defensa y Banco de Preguntas Tipo — Examen Final Transversal (EFT)

**Asignatura:** ISY1102 — Seguridad y Calidad en el Desarrollo de Software
**Carrera:** Ingeniería en Desarrollo de Software
**Sección:** 002V · **Grupo 2**
**Docente:** Christian Rodrigo Álvarez Lobos
**Fecha de defensa:** Diciembre de 2026
**Ponderación:** Presentación / Defensa **32 % (Evaluación Individual)** · Encargo Grupal 8 % · Total EFT 40 %

**Integrantes (Grupo 2):**
- **Nicolás Alejandro Iturrieta Villalobos** — Bloque 1 (Contexto, Rol de la Calidad, Estrategia y Rendimiento)
- **Miguel Andrés Arredondo Vargas** — Bloque 2 (Tipos de Prueba, Ejecución, Trazabilidad ERS v2.0 y Automatización E2E)
- **Luis Mario Tasso Delgado** — Bloque 3 (Seguridad/DevSecOps, Incidentes Críticos, Plan de Mantenimiento y Dictamen Final)

> **Regla clave de la evaluación individual (32 %):** Aunque los 10 minutos se reparten en 3 bloques equilibrados (~3 min 20 s por integrante), **la calificación es individual** y el docente puede dirigir cualquiera de las preguntas de la ronda de 5 minutos a cualquier integrante. Por ello, los tres integrantes deben dominar el contenido completo y las respuestas del Banco de Preguntas.

---

## 1. Distribución del Tiempo (10:00 min exactos) y Mapeo a la Rúbrica

| Diap. | Título de la Diapositiva | Expositor | Inicio | Fin | Duración | Indicador Rúbrica (32 %) |
|---|---|---|---|---|---|---|
| 1 | Portada y anticipo de dictamen | Nicolás | 0:00 | 0:30 | 30 s | Introducción |
| 2 | Rol de la calidad, arquitectura v2.0 y Diff | Nicolás | 0:30 | 1:30 | 60 s | **IE2 (12 %)** |
| 3 | Reajustes de estrategia y justificación normativa | Nicolás | 1:30 | 2:30 | 60 s | **IE4 (14 %)** |
| 4 | Tipos de prueba: origen, propósito e impacto | Miguel | 2:30 | 3:30 | 60 s | **IE6 (19 %)** |
| 5 | Proceso de ejecución, secuencia y trazabilidad ERS | Miguel | 3:30 | 4:40 | 70 s | **IE8 (24 %)** |
| 6 | Enfoques/herramientas de seguridad y Pipeline DevSecOps | Luis | 4:40 | 5:45 | 65 s | **IE10 (19 %)** |
| 7 | Incidentes críticos, graves y legales en laboratorio | Luis | 5:45 | 6:50 | 65 s | **IE10 / IE8** |
| 8 | Salto de rendimiento, estrés (750 muestras) y móvil | Nicolás | 6:50 | 7:40 | 50 s | **IE6 / IE8** |
| 9 | Automatización E2E (POM), CI/CD y eficiencia | Miguel | 7:40 | 8:30 | 50 s | **IE8 / IE10** |
| 10 | Propuestas de mejora y Plan de Mantenimiento ISO 14764 | Luis | 8:30 | 9:20 | 50 s | **IE12 (12 %)** |
| 11 | Conclusiones y Dictamen Técnico Final | Luis (cierre grupal) | 9:20 | 10:00 | 40 s | Cierre integral |
| — | **Ronda de preguntas del docente** | **Todos** | 10:00 | 15:00 | **5 min** | **IE2 a IE12 (Individual)** |

**Balance por integrante:** Nicolás `3 min 20 s` (Slides 1, 2, 3, 8) · Miguel `3 min 00 s` (Slides 4, 5, 9) · Luis `3 min 40 s` (Slides 6, 7, 10, 11).

---

## 2. Guion Diapositiva por Diapositiva

### Diapositiva 1 · Portada (0:00 – 0:30 · Nicolás)
**Objetivo:** Presentar al equipo, situar la nueva iteración sobre `CodigoFuenteETA` y adelantar el dictamen con seguridad.

> Buenos días profesor. Somos el Grupo 2, integrado por Luis Tasso, Miguel Arredondo y quien les habla, Nicolás Iturrieta. Presentamos nuestra nueva iteración de aseguramiento de calidad, seguridad y cumplimiento normativo sobre la **versión 2.0 de la plataforma Atlas (`CodigoFuenteETA`)** de CreaLab SpA. Anticipamos desde ya nuestro dictamen técnico: el sistema resulta **NO CERTIFICADO**. Aunque evidenciamos mejoras sobresalientes en rendimiento y validaciones, persisten **5 defectos críticos y 4 graves** que impiden su salida a producción.

---

### Diapositiva 2 · Rol de la Calidad, Arquitectura v2.0 y Diff (0:30 – 1:30 · Nicolás) — *Evalúa IE2 (12 %)*
**Objetivo:** Demostrar comprensión profunda del rol de la calidad en el éxito del producto con ejemplos concretos de Atlas, y resumir los cambios reales del código.

> Para comenzar, la calidad del software, la seguridad y el cumplimiento legal no son un trámite al final del desarrollo, sino factores determinantes del éxito del producto. En **Atlas**, que almacena RUT, contratos PDF y cuentas bancarias de pymes chilenas, aplicar **ISO/IEC 25010** garantiza tiempos de respuesta ágiles y usabilidad para adultos mayores; **ISO/IEC 27001** y **OWASP Top 10** evitan accesos indebidos y fuga de información; y el marco legal chileno —hoy la **Ley N.º 19.628** con su deber de cuidado, y la reforma de la **Ley N.º 21.719** cuya vigencia fue postergada al **15 de octubre de 2027** mediante la **Ley N.º 21.855**— nos exige controles verificables desde el diseño como TLS, `bcrypt`, borrado lógico y auditoría protegida.
>
> Al comparar línea por línea la versión base (`CodigoFuenteA`) contra `CodigoFuenteETA` en Docker (`:3351` React, `:4451` Express, `:15433` PostgreSQL 15), identificamos **15 archivos nuevos y 34 modificados**: se eliminó el `delay(4000)`, se agregaron validaciones Yup, carga múltiple de hasta 10 documentos, el módulo nuevo de **Contratos Compartidos (`/public/contratos`)** y autenticación JWT en `/auditoria`.

---

### Diapositiva 3 · Reajustes de la Estrategia y Enfoque del Plan de Pruebas (1:30 – 2:30 · Nicolás) — *Evalúa IE4 (14 %)*
**Objetivo:** Justificar el reajuste estratégico y por qué la seguridad y la normativa son parte inseparable del plan.

> Frente a estos cambios, reajustamos nuestro plan de pruebas bajo **ISO/IEC/IEEE 29119** con un enfoque **mixto y basado en riesgo**: priorizamos los módulos modificados y nuevos de mayor impacto —contratos compartidos, subida múltiple, control de acceso y rendimiento— combinando **Pirámide de Testing**, **Shift-Left Security** y **Fail Fast** en CI/CD, junto con ejecución automatizada desacoplada en laboratorio Docker para obtener el diagnóstico completo sin que un fallo inicial oculte defectos en capas posteriores.
>
> Incluir seguridad y cumplimiento normativo dentro del plan es indispensable porque los **42 requisitos del ERS v2.0** involucran datos personales sensibles regulados por la legislación chilena y controles críticos de **ISO/IEC 27001** (`A.8.3`, `A.8.15`, `A.8.24`, `A.8.25` y `A.5.31`). Por eso fijamos un criterio de certificación estricto: **cero defectos críticos abiertos** y cumplimiento íntegro de los umbrales funcionales, de rendimiento y de seguridad. Le doy el pase a Miguel.

---

### Diapositiva 4 · Tipos de Prueba: Origen, Propósito e Impacto (2:30 – 3:30 · Miguel) — *Evalúa IE6 (19 %)*
**Objetivo:** Clasificar los 6 tipos de prueba explicando claramente su origen (ERS/cambio) y su impacto.

> Gracias Nicolás. Para cubrir el nuevo alcance diseñamos y ejecutamos **seis tipos de prueba**, cada uno originado en requisitos concretos del ERS v2.0:
>
> Primero, **pruebas funcionales**, originadas en `RF-1` a `RF-6` y `RB-1` a `RB-5`, que validaron validaciones Yup, registro de empresas, multi-PDF y contratos compartidos, revelando borrado físico en clientes y error 500 ante correos duplicados. Segundo, **pruebas de regresión**, originadas en las correcciones declaradas para v2.0, que confirmaron la protección JWT en `/auditoria`, el bloqueo de auto-degradación del admin y la eliminación de `delay(4000)`. Tercero, **pruebas de integración** entre React, Express/Yup y PostgreSQL, que evidenciaron la falta de transacciones al eliminar contratos.
>
> Cuarto, **pruebas de seguridad** (SAST, SCA, Pentest y DAST), originadas en `NFR-SEG-1..9` y el nuevo módulo público, cuyo impacto fue exponer 5 brechas críticas y 4 graves. Quinto, **pruebas de rendimiento y estrés** (`NFR-PERF-1..3`), con 750 muestras hasta 200 usuarios. Y sexto, **E2E, usabilidad y compatibilidad** (`NFR-USAB` y `NFR-COMPAT`), con Selenium POM, validación móvil/tablet y soporte multi-navegador en Chrome y Microsoft Edge.

---

### Diapositiva 5 · Proceso de Ejecución, Secuencia Lógica y Trazabilidad ERS v2.0 (3:30 – 4:40 · Miguel) — *Evalúa IE8 (24 %)*
**Objetivo:** Mostrar lógica secuencial y trazabilidad explícita de los 42 requisitos (el indicador de mayor peso: 24 %).

> Nuestro proceso de ejecución del 5 de diciembre siguió una secuencia lógica de cinco pasos reproducibles: primero ejecutamos la auditoría diferencial y SAST (`auditor_et_diff_sast.py`), hallando **78 hallazgos estáticos**; segundo levantamos `CodigoFuenteETA` en Docker; tercero corrimos la suite API funcional y de seguridad (`ET-01` a `ET-15`, 0,88 s); cuarto ampliamos la cobertura con `ET-16` a `ET-22` (8,21 s) cubriendo logout, registro, roles, `RB-1`, móvil y Edge; y quinto ejecutamos E2E Selenium POM (12,58 s) y estrés con 750 muestras (9,83 s). En total: **29 casos estructurados**, 20 aprobados y 9 fallidos, con cero bloqueados.
>
> Como se ve en la tabla de trazabilidad, cada módulo del ERS se mapea directamente a sus casos ejecutados. En total cubrimos plenamente **36 de los 42 requisitos oficiales (85,7 %)** —con **17 conformes** y **19 con defectos**—, más **2 de cobertura parcial** (`NFR-USAB-1` y `NFR-USAB-3`, sumando **38/42 = 90,5 % auditado total**), y declaramos con honestidad **4 requisitos fuera del alcance de laboratorio**: respaldos productivos (`NFR-SEG-7`), disponibilidad mensual 99,5 % (`NFR-DIS-1`), ventanas de mantenimiento (`NFR-DIS-2`) y pruebas con usuarios reales adultos mayores (`NFR-USAB-2`). Le doy el pase a Luis.

---

### Diapositiva 6 · Enfoques y Herramientas de Seguridad + Pipeline DevSecOps (4:40 – 5:45 · Luis) — *Evalúa IE10 (19 %)*
**Objetivo:** Describir cada enfoque y herramienta de seguridad, su finalidad en la detección y cómo se integran en el Pipeline DevSecOps.

> Gracias Miguel. En seguridad aplicamos **defensa en profundidad** combinando cinco enfoques complementarios integrados en nuestro pipeline DevSecOps de GitHub Actions:
>
> Primero, **detección de secretos Shift-Left** con **Gitleaks v2**, que escanea el historial Git antes del merge y detecta `JWT_SECRET="inseguro"` y credenciales en `db.js`. Segundo, **SCA** con **`npm audit`**, que identificó **10 vulnerabilidades en Backend** (1 Critical, 7 High) y **25 en Frontend** (1 Critical, 17 High) y bloqueó automáticamente el Job 2 en nuestro Run #2 (`exit code 1`). Tercero, **SAST de caja blanca** con **SonarQube Community 26.12** —que arrojó **Security Rating E** con 4 vulnerabilidades (incluido 1 *Blocker* por la contraseña PostgreSQL en `db.js:6`) y **0,0 % de cobertura unitaria**—, **ESLint 9** (`9 errores` y `3 warnings` en 8 archivos del Frontend) y nuestro auditor diferencial (**78 hallazgos**). Cuarto, **Pentesting de caja gris** con **Pytest**, `curl` y Swagger UI para explotar lógica real de endpoints. Y quinto, **DAST de caja negra** con **OWASP ZAP 2.17.1**, que detectó **1 alerta High** (*Vulnerable JS Library* en `swagger-ui-bundle.js`), `CORS *`, ausencia de `CSP`, `Anti-clickjacking`, `X-Powered-By` y falta de TLS. Como muestra el Diagrama 1 —arquitectura objetivo completa de 5 etapas, de las cuales 4 jobs ya corrieron en GitHub Actions Run #2—, cada etapa actúa como compuerta *Fail Fast* trazable a ISO 27001, ISO 25010, OWASP y las leyes chilenas.

---

### Diapositiva 7 · Incidentes Críticos, Graves y Legales Comprobados en Laboratorio (5:45 – 6:50 · Luis) — *Refuerza IE10 / IE8*
**Objetivo:** Exponer con precisión técnica los hallazgos más graves, destacando la "prueba reina" y el bug nuevo de v2.0.

> Al llevar esos hallazgos a ejecución real demostramos **5 defectos Críticos, 4 Graves y 1 Moderado**. Destaco dos críticos por su impacto directo:
>
> El primero es nuestra **prueba reina (`ET-BUG-01` / `ET-08`)**: en `contracts.js:534`, `DELETE /contratos/:id` ejecuta primero los `DELETE` en PostgreSQL y recién después llama a `getUserFromAuthHeader(req)`. Resultado: una petición **sin token JWT** eliminó físicamente el contrato ID 4 (`GET` posterior `404`), luego falló al insertar `usuario_id = null` en `auditoria` devolviendo `HTTP 500` con el mensaje interno de PostgreSQL y **sin dejar rastro de auditoría**.
>
> El segundo es **nuevo de esta versión v2.0 (`ET-BUG-02` / `ET-07`)**: el módulo de Contratos Compartidos (`public-contracts.js`) acepta contraseñas débiles de 4 caracteres, las guarda en texto plano en `share_password_hash` y exige enviarlas por URL (`?password=1234`), quedando expuestas en logs e historial. A esto se suman contraseñas sin `bcrypt` (`ET-BUG-03`), subida múltiple sin `fileFilter` que aceptó `.exe` y `.html` con XSS (`ET-BUG-04`), secretos hardcodeados (`ET-BUG-05`), `editor` creando clientes (`ET-BUG-06`), ausencia de bloqueo y de `logout` con revocación (`ET-BUG-07`), falta de `helmet()`/TLS (`ET-BUG-08`), fuga SQL `500` también en correo duplicado `RB-1` (`ET-BUG-09`) y borrado físico en clientes (`ET-BUG-10`). Paso con Nicolás para rendimiento.

---

### Diapositiva 8 · Salto de Rendimiento, Estrés y Vista Móvil (6:50 – 7:40 · Nicolás) — *Refuerza IE6 / IE8*
**Objetivo:** Destacar objetivamente el gran avance en rendimiento y compatibilidad móvil/Edge.

> No todo fueron hallazgos negativos: la auditoría también cuantificó un salto radical en eficiencia. Al eliminarse `delay(4000)`, la latencia CRUD de `GET /clientes` cayó de **4.011 ms a 11,7 ms** —una mejora del **99,7 %**, cumpliendo holgadamente el umbral `NFR-PERF-1` de 300 ms.
>
> En las pruebas de carga, estrés y pico con **750 muestras reales** hasta **200 usuarios concurrentes autenticados con JWT**, la API sostuvo entre **240 y 271 req/s con 0,0 % de error** y un tiempo de recuperación (**RTO**) inmediato de **7,0 ms**. Además, la suite ampliada confirmó carga inicial móvil en **390,1 ms** (muy bajo el límite de 2 segundos de `NFR-PERF-2`), respaldada por **Google Lighthouse oficial** (**Performance 93**, **Accessibility 96**, **Best Practices 100**), tipografía base de 14 px, cero desborde horizontal en móvil y tablet (`ET-21`) y compatibilidad estable tanto en Chrome como en Microsoft Edge (`ET-22`). Continúa Miguel con automatización.

---

### Diapositiva 9 · Automatización E2E (POM), CI/CD y Eficiencia (7:40 – 8:30 · Miguel) — *Refuerza IE8 / IE10*
**Objetivo:** Mostrar evidencia visual real de Selenium POM + GitHub Actions y respaldar con números el ahorro de -93,3 %.

> Para hacer sostenible esta verificación, automatizamos los flujos críticos de navegador con **Selenium WebDriver y patrón Page Object Model (`LoginPage` y `AtlasAppPage`)**, validando login, navegación de clientes/contratos y logout en **12,58 segundos** con 100 % de éxito, como se aprecia en la captura superior. Debajo mostramos la captura del **Run #1** de nuestro pipeline en **GitHub Actions** (`17 s`, *Success* en Gitleaks y Build & SCA); luego, en el **Run #2** (`30 s`, commit `72d8f5f`), integramos los 4 jobs completos generando dos *Artifacts* descargables (`gitleaks-results.sarif` y `reporte-sast-atlas`) y activando **Fail Fast**, que bloqueó el despliegue a Staging por `npm audit` y `ESLint`.
>
> En términos de eficiencia, desglosamos cada tarea del ciclo completo: lo que manualmente toma **180 minutos (3 horas)** se reduce a **12 minutos** con nuestras suites automatizadas (`31,50 s` locales + `30 s` en CI/CD), logrando un **ahorro comprobado del 93,3 %** que habilita ejecutar regresión en cada Pull Request. Cierra Luis con el Plan de Mantenimiento y el dictamen.

---

### Diapositiva 10 · Propuestas de Mejora y Plan de Mantenimiento ISO/IEC 14764 (8:30 – 9:20 · Luis) — *Evalúa IE12 (12 %)*
**Objetivo:** Comunicar los 4 frentes de mantenimiento vinculados con estándares internacionales y legislación chilena.

> Como demostró el nuevo módulo de contratos compartidos, corregir bugs hoy no basta si cada nueva versión puede reintroducir vulnerabilidades. Por eso estructuramos un **Plan de Mantenimiento bajo ISO/IEC 14764** articulado con **ISO 25010, ISO 27001 y las Leyes 19.628, 21.719 y 21.855** en cuatro frentes:
>
> **Correctivo (Sprint 0, prioridad P0 y P1):** cerrar los 5 críticos y 4 graves —middleware global `authenticateJWT` + RBAC + transacciones `BEGIN/COMMIT`, `bcrypt` ≥ 12 caracteres sin `?password=` en URL, `fileFilter` con *magic bytes*, bloqueo de 5 fallos, revocación en logout, TLS/`helmet()` y mapeo de error SQL `23505` a `HTTP 409`. **Preventivo (en cada PR):** mantener obligatorio el pipeline CI/CD con Gitleaks, `npm audit`, SonarQube Rating A y Selenium POM. **Adaptativo (trimestral):** preparar derechos ARCO y notificación de brechas para la vigencia de la Ley 21.719 el **15-10-2027** y actualizar imágenes Docker. Y **Perfectivo (por release):** implementar borrado lógico (`RF-4.2`), pruebas unitarias ≥ 80 % y WCAG 2.1 AA, todo gobernado por **4 Release Gates obligatorios**.

---

### Diapositiva 11 · Conclusiones y Dictamen Técnico Final (9:20 – 10:00 · Luis)
**Objetivo:** Cerrar de forma contundente, equilibrada y profesional dentro del límite de 10 minutos.

> En conclusión, `CodigoFuenteETA` muestra un avance técnico innegable en rendimiento (-99,7 % de latencia, 200 usuarios sin error, carga móvil en 390 ms) y en validaciones con Yup. Sin embargo, los **5 incidentes críticos y 4 graves abiertos** vulneran hoy el deber de cuidado de la **Ley N.º 19.628** y controles esenciales de **ISO/IEC 27001**, e impiden prepararse para la **Ley N.º 21.719**.
>
> Por todo lo anterior, nuestro dictamen técnico formal es **SISTEMA NO CERTIFICADO**. Atlas no es apto para producción en su estado actual, pero con la ejecución del Sprint 0 correctivo, nuestro pipeline DevSecOps y el Plan de Mantenimiento ISO/IEC 14764, CreaLab SpA cuenta con una hoja de ruta concreta y automatizada para certificar la versión 2.1. Muchas gracias por su atención; quedamos atentos a sus preguntas.

---

## 3. Banco de Preguntas Tipo del Docente y Respuestas Modelo (Ronda de 5 min)

### Bloque IE2 · Rol de la calidad, seguridad y cumplimiento legal
1. **¿Por qué no basta con que Atlas funcione rápido y valide formularios con Yup para certificarlo?**
   - *Respuesta:* Porque bajo **ISO/IEC 25010** la calidad es multidimensional: la eficiencia (`11,7 ms`) y la adecuación funcional no compensan la ausencia de seguridad (`NFR-SEG`) ni el incumplimiento legal. En una plataforma chilena que almacena RUT, contratos PDF y cuentas bancarias, un solo fallo como `DELETE /contratos/:id` sin autenticación destruye la integridad y expone a CreaLab SpA a responsabilidad legal por la **Ley N.º 19.628** y futura sanción bajo la **Ley N.º 21.719**.

2. **¿Cuál es la situación legal actual en Chile respecto a la Ley 19.628 y la Ley 21.719?**
   - *Respuesta:* Hoy rige la **Ley N.º 19.628**, que ya impone el deber de cuidado y confidencialidad sobre datos personales. La reforma integral de la **Ley N.º 21.719** —que crea la Agencia de Protección de Datos Personales, fortalece derechos ARCO y establece multas— vio postergada su entrada en vigencia al **15 de octubre de 2027** por la **Ley N.º 21.855** (publicada el 23-11-2026). Esto no elimina la obligación técnica: da un horizonte de mantenimiento adaptativo que Atlas debe cumplir desde el diseño.

3. **¿Cómo se conecta el cumplimiento normativo con el código fuente de Atlas?**
   - *Respuesta:* Cada exigencia legal/normativa se traduce en controles verificables en código: `ISO 27001 A.8.3` exige middleware JWT y RBAC antes de cada controlador; `A.8.24` exige TLS (`NFR-SEG-1`) y `bcrypt` (`NFR-SEG-2`); `A.8.15` exige auditoría inmutable y protegida (`RF-6.1`), rota hoy en `DELETE /contratos/:id`; y la trazabilidad legal exige borrado lógico (`RF-4.2`) en lugar de `DELETE FROM clientes`.

---

### Bloque IE4 · Estrategia y reajustes del plan de pruebas
4. **¿Qué reajustes concretos hicieron al plan de pruebas respecto a la iteración anterior del semestre?**
   - *Respuesta:* Cinco reajustes principales: (1) ejecutamos un análisis diferencial automatizado (`auditor_et_diff_sast.py`) para detectar exactamente los +15 archivos nuevos y 34 modificados; (2) incorporamos casos nuevos para validaciones Yup (`ET-03`), carga múltiple y seguridad de Contratos Compartidos (`ET-06`/`ET-07`); (3) incorporamos `test_et_cobertura_ampliada.py` (`ET-16..ET-22`: logout, registro, roles, `RB-1`, móvil y Edge) alcanzando **36/42 requisitos cubiertos plenamente (85,7 %)**; (4) re-ejecutamos carga/estrés sobre `/clientes` autenticado (750 muestras) al desaparecer `delay(4000)`; y (5) integramos el pipeline real en GitHub Actions con *Fail Fast*.

5. **¿Por qué usaron ejecución "desacoplada" en laboratorio si el pipeline CI/CD usa Fail Fast?**
   - *Respuesta:* Son complementarios según el contexto: en **CI/CD** aplicamos *Fail Fast* para detener inmediatamente un despliegue inseguro y ahorrar recursos (como ocurrió en Run #2 cuando fallaron `npm audit` y `ESLint`). En cambio, en el **laboratorio de auditoría** corrimos todas las suites de forma desacoplada para que un fallo temprano (por ejemplo, `ET-07` o `ET-08`) no impidiera descubrir el resto de defectos (`ET-09..ET-19`) ni medir los 200 usuarios concurrentes.

6. **¿Cuáles fueron sus criterios de aceptación y certificación?**
   - *Respuesta:* Cero defectos Críticos abiertos; 100 % de controles críticos de seguridad conformes (sin IDOR, `bcrypt` ≥ 12 chars, sin contraseñas en URL, `fileFilter` de 5 formatos, bloqueo 5 fallos, revocación logout y TLS); CRUD `< 300 ms`, carga móvil `< 2 s`, 200 usuarios con error `< 1 %` y `RTO < 30 s`.

---

### Bloque IE6 · Tipos de prueba, origen e impacto
7. **¿Cuál es la diferencia entre una prueba funcional, una de regresión y una de integración en su proyecto?**
   - *Respuesta:* La **funcional** verifica si un requisito del negocio cumple su especificación (ej. `ET-06` validando que se puedan subir 2 PDFs y compartir el enlace). La de **regresión** re-verifica funcionalidad existente tras un cambio para confirmar que se arregló una falla previa sin romper nada (ej. `ET-04` en `/auditoria` y `ET-15` tras quitar `delay(4000)`). La de **integración** valida el contrato real entre capas —React, middleware Yup, Express y PostgreSQL— (ej. al probar `DELETE /contratos/4` se rompió la integración entre `contratos` y `auditoria` por falta de transacción).

8. **¿Por qué evaluaron rendimiento con 4 escenarios (750 muestras) y qué significa el RTO de 7,0 ms?**
   - *Respuesta:* Porque `NFR-PERF-1` pide latencia `< 300 ms` bajo carga normal (validado en 10 hilos y 5 mediciones CRUD: `11,7 ms`), mientras que `NFR-PERF-3` exige soportar **200 usuarios concurrentes** (validado en estrés 150/100 hilos y pico de 200 hilos con `0 %` error). El **RTO** (*Recovery Time Objective*) mide cuánto demora el servicio en volver a responder sano tras el pico extremo; `7,0 ms` demuestra que el pool de PostgreSQL y Express se recuperaron de inmediato sin quedar degradados.

9. **En `ET-20`/`ET-21` mencionan viewport móvil `375×812`, pero en la evidencia cruda aparece `clientWidth: 512`. ¿Por qué?**
   - *Respuesta:* Excelente observación técnica: Chrome en Windows impone un ancho mínimo de ventana de ~500 px cuando se redimensiona con `set_window_size(375, 812)` en Selenium (sin emulación CDP *deviceMetrics*). Aun así, el test midió `scrollWidth === clientWidth` (`512 === 512` y `746 === 746` en tablet) confirmando cero desborde horizontal, carga en `390,1 ms` (< 2 s) y tipografía base `14 px` (≥ 12 px). Como mejora perfectiva proponemos usar emulación móvil nativa vía CDP y auditoría Lighthouse WCAG 2.1 AA.

---

### Bloque IE8 · Ejecución, secuencia y trazabilidad
10. **¿Por qué en las capturas de consola de Pytest aparece `11 passed` y `6 passed` si el informe reporta 9 casos fallidos?**
    - *Respuesta:* Porque las suites API (`test_et_funcional_y_seguridad.py` y `test_et_cobertura_ampliada.py`) fueron diseñadas en **modo auditoría no-bloqueante**: `PASSED` en Pytest significa que cada función ejecutó el escenario de principio a fin y capturó la evidencia HTTP completa sin abortar el ciclo (evitando que un fallo temprano oculte el resto de las vulnerabilidades). Internamente, cada función evalúa la respuesta de Atlas contra el ERS v2.0 y registra `Estado = Falló` en los reportes HTML y trazas crudas. Por lo tanto, los **9 casos fallidos** (`ET-07..ET-11`, `ET-13`, `ET-14`, `ET-16`, `ET-19`) demuestran **defectos reales de `CodigoFuenteETA`**, no errores de nuestra suite de pruebas.

11. **¿Por qué quedaron 4 requisitos del ERS v2.0 sin cobertura en laboratorio y de dónde sale el 38/42 (90,5 %)?**
    - *Respuesta:* Por honestidad técnica y alcance real del entorno Docker local: `NFR-SEG-7` (respaldos productivos), `NFR-DIS-1` (disponibilidad mensual 99,5 %) y `NFR-DIS-2` (ventanas de mantenimiento) requieren operación continua en producción; y `NFR-USAB-2` exige sesiones con usuarios reales adultos mayores. De los 42 requisitos oficiales, **36 tienen cobertura plena (85,7 %)** y **2 tienen cobertura parcial (4,8 %)**: `NFR-USAB-1` (auditoría oficial Google Lighthouse v2.0 con Accessibility `96/100` y fuente `14 px`, faltando validación con adultos mayores) y `NFR-USAB-3` (mensajes Yup en `ET-03`, pendiente de cobertura en errores `500`), lo que totaliza **38/42 (90,5 % auditado combinado)**.

12. **Explique el flujo de trazabilidad de un requisito desde el ERS hasta el dictamen.**
    - *Respuesta:* Ejemplo con `RF-5.2` (múltiples documentos en 5 formatos + invitación): en el ERS v2.0 se clasifica como funcional/seguridad → se diseñan `ET-06` (funcional multi-PDF/compartir), `ET-07` (seguridad clave/URL) y `ET-09` (subida `.exe`/`.html`) → se ejecutan en `test_et_funcional_y_seguridad.py` generando trazas en `evidencia_et_raw_http.txt` → `ET-06` aprueba, pero `ET-07` y `ET-09` fallan generando `ET-BUG-02` y `ET-BUG-04` (Críticos) → ambos gatillan el dictamen **NO CERTIFICADO** y las acciones P0 del Sprint 0.

13. **¿Cómo respaldan la afirmación de un 93,3 % de ahorro de tiempo con automatización?**
    - *Respuesta:* Mediante una tabla desglosada de las 6 actividades del ciclo (despliegue/smoke, 22 pruebas API/móvil/Edge, estrés 750 muestras, E2E POM, Diff SAST + CI/CD y reportes): manualmente suman **180 minutos (3 horas)**; automatizadas con nuestros 5 scripts (`31,50 s` reales medidos) más `30 s` en GitHub Actions y operación Docker toman **12 minutos**, equivalente a **-93,3 %** de esfuerzo por iteración.

---

### Bloque IE10 · Enfoques, herramientas de seguridad y hallazgos
14. **¿Cuál es la diferencia entre Gitleaks, SCA (`npm audit`), SAST, DAST y Pentesting?**
    - *Respuesta:* **Gitleaks** busca credenciales/secretos en el repositorio Git (Shift-Left); **SCA (`npm audit`)** busca CVEs en librerías de terceros (halló **10 vulns en Backend y 25 en Frontend**); **SAST** (**SonarQube 26.12** con Security Rating **E** y Blocker en `db.js:6`, **ESLint 9** con 9 errores/3 warnings y `auditor_et` con 78 hallazgos) analiza el código fuente en reposo (caja blanca); **DAST** (**OWASP ZAP 2.17.1**, 1 High en `swagger-ui-bundle.js`, `CORS *`, `CSP`, `Anti-clickjacking`) escanea la aplicación viva desde afuera (caja negra); y **Pentesting de caja gris** (Pytest/`curl`/Swagger UI) explota fallas de lógica de negocio como IDOR, RBAC o borrado sin JWT.

15. **¿Por qué `DELETE /contratos/4` devolvió `HTTP 500` y aun así eliminó el contrato de la base de datos?**
    - *Respuesta:* Porque en `BACKEND/src/routes/contracts.js:534-553` no existe validación previa de JWT ni transacción `BEGIN ... COMMIT`. Primero ejecuta `DELETE FROM documentos_contrato` y `DELETE FROM contratos` (que se comitean automáticamente en PostgreSQL); recién en la línea 546 llama a `getUserFromAuthHeader(req)`, que devuelve `null` al no haber token; luego intenta insertar `null` en `auditoria.usuario_id` (que tiene restricción `NOT NULL`), PostgreSQL lanza excepción y el `catch` responde `HTTP 500` exponiendo `err.message`. Es un error cuádruple: IDOR destructivo, sin transacción, sin auditoría y fuga de esquema SQL.

16. **¿Cómo se corrige exactamente la vulnerabilidad del nuevo módulo de Contratos Compartidos (`ET-BUG-02`)?**
    - *Respuesta:* En cuatro pasos: (1) exigir contraseña mínima de 12 caracteres alfanuméricos con símbolo y guardarla con `bcrypt` (coste ≥ 12) en `share_password_hash`; (2) en `POST /public/contratos/:token/verify`, comparar con `bcrypt.compare` y emitir un token temporal firmado de corta vigencia (o cookie `httpOnly; Secure; SameSite=Strict`); (3) eliminar por completo `req.query.password` de `/files` y `/file/:fileId`, autenticando solo por cabecera `Authorization` o cookie; y (4) agregar `express-rate-limit` y cabeceras `Content-Disposition: attachment` + `X-Content-Type-Options: nosniff`.

17. **¿Qué detectó el caso `ET-19` (`RB-1`) si la base de datos sí impidió duplicar el correo?**
    - *Respuesta:* PostgreSQL efectivamente tiene la restricción `UNIQUE` (`usuarios_correo_key`), pero el backend no captura el error código `23505` ni responde un `HTTP 409 Conflict` amigable. En su lugar devuelve `HTTP 500` exponiendo literalmente el nombre interno de la restricción SQL (`duplicate key value violates unique constraint "usuarios_correo_key"`), violando `NFR-USAB-3` y filtrando estructura interna de base de datos (`OWASP A05`).

---

### Bloque IE12 · Plan de Mantenimiento y Gobernanza
18. **Explique los cuatro tipos de mantenimiento de ISO/IEC 14764 aplicados a Atlas.**
    - *Respuesta:* (1) **Correctivo (Sprint 0):** cerrar los 5 críticos y 4 graves antes de producción, re-verificando con Pytest y ZAP; (2) **Preventivo (continuo en cada PR):** mantener obligatorio el pipeline CI/CD (Gitleaks, `npm audit`, SonarQube Rating A, Selenium POM) para evitar regresiones; (3) **Adaptativo (trimestral):** adecuar Atlas a la Ley 21.719 antes del 15-10-2027 (derechos ARCO, retención, brechas) y actualizar imágenes base Docker; y (4) **Perfectivo (por release):** incorporar borrado lógico (`RF-4.2`), pruebas unitarias ≥ 80 % (Jest/Vitest) y accesibilidad WCAG 2.1 AA.

19. **¿Qué son los 4 Release Gates y cómo evitan que vuelva a ocurrir un error como `public-contracts.js`?**
    - *Respuesta:* Son cuatro compuertas automáticas obligatorias antes de pasar cualquier versión a producción: **Security Gate** (0 Críticas/Altas en SAST/DAST/SCA y Rating A), **Quality Gate** (deuda técnica < 5 % y 100 % Selenium POM en verde), **Resilience Gate** (CRUD < 300 ms, 200 usuarios < 1 % error, RTO < 30 s, RPO = 0) y **Compliance Gate** (TLS activo, `bcrypt`, borrado lógico y auditoría inmutable). Si un desarrollador agrega un nuevo módulo inseguro, el pipeline lo bloquea automáticamente antes del despliegue.

---

## 4. Checklist Rápido Pre-Defensa

- [ ] Subir a AVA el archivo oficial **`ET_002V_GRUPO_2.pdf`** desde la carpeta `Entrega_AVA/`.
- [ ] Abrir **`Presentacion_ET_002V_GRUPO_2.pptx`** en modo presentador (tiene notas actualizadas y sincronizadas en las 11 láminas).
- [ ] Ensayar una corrida completa con cronómetro para no superar los **10:00 minutos** (máximo 1 min por lámina).
- [ ] Repasar los 5 números clave que todos deben saber de memoria: **36/42 (85,7 %) cobertura plena**, **29 casos (20 OK / 9 fallidos)**, **78 hallazgos SAST**, **5 Críticos / 4 Graves / 1 Moderado**, **`4.011 → 11,7 ms` (-99,7 %) y 750 muestras con 0 % error (RTO `7,0 ms`)**, y **-93,3 % de ahorro (180 → 12 min)**.
- [ ] Tener claro el marco legal vigente: **Ley 19.628** (hoy vigente) + **Ley 21.719** postergada al **15-10-2027** por la **Ley 21.855**.

<div style="page-break-before: always"></div>

## 5. Glosario de Términos Técnicos y Normativos

> **Uso del glosario:** reúne los términos que aparecen en el guion, las láminas y el informe `ET_002V_GRUPO_2.pdf`. Cada definición incluye, cuando aplica, dónde se usa en Atlas v2.0, para responder con un ejemplo concreto en la ronda de preguntas.

### 5.1. Términos técnicos de calidad, pruebas y seguridad

| Término | Definición y uso en Atlas v2.0 |
|---|---|
| **Artifact (GitHub Actions)** | Archivo que un workflow guarda al terminar y que se puede descargar desde la ejecución. En el Run #2 se generaron dos: `gitleaks-results.sarif` y `reporte-sast-atlas`. |
| **Auditoría diferencial (diff)** | Comparación línea a línea entre dos versiones del código. Entre `CodigoFuenteA` y `CodigoFuenteETA` detectó 15 archivos nuevos y 34 modificados (`auditor_et_diff_sast.py`). |
| **bcrypt** | Algoritmo de *hash* lento y con sal, diseñado para almacenar contraseñas. Lo exige NFR-SEG-2; Atlas v2.0 no lo usa (ET-BUG-02 y ET-BUG-03). |
| **Borrado lógico vs. físico** | El lógico marca el registro como inactivo (`activo = false`, `deleted_at`) y conserva la trazabilidad. El físico lo elimina con `DELETE FROM`. RF-4.2 exige el lógico (ET-14, ET-BUG-10). |
| **Caja blanca / gris / negra** | Enfoques según cuánto se conoce del sistema: blanca analiza el código fuente (SAST); gris ataca la aplicación conociendo rutas y lógica (Pentesting con Pytest); negra la observa solo desde afuera (DAST). |
| **CI/CD** | Integración y entrega continuas: cada *push* o *pull request* ejecuta automáticamente compilación, análisis y pruebas. En Atlas: `.github/workflows/ci-devsecops-atlas.yml`. |
| **Cobertura plena / parcial** | Plena: el requisito del ERS fue verificado completamente por al menos un caso. Parcial: solo una parte (NFR-USAB-1 y NFR-USAB-3). Atlas: 36/42 plena (85,7 %) y 38/42 sumando parciales (90,5 %). |
| **Conforme / Con defectos** | Resultado de un requisito cubierto: conforme si cumple el ERS; con defectos si al menos un caso falló. De los 36 cubiertos: 17 conformes y 19 con defectos. |
| **CORS** | *Cross-Origin Resource Sharing*: cabecera que define qué dominios pueden llamar a la API. `Access-Control-Allow-Origin: *` permite cualquiera (ET-13, ET-BUG-08). |
| **CSP, X-Frame-Options, nosniff** | Cabeceras de seguridad HTTP que mitigan XSS, *clickjacking* y ejecución de archivos con tipo MIME falso. Se agregan con `helmet()`; Atlas no las envía. |
| **CSRF** | *Cross-Site Request Forgery*: un sitio malicioso hace que el navegador de la víctima envíe peticiones autenticadas sin que lo sepa. Cubierto por NFR-SEG-5. |
| **CVE** | *Common Vulnerabilities and Exposures*: identificador público de una vulnerabilidad conocida. `npm audit` busca CVE en las dependencias. |
| **Códigos HTTP clave** | 200 OK · 201 creado · 400 datos inválidos · 401 no autenticado · 404 no encontrado · 409 conflicto (duplicado) · 429 demasiadas peticiones · 500 error interno del servidor. |
| **DAST** | *Dynamic Application Security Testing*: análisis de la aplicación en ejecución (cabeceras, CORS, respuestas). Herramientas: OWASP ZAP e inspección HTTP (ET-13). |
| **DevSecOps** | Integración de la seguridad en todo el ciclo de desarrollo y operación, automatizando controles dentro del pipeline CI/CD. |
| **Docker / Docker Compose** | Contenedores que empaquetan cada servicio con sus dependencias. Compose levanta los tres servicios de Atlas: frontend `:3351`, API `:4451` y PostgreSQL `:15433`. |
| **E2E (End-to-End)** | Prueba de un flujo completo desde el navegador, como lo haría un usuario. Atlas: E2E-01..03 con Selenium POM (login, clientes/contratos, logout). |
| **ERS** | Especificación de Requerimientos de Software. La v2.0 de Atlas define 42 requisitos: 17 RF, 9 NFR-SEG, 3 NFR-PERF, 4 NFR-USAB, 2 NFR-DIS, 2 NFR-COMPAT y 5 RB. |
| **ESLint** | Analizador estático de JavaScript (linter). Ejecutado localmente el 13-12-2026 sobre 40 archivos del Frontend: 12 problemas (9 errores y 3 advertencias, principalmente `no-unused-vars`), `exit code 1`. Aporta calidad de código más que hallazgos de seguridad. |
| **Fail Fast** | Principio de detener el pipeline en cuanto falla un control crítico para no desplegar una versión insegura. |
| **Gitleaks** | Herramienta que busca secretos (claves, contraseñas, tokens) en el repositorio y su historial. Detecta `JWT_SECRET` y la URI de PostgreSQL en `db.js`. |
| **Hallazgo SAST vs. defecto (ET-BUG)** | Un hallazgo es una alerta del análisis estático (78: 26 C, 4 G, 48 M). Un defecto ET-BUG es un problema consolidado y confirmado con evidencia (10: 5 críticos, 4 graves y 1 moderado). Varios hallazgos pueden corresponder a un mismo defecto. |
| **Hash** | Transformación irreversible de un dato. Las contraseñas deben guardarse como *hash* (bcrypt), nunca en texto plano. |
| **helmet()** | Middleware de Express que agrega en una sola línea las cabeceras de seguridad HTTP (CSP, X-Frame-Options, nosniff, entre otras). |
| **IDOR** | *Insecure Direct Object Reference*: acceder o modificar un recurso cambiando su ID sin que el servidor verifique permisos. Atlas: `DELETE /contratos/4` sin token (ET-08, ET-BUG-01). |
| **JWT** | *JSON Web Token*: token firmado que identifica al usuario en cada petición. Se firma con `JWT_SECRET`; Atlas no lo revoca en el logout (ET-16). |
| **Magic bytes** | Primeros bytes de un archivo que identifican su tipo real, sin depender de la extensión. Sirven para validar uploads (ET-BUG-04). |
| **Middleware** | Función de Express que se ejecuta antes del controlador: por ejemplo `authenticateJWT`, `authorizeRole` o `validate.js` (Yup). |
| **Modo auditoría no-bloqueante** | Diseño de las suites de Pytest: cada función ejecuta el escenario completo y registra el veredicto en el reporte sin abortar. Por eso la consola muestra `passed` aunque haya 9 casos con veredicto Falló (defectos reales de Atlas). |
| **multer / fileFilter** | `multer` procesa la subida de archivos en Express; `fileFilter` es la función que decide qué tipos se aceptan. Atlas no la define, por eso acepta `.exe` y `.html`. |
| **npm audit (SCA)** | Revisa las dependencias de `package.json` contra bases de CVE. Con `--audit-level=high` termina con `exit code 1` si hay vulnerabilidades altas o críticas. En v2.0: 10 en Backend (1 crítica en `proxy-addr`, 7 altas, 2 moderadas) y 25 en Frontend (1 crítica en `cross-spawn`, 17 altas, 6 moderadas, 1 baja). |
| **OWASP ZAP** | Escáner DAST de código abierto que explora y ataca la aplicación en ejecución. ZAP 2.17.1 sobre la API (:4451): 1 alta (librería JS vulnerable en `swagger-ui-bundle.js`), 3 medias (CORS *, CSP) y 6 bajas. Sobre el Frontend (:3351): 3 medias (CSP, anti-clickjacking, SRI) y 7 bajas. |
| **P95 / Throughput** | P95: latencia bajo la cual queda el 95 % de las peticiones. Throughput: peticiones atendidas por segundo (240–271 req/s en Atlas). |
| **Pentesting** | Prueba de penetración: simulación controlada de ataques reales para comprobar si los controles resisten. |
| **Pirámide de testing** | Modelo que recomienda muchas pruebas rápidas de bajo nivel (unitarias/API) y menos pruebas lentas de alto nivel (E2E). |
| **POM (Page Object Model)** | Patrón que encapsula cada página web en una clase (`LoginPage`, `AtlasAppPage`) para que las pruebas Selenium sean legibles y mantenibles. |
| **Pytest** | Framework de pruebas en Python usado en las suites ET, E2E y de estrés. |
| **Quality Gate / Release Gate** | Compuerta automática con criterios mínimos que una versión debe cumplir para avanzar. El plan define 4 Release Gates: Security, Quality, Resilience y Compliance. |
| **Quality Gate de SonarQube ("Passed")** | Compuerta de aprobación de SonarQube. El gate por defecto (*Sonar way*) evalúa solo el **código nuevo**; en un primer análisis todo el código se considera existente, por eso aparece **Passed** aunque la calificación de seguridad del código total sea E. |
| **Rate limiting** | Límite de peticiones por cliente en un periodo. Mitiga fuerza bruta (RF-1.3) y abuso del módulo público (`express-rate-limit`). |
| **RBAC** | *Role-Based Access Control*: permisos asignados según el rol (administrador, editor). Atlas no lo valida en el backend (ET-10, ET-BUG-06). |
| **Regresión (prueba de)** | Re-ejecución de pruebas tras un cambio para confirmar que lo corregido sigue funcionando y que no se rompió nada existente (ET-04, ET-05, ET-15). |
| **RF / NFR / RB** | Requisito funcional, requisito no funcional (seguridad, rendimiento, usabilidad, disponibilidad, compatibilidad) y regla de negocio del ERS. |
| **RTO / RPO / MTTR** | RTO: tiempo máximo aceptable para recuperar el servicio (Atlas: 7,0 ms tras el pico; objetivo < 30 s). RPO: pérdida de datos máxima tolerable (objetivo 0). MTTR: tiempo medio para reparar un incidente. |
| **Run #1 vs. Run #2 (GitHub Actions)** | En el Run #1 (`17 s`, *Success*, commit `31cfe14`), aunque el título del job ya indicaba `(npm ci + npm audit)`, el workflow inicial de 40 líneas solo ejecutaba `Gitleaks` y `npm ci` en `BACKEND` (el comando `npm audit` aún no corría). En el Run #2 (`30 s`, commit `72d8f5f`) se incorporó `npm audit --audit-level=high` (Backend y Frontend) y los 4 jobs completos, generando 2 *Artifacts* y bloqueando el deploy por *Fail Fast* (`exit code 1`). |
| **SAST** | *Static Application Security Testing*: análisis del código fuente sin ejecutarlo (SonarQube, ESLint, `auditor_et_diff_sast.py`). |
| **SAST propio vs. SonarQube (78 vs. 4)** | El auditor propio aplica reglas específicas de Atlas e incluye calidad y mantenibilidad (78 hallazgos). SonarQube solo cuenta vulnerabilidades que reconoce por patrón (4) y **no detecta** fallas de lógica como el DELETE sin JWT o las contraseñas en texto plano, que encontró el pentest. Por eso se combinan herramientas: defensa en profundidad. |
| **SCA** | *Software Composition Analysis*: análisis de vulnerabilidades en librerías de terceros (`npm audit`). |
| **Security Rating (A–E)** | Calificación de SonarQube según la vulnerabilidad más severa abierta. E significa al menos una de severidad Blocker (en Atlas, la contraseña de PostgreSQL en `db.js:6`). |
| **Selenium WebDriver** | Herramienta que controla un navegador real de forma automatizada para ejecutar pruebas E2E. |
| **Severidad: Crítico / Grave / Moderado** | Clasificación del impacto de un defecto. Crítico: bloquea la salida a producción (pérdida o exposición de datos). Grave: riesgo alto que debe cerrarse antes de producción. Moderado: incumplimiento sin exposición directa. |
| **Shift-Left** | Mover los controles de calidad y seguridad lo más temprano posible en el ciclo (en el *commit* o el *build*), donde corregir cuesta menos. |
| **Smoke test** | Verificación rápida de que los servicios levantaron y responden antes de ejecutar las pruebas completas (ET-01). |
| **SonarQube** | Plataforma de análisis estático con métricas de seguridad, confiabilidad, mantenibilidad, cobertura y duplicación. SonarQube Community 26.12 sobre v2.0: 10.244 líneas, Security E (4 issues, 1 Blocker en `db.js:6`), Reliability C (65), Maintainability A (20), cobertura 0,0 % y duplicación 16,3 %. |
| **Sprint 0** | Iteración correctiva previa a producción propuesta para cerrar los 5 defectos críticos y los 4 graves (prioridades P0 y P1). |
| **SQL Injection (SQLi)** | Inyección de SQL a través de entradas del usuario. Atlas resistió (ET-12) gracias a consultas parametrizadas (`$1`). |
| **SRI (Subresource Integrity)** | Atributo `integrity` que permite al navegador verificar que un script o estilo externo no fue alterado. ZAP lo reportó ausente en el Frontend. |
| **Swagger / OpenAPI** | Especificación y documentación interactiva de la API, publicada en `/docs`. |
| **TLS / HTTPS** | Cifrado de las comunicaciones en tránsito. Obligatorio por NFR-SEG-1; Atlas corre solo sobre HTTP. |
| **Transacción (BEGIN / COMMIT)** | Agrupa varias operaciones de base de datos para que se apliquen todas o ninguna. Su ausencia permitió borrar el contrato aunque fallara el registro de auditoría (ET-BUG-09). |
| **Trazabilidad (matriz de)** | Tabla que vincula cada requisito del ERS con sus casos de prueba y su resultado, desde el requisito hasta el dictamen. |
| **Viewport** | Área visible del navegador. ET-20/21 apuntaron a 375×812 (móvil) y 768×1024 (tablet); Chrome en Windows limitó el ancho efectivo a 512 px. |
| **Vulnerable JS Library** | Alerta de ZAP que indica una librería JavaScript con vulnerabilidades conocidas; en Atlas, `swagger-ui-bundle.js` servido en `/docs`. |
| **WCAG 2.1 AA / Lighthouse** | WCAG: pautas internacionales de accesibilidad web (nivel AA). Lighthouse: auditoría de Chrome; sobre `:3351/login` en móvil dio Performance 93, Accessibility 96, Best Practices 100 y SEO 83 (FCP y LCP 1,4 s, CLS 0). |
| **XSS** | *Cross-Site Scripting*: inyección de JavaScript que se ejecuta en el navegador de otro usuario, por ejemplo con el `.html` subido en ET-09. |
| **Yup** | Librería de validación de esquemas usada en backend (`middleware/validate.js`) y frontend. Responde HTTP 400 con el detalle de cada campo inválido (ET-03). |

### 5.2. Normas, estándares y marco legal

| Término | Definición y relación con el proyecto |
|---|---|
| **Deber de cuidado (Ley 19.628)** | Obligación vigente del responsable de un registro de datos personales de cuidarlos con diligencia y responder por los daños. Es el fundamento legal actual del dictamen. |
| **Derechos ARCO** | Acceso, Rectificación, Cancelación (supresión) y Oposición sobre los datos personales propios. La Ley 21.719 los fortalece y agrega portabilidad y bloqueo. |
| **ISO/IEC 14764** | Norma de mantenimiento de software. Define cuatro tipos: correctivo (corregir defectos), preventivo (evitar fallas futuras), adaptativo (ajustarse a cambios del entorno, incluidas las leyes) y perfectivo (mejorar desempeño y mantenibilidad). |
| **ISO/IEC 25010 (SQuaRE)** | Modelo de calidad del producto de software: adecuación funcional, eficiencia de desempeño, compatibilidad, usabilidad, confiabilidad, seguridad, mantenibilidad y portabilidad. |
| **ISO/IEC 27001:2022** | Norma de sistemas de gestión de seguridad de la información. Controles del Anexo A citados: **A.5.31** requisitos legales y contractuales · **A.8.3** restricción de acceso a la información · **A.8.15** registro de eventos (logging) · **A.8.24** uso de criptografía · **A.8.25** ciclo de vida de desarrollo seguro. |
| **ISO/IEC/IEEE 29119** | Familia de normas internacionales de pruebas de software: procesos, documentación (plan, casos, informes) y técnicas de prueba. |
| **ISTQB** | *International Software Testing Qualifications Board*: organismo que estandariza la terminología y las buenas prácticas de pruebas (por ejemplo, el enfoque basado en riesgo). |
| **Ley N.º 19.628** | Ley chilena sobre protección de la vida privada, vigente hoy. Regula el tratamiento de datos personales y establece el deber de cuidado. |
| **Ley N.º 21.719** | Reforma integral de la protección de datos personales en Chile. Crea la Agencia de Protección de Datos Personales, fortalece los derechos de los titulares, exige medidas de seguridad proporcionales al riesgo y notificación de brechas, y establece un régimen de sanciones. |
| **Ley N.º 21.855** | Publicada en el Diario Oficial el 23-11-2026. Posterga la entrada en vigencia de la Ley 21.719 hasta el 15-10-2027 y amplía el consejo directivo de la Agencia. |
| **OWASP Top 10 (2021)** | Ranking de los riesgos de seguridad web más críticos. Citados: **A01** control de acceso roto · **A02** fallas criptográficas · **A03** inyección · **A05** configuración de seguridad incorrecta · **A06** componentes vulnerables · **A07** fallas de identificación y autenticación · **A08** fallas de integridad de software y datos. |
| **Privacy & Security by Design** | Principio de incorporar la privacidad y la seguridad desde el diseño del sistema, no como un agregado final. |
