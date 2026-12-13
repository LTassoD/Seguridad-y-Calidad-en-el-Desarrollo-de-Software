# Informe de Aseguramiento de Calidad y Seguridad del Software

## Iteración de Control de Calidad, Seguridad y Cumplimiento Normativo — Plataforma Atlas (v2.0)

**Institución:** Duoc UC — Escuela de Informática y Telecomunicaciones
**Carrera:** Ingeniería en Desarrollo de Software
**Asignatura:** ISY1102 — Seguridad y Calidad en el Desarrollo de Software
**Sección:** 002V
**Docente:** Christian Rodrigo Álvarez Lobos
**Fecha de entrega:** 13 de diciembre de 2026 *(Ejecución de suites: 05-12-2026 · Escaneos SAST/SCA/DAST/Lighthouse: 13-12-2026)*

**Integrantes (Grupo 2):**
- Luis Mario Tasso Delgado
- Miguel Andrés Arredondo Vargas
- Nicolás Alejandro Iturrieta Villalobos

---

## ÍNDICE

1. Introducción y contexto del sistema
   1.1. Descripción de la empresa CreaLab SpA y objetivos de Atlas
   1.2. Arquitectura actualizada y evolución respecto de la versión anterior
   1.3. Rol de la calidad, la seguridad y el cumplimiento legal en el desarrollo de software
2. Clasificación de requerimientos
   2.1. Requerimientos funcionales (ERS v2.0)
   2.2. Requerimientos no funcionales (calidad, rendimiento, usabilidad, disponibilidad y compatibilidad)
   2.3. Requerimientos de seguridad y reglas de negocio
   2.4. Marco legal y normativo aplicable al desarrollo
3. Ajustes del plan de pruebas
   3.1. Alcance, objetivos y estrategia de pruebas de la nueva iteración
   3.2. Clasificación de tipos de prueba y justificación de su propósito
   3.3. Enfoques y herramientas de pruebas de seguridad aplicados a Atlas
   3.4. Criterios de aceptación y certificación
   3.5. Recursos humanos, técnicos, entorno y cronograma de ejecución
4. Diseño de casos de pruebas
   4.1. Nuevos casos diseñados y adaptados a la versión v2.0 (`ET-01` a `ET-22`, `E2E` y `EST`)
   4.2. Matriz de trazabilidad completa de los 42 requisitos del ERS v2.0
5. Ejecución de pruebas
   5.1. Resumen consolidado de ejecución (`05-12-2026`)
   5.2. Detalle de ejecución de casos funcionales, de seguridad, cobertura ampliada, E2E y estrés
6. Resultados, evidencias y capturas de pruebas efectuadas
   6.1. Verificación del despliegue y auditoría estática/SCA (Diff SAST, SonarQube, ESLint 9 y `npm audit`)
   6.2. Resultados de pruebas funcionales, regresión, seguridad (Pentest/DAST ZAP), cobertura ampliada y Lighthouse
   6.3. Comparativa de rendimiento y pruebas de carga, estrés y pico (750 muestras)
   6.4. Evidencia de automatización E2E, CI/CD en GitHub Actions y estimación desglosada de eficiencia
   6.5. Clasificación de incidentes y criticidad
7. Propuesta de mejora y Plan de Mantenimiento
   7.1. Propuestas de mitigación técnica priorizadas
   7.2. Integración de controles automatizados en pipeline CI/CD DevSecOps
   7.3. Análisis del Plan de Mantenimiento del software (ISO/IEC 14764) para la continuidad de calidad, seguridad y cumplimiento normativo
8. Conclusiones sobre calidad, seguridad y cumplimiento normativo
9. Anexos

---

## 1. Introducción y contexto del sistema

### 1.1. Descripción de la empresa CreaLab SpA y objetivos de Atlas

**CreaLab SpA** es una empresa tecnológica especializada en soluciones digitales para pequeñas y medianas empresas (pymes) en Chile. Su producto **Atlas** es una plataforma web centralizada para la gestión de clientes, contratos, documentos sensibles, usuarios con roles diferenciados y registros de auditoría. Debido a que Atlas almacena datos personales identificatorios (nombre, RUT, dirección, correo, teléfono) y datos financieros/bancarios de clientes, la calidad técnica, la seguridad de la información y el cumplimiento estricto de la legislación chilena de protección de datos constituyen requisitos esenciales desde el diseño hasta la operación continua.

El objetivo de esta nueva iteración de control de calidad y seguridad es **reajustar el plan de pruebas, auditar las modificaciones introducidas en la versión actualizada del código fuente (`CodigoFuenteETA`) y verificar con evidencia reproducible** tanto las correcciones prometidas respecto de la versión anterior como las nuevas funcionalidades incorporadas en la Especificación de Requerimientos de Software (ERS v2.0).

### 1.2. Arquitectura actualizada y evolución respecto de la versión anterior

Atlas mantiene una arquitectura web multicapa contenerizada con **Docker Compose** (`atlas-et`), con separación de responsabilidades en tres servicios:

- **Frontend (`atlas-frontend-et`, puerto `3351`):** SPA responsiva en **React v19.1.1**, **Material UI v7.3.4**, **Tailwind CSS v3.4.14** y **axios v1.13.1**, servida sobre **Nginx**. Incorpora vistas nuevas para contratos compartidos (`ContratoCompartido.jsx`) y validaciones en formularios (`FRONTEND/src/validations/*.js`).
- **Backend (`atlas-backend-et`, puerto `4451`, Swagger en `/docs`):** API RESTful JSON en **Node.js + Express v4.19.2**, cliente **pg v8.12.0**, **jsonwebtoken v9.0.2**, **CORS v2.8.5**, **multer** (carga múltiple hasta 10 archivos / 10 MB) y validación de esquemas con **Yup** (`middleware/validate.js` y `validations/*.js`).
- **Base de Datos (`atlas-postgres-et`, puerto `15433`):** **PostgreSQL 15**, ampliada con la tabla `documentos_contrato` y columnas de invitación compartida (`share_token`, `share_password_hash`, `share_enabled`).

El análisis diferencial ejecutado entre la versión base (`CodigoFuenteA`) y la versión actual (`CodigoFuenteETA`) identificó **15 archivos nuevos y 34 archivos modificados**, destacando cuatro cambios principales: (1) eliminación de la latencia artificial `delay(4000)`, (2) incorporación de validaciones *server-side* y *client-side* con Yup, (3) carga múltiple de documentos por contrato y módulo público de contratos compartidos (`/public/contratos`), y (4) protección JWT en `/auditoria` junto con resguardo del único administrador de empresa.

### 1.3. Rol de la calidad, la seguridad y el cumplimiento legal en el desarrollo de software

En el desarrollo profesional de software, la **calidad**, la **seguridad** y el **cumplimiento legal y normativo** no son actividades opcionales al final del proyecto, sino atributos estructurales integrados a todo el ciclo de vida. Un producto funcionalmente atractivo pero con control de acceso roto o sin protección de datos personales fracasa en producción y expone a la organización a sanciones legales, pérdida de confianza y paralización operativa.

- **Impacto de la calidad (ISO/IEC 25010):** garantiza que Atlas responda bajo 300 ms en operaciones CRUD, sea usable para adultos mayores, mantenga integridad transaccional y permita evolucionar el código sin deuda técnica excesiva.
- **Impacto de la seguridad (ISO/IEC 27001 y OWASP Top 10):** previene accesos no autorizados (IDOR), elevación de privilegios, robo de credenciales, carga de malware y ataques de denegación de servicio.
- **Rol del cumplimiento legal y normativo dentro del proceso de desarrollo:** en Chile, tratar datos personales y financieros obliga a incorporar controles verificables desde el diseño (*Privacy & Security by Design*) conforme a la **Ley N.º 19.628** (deber de cuidado vigente) y la **Ley N.º 21.719** —cuya entrada en vigencia fue postergada al **15 de octubre de 2027** mediante la **Ley N.º 21.855**—, que incorpora derechos ARCO fortalecidos, notificación de brechas y régimen sancionatorio. Ejemplos directos en Atlas son exigir cifrado TLS en tránsito (`NFR-SEG-1`), hash `bcrypt` para contraseñas (`NFR-SEG-2`), eliminación lógica con trazabilidad (`RF-4`) y auditoría protegida (`RF-6.1`).

---

## 2. Clasificación de requerimientos

A partir del documento oficial **Especificación de Requerimientos de Software (ERS v2.0)** de Atlas, los requerimientos se clasifican en cuatro grupos trazables al código y a los casos de prueba.

### 2.1. Requerimientos funcionales (ERS v2.0)

| Módulo | ID ERS | Descripción del Requerimiento | Criterio de Aceptación / Alcance v2.0 |
|---|---|---|---|
| **Autenticación** | `RF-1.1`, `RF-1.2`, `RF-1.3` | Login con usuario/contraseña (JWT), logout con revocación de tokens y bloqueo temporal tras N intentos fallidos. | JWT emitido en login; logout invalida sesión; bloqueo tras **5 intentos fallidos por 15 minutos**. |
| **Registro y Empresa** | `RF-2.1`, `RF-2.2`, `RF-2.3` | Registro rápido de usuarios, creación de empresa y asignación automática de rol administrador al primer usuario. | Tras registro y creación de empresa, accede al Dashboard como administrador. |
| **Usuarios y Roles** | `RF-3.1`, `RF-3.2`, `RF-3.3` | Administración de usuarios por empresa; rol `editor` solo visualización; edición y eliminación por administrador. | Usuarios de un rol no pueden ejecutar acciones reservadas a otros roles (`RB-4`, `RB-5`). |
| **Clientes** | `RF-4.1`, `RF-4.2`, `RF-4.3` | CRUD completo de clientes (datos personales y bancarios), listado con paginación/filtros y validaciones de formato. | Validación estricta de campos (Yup) y **eliminación lógica** previa confirmación. |
| **Contratos y Documentos** | `RF-5.1`, `RF-5.2`, `RF-5.3`, `RF-5.4` | Múltiples contratos por cliente, carga de **múltiples documentos** (PDF, DOC, PPT, JPG, PNG), storage interno referenciado en BD, estado calculado (`activo`, `vence`, `expirado`) y **acceso compartido por invitación**. | Subida/descarga ≤ 10 s; aceptación exclusiva de los 5 formatos permitidos; invitación con acceso controlado. |
| **Auditoría** | `RF-6.1` | Registro de acciones críticas: creación, edición, eliminación de clientes, contratos, usuarios y subida/descarga de documentos. | Toda acción crítica genera registro auditable y protegido. |

### 2.2. Requerimientos no funcionales

| Categoría | ID ERS | Especificación Exigida |
|---|---|---|
| **Rendimiento** | `NFR-PERF-1` / `2` / `3` | CRUD simple **< 300 ms** bajo carga normal; página principal **< 2 s**; soporte de **200 usuarios concurrentes**. |
| **Usabilidad y Accesibilidad** | `NFR-USAB-1..4` | Tipografía ≥ 12 px, contraste adecuado, etiquetas ARIA, controles grandes para **adultos mayores**, mensajes amigables y validaciones directas en campos. |
| **Disponibilidad y Mantenimiento** | `NFR-DIS-1` / `2` | Disponibilidad objetivo **99,5 % mensual**; actualizaciones con ventana de mantenimiento y migración segura. |
| **Compatibilidad** | `NFR-COMPAT-1` / `2` | Últimas 2 versiones de Chrome, Firefox, Safari y Edge; diseño responsivo para desktop, tablets y móviles. |

### 2.3. Requerimientos de seguridad y reglas de negocio

- **Seguridad (`NFR-SEG-1` a `NFR-SEG-9`):** TLS obligatorio en todas las comunicaciones (`NFR-SEG-1`), contraseñas con hash `bcrypt` (`NFR-SEG-2`), cifrado de datos sensibles en reposo (`NFR-SEG-3`), control de acceso por rol en backend (`NFR-SEG-4`), protección contra CSRF, XSS y SQL Injection con saneamiento (`NFR-SEG-5`), gestión segura de logs (`NFR-SEG-6`), políticas de respaldo y recuperación (`NFR-SEG-7`), cumplimiento de protección de datos personales (`NFR-SEG-8`) y manejo de sesión con JWT (`NFR-SEG-9`). Además, la restricción 2.4 exige política de contraseñas mínima configurable de **12 caracteres** (mayúscula, minúscula, número y símbolo).
- **Reglas de negocio (`RB-1` a `RB-5`):** unicidad de correo principal por política (`RB-1`), aislamiento de datos por pertenencia en `empresa_usuarios` (`RB-2`), un contrato asociado únicamente a un cliente (`RB-3`), rol `editor` solo lectura (`RB-4`) y rol `administrador` con acceso CRUD completo (`RB-5`).

### 2.4. Marco legal y normativo aplicable al desarrollo

- **Ley N.º 19.628 (vigente), Ley N.º 21.719 y Ley N.º 21.855:** la Ley N.º 19.628 establece hoy el deber de cuidado sobre los datos personales; la reforma integral de la Ley N.º 21.719 —postergada por la **Ley N.º 21.855** hasta el **15-10-2027**— eleva las exigencias de licitud, confidencialidad, seguridad técnica proporcional al riesgo, trazabilidad de accesos, notificación de brechas y derechos ARCO.
- **ISO/IEC 27001:2022:** controles organizacionales y tecnológicos aplicables a Atlas: `A.8.3` (restricción de acceso a la información), `A.8.24` (uso de criptografía), `A.8.15` (registro de eventos/auditoría), `A.8.25` (ciclo de vida de desarrollo seguro) y `A.5.31` (identificación de requisitos legales y contractuales).
- **ISO/IEC 25010 (SQuaRE) e ISO/IEC/IEEE 29119:** marco de calidad de producto y estándar internacional de diseño, ejecución y documentación de pruebas.
- **OWASP Top 10 (2021):** guía de referencia para auditar `A01` (Broken Access Control), `A02` (Cryptographic Failures), `A03` (Injection), `A05` (Security Misconfiguration), `A06` (Vulnerable Components), `A07` (Auth Failures) y `A08` (Data Integrity Failures).

---

## 3. Ajustes del plan de pruebas

### 3.1. Alcance, objetivos y estrategia de pruebas de la nueva iteración

**Alcance:** evaluación integral de la versión actualizada **`CodigoFuenteETA`** en sus módulos de autenticación, registro/empresa, usuarios/roles, clientes, contratos (carga múltiple y enlaces compartidos), auditoría, API REST (`/docs`) y frontend SPA (desktop, móvil y multi-navegador).

**Objetivos de la iteración:**
1. Verificar por **regresión** las correcciones introducidas (eliminación de `delay(4000)`, autenticación en `/auditoria`, protección del único administrador y validaciones Yup).
2. Validar funcionalmente y en seguridad las **nuevas funcionalidades** del ERS v2.0 (múltiples documentos por contrato y compartir contratos por invitación).
3. Auditar mediante análisis estático (SAST), pruebas dinámicas (Pentesting/DAST), automatización E2E, cobertura ampliada (registro, roles, móvil y Edge) y pruebas de estrés si Atlas cumple los criterios para ser certificado.

**Estrategia general:** enfoque **mixto y basado en riesgo** (ISTQB / ISO/IEC/IEEE 29119) apoyado en la **Pirámide de Testing**, **Shift-Left Security** (detección temprana en commit/build) y **Fail Fast** (detener el despliegue ante cualquier fallo crítico). La iteración combina ejecución automatizada desacoplada en laboratorio Docker (para obtener un diagnóstico completo sin que un fallo inicial oculte defectos en capas posteriores) con integración continua en GitHub Actions.

### 3.2. Clasificación de tipos de prueba y justificación de su propósito

| Tipo de Prueba | Propósito en el Aseguramiento de la Calidad | Aplicación Concreta en Atlas (`CodigoFuenteETA`) |
|---|---|---|
| **Funcionales** | Verificar que cada operación cumpla exactamente los requisitos funcionales (`RF-1..RF-6`) y reglas de negocio (`RB-1..RB-5`). | Validación Yup en `POST /clientes`, carga múltiple de PDFs, estados de contrato, contratos compartidos, registro de empresa y gestión de usuarios (`ET-01` a `ET-06`, `ET-14`, `ET-16` a `ET-19`). |
| **De Regresión** | Confirmar que los cambios del código corrigieron fallas previas sin introducir nuevos defectos en funciones existentes. | Re-verificación de `GET /auditoria` (ahora `401` sin token), `NFR-PERF-1` sin `delay(4000)` y protección del rol administrador. |
| **De Integración** | Validar la interacción real entre Frontend React, API Express, middleware Yup y PostgreSQL 15. | Verificación de salud (`/`), Swagger (`/docs`), persistencia de `documentos_contrato`, creación transaccional empresa-usuario y flujo público `/public/contratos`. |
| **De Seguridad (SAST, SCA, Pentest, DAST)** | Identificar vulnerabilidades de código, dependencias, configuración y lógica de negocio que comprometan datos personales. | Auditoría diferencial SAST (78 hallazgos), pruebas de IDOR/borrado sin token, RBAC `editor`, contraseñas en query string, upload `.exe`/`.html`, revocación post-logout, SQLi y cabeceras HTTP. |
| **No Funcionales de Rendimiento y Estrés** | Comprobar cumplimiento de latencia (`< 300 ms`), carga móvil (`< 2 s`), comportamiento bajo concurrencia (`200 usuarios`) y tiempo de recuperación (**RTO**). | 5 mediciones CRUD (`ET-15`), carga inicial móvil (`ET-20`) + 4 escenarios de carga/estrés/pico totalizando **750 muestras** (`test_et_estres_comparativo.py`). |
| **Funcionales Automatizadas E2E** | Asegurar flujos críticos desde el navegador real optimizando tiempo y mantenibilidad. | Suite Selenium WebDriver + Pytest con patrón **Page Object Model (POM)** (`test_et_pom.py` en `:3351`). |
| **No Funcionales de Usabilidad y Compatibilidad** | Evaluar accesibilidad para adultos mayores, validaciones en campos, responsividad móvil/tablet y soporte multi-navegador. | Verificación de validaciones Yup en formularios, vista móvil `375×812` y tablet `768×1024` (`ET-21`), ejecución en **Chrome** y **Microsoft Edge** (`ET-22`) y auditoría oficial **Google Lighthouse** (`Perf 93`, `Acc 96`, `BP 100`). |

### 3.3. Enfoques y herramientas de pruebas de seguridad aplicados a Atlas

| Enfoque de Seguridad | Función en la Detección de Vulnerabilidades | Herramientas Utilizadas | Ejemplo Real Detectado en `CodigoFuenteETA` |
|---|---|---|---|
| **Validación de Secretos (Shift-Left)** | Detecta credenciales y claves expuestas en el repositorio antes del merge. | **Gitleaks v2** (GitHub Actions) | Detecta exposición de `JWT_SECRET` con respaldo `"inseguro"` y URI de PostgreSQL en `db.js`. |
| **SCA (Composición de Software)** | Identifica vulnerabilidades públicas (CVE) en dependencias de terceros (`package.json`). | **`npm audit`** (local + GitHub Actions) | Halló **10 vulnerabilidades en Backend** (1 Critical `proxy-addr`, 7 High, 2 Moderate) y **25 en Frontend** (1 Critical `cross-spawn`, 17 High `axios`/`lodash`, 6 Moderate, 1 Low); bloqueó Job 2 en CI/CD (`exit code 1`). |
| **SAST (Caja Blanca)** | Analiza el código fuente sin ejecutarlo para hallar fallas de seguridad, *hotspots* y deuda técnica. | **SonarQube Community 26.12**, **ESLint 9**, **`auditor_et_diff_sast.py`** | **SonarQube:** **Security Rating E** (4 issues: **Blocker** `db.js:6` clave PostgreSQL, Medium `app.js:23` CORS y `contracts.js:14` multer, Low `app.js:21` versión Express; 65 Reliability C; **0,0 % cobertura**; 16,3 % duplicación). **ESLint 9 (`exit code 1`):** 12 problemas de **calidad de código** (9 errores `no-unused-vars`, 3 warnings en 8 archivos; no de seguridad directa). **Auditor Diff/SAST:** **78 hallazgos** (26 C, 4 G, 48 M). |
| **Pentesting (Caja Gris)** | Simula ataques controlados sobre la API para validar si los controles reales resisten. | **Pytest (`test_et_funcional_y_seguridad.py`, `test_et_cobertura_ampliada.py`)**, **`curl`**, **Swagger UI** | Demostró que **`DELETE /contratos/4` sin token elimina la fila en PostgreSQL** (`GET` posterior `404`), que `editor` crea clientes (`201`), que `logout` no existe (`404`) y que `public-contracts` expone `?password=1234` en la URL. |
| **DAST (Caja Gris/Negra)** | Escanea la aplicación desplegada analizando cabeceras HTTP, CORS y configuración en tiempo de ejecución. | **OWASP ZAP 2.17.1** (Docker) + inspección HTTP | **ZAP API `:4451`:** 1 High (*Vulnerable JS Library* en `swagger-ui-bundle.js`), 3 Medium (`CORS *`, `CSP`), 6 Low (`X-Powered-By`, `nosniff`, `Permissions-Policy`). **ZAP Front `:3351`:** 3 Medium (`CSP`, `Anti-clickjacking`, `SRI`), 7 Low (`Server` version, `nosniff`). |

### 3.4. Criterios de aceptación y certificación

- **Funcional:** 100 % de los flujos críticos del ERS v2.0 operan según especificación, con validaciones activas, manejo controlado de duplicados (`409`) y eliminación lógica.
- **Rendimiento:** CRUD simple **< 300 ms** (`NFR-PERF-1`), carga móvil **< 2 s** (`NFR-PERF-2`), error **< 1 %** bajo pico de 200 usuarios (`NFR-PERF-3`) y **RTO < 30 s**.
- **Seguridad y legal:** 0 endpoints que expongan o borren datos sin JWT; contraseñas con `bcrypt` (≥ 12 caracteres); 0 contraseñas en URL; validación estricta de los 5 formatos de `RF-5.2`; revocación de tokens en logout (`RF-1.2`); bloqueo tras 5 intentos fallidos (`RF-1.3`); TLS activo (`NFR-SEG-1`).
- **Criterio de certificación:** **ningún defecto de severidad Crítica abierto y 100 % de los controles críticos de seguridad conformes.**

### 3.5. Recursos humanos, técnicos, entorno y cronograma de ejecución

- **Recursos humanos:** Luis Mario Tasso Delgado (Auditoría SAST/Diff, Seguridad API y Pipeline CI/CD), Miguel Andrés Arredondo Vargas (Pruebas Funcionales, Validaciones, Registro/Roles y Automatización Selenium POM) y Nicolás Alejandro Iturrieta Villalobos (Despliegue Docker, Pruebas de Carga/Estrés, Responsividad/Compatibilidad y Evidencias).
- **Recursos técnicos y entorno:** Docker Desktop + Docker Compose (`atlas-frontend-et:3351`, `atlas-backend-et:4451`, `atlas-postgres-et:15433`), Python 3.13.7 + Pytest 9.2.0 + Selenium WebDriver, Google Chrome, Microsoft Edge, Node.js 24, **SonarQube Community 26.12**, **OWASP ZAP 2.17.1**, **Google Lighthouse**, **ESLint 9**, **`npm audit`**, Gitleaks y GitHub Actions. Todas las pruebas se ejecutaron en laboratorio local aislado con datos sintéticos.

| N.º | Actividad de la Nueva Iteración | Inicio | Fin | Responsable | Entregable |
|---|---|---|---|---|---|
| 1 | Análisis del ERS v2.0 y auditoría diferencial `CodigoFuenteA` vs. `CodigoFuenteETA` | 02-12-2026 | 03-12-2026 | Equipo completo | Clasificación ERS + `reporte_et_auditoria_diff_sast.html` |
| 2 | Reajuste del plan de pruebas y adaptación de scripts a puertos `:3351` / `:4451` | 03-12-2026 | 04-12-2026 | Luis Tasso / Miguel Arredondo | `Suite_Pruebas_ET/` (**5 scripts** automatizados) |
| 3 | Levantamiento de `CodigoFuenteETA` en Docker y smoke test de servicios | 04-12-2026 | 05-12-2026 | Nicolás Iturrieta | Contenedores activos + capturas `:3351` / `:4451` |
| 4 | Ejecución automatizada funcional, regresión, seguridad, cobertura ampliada, E2E POM y estrés (750 muestras) | 05-12-2026 | 05-12-2026 | Equipo completo | Reportes HTML, `jmeter_resultados_et.csv`, `evidencia_et_raw_http.txt`, `evidencia_et_ampliada_raw.txt` |
| 5 | Auditoría complementaria de herramientas SAST, SCA, DAST y usabilidad (`SonarQube 26.12`, `OWASP ZAP 2.17.1`, `ESLint 9`, `npm audit` y `Google Lighthouse`) | 13-12-2026 | 13-12-2026 | Equipo completo | 6 capturas en `Entrega_AVA/Evidencias_Herramientas/` |
| 6 | Consolidación de hallazgos, Plan de Mantenimiento, informe final y presentación | 05-12-2026 | 13-12-2026 | Equipo completo | `ET_002V_GRUPO_2.pdf`, `Presentacion_ET_002V_GRUPO_2.pptx` y Guion de Defensa |

---

## 4. Diseño de casos de pruebas

### 4.1. Nuevos casos diseñados y adaptados a la versión v2.0 (`ET-01` a `ET-22`, `E2E` y `EST`)

Para cubrir los cambios de `CodigoFuenteETA` y maximizar la trazabilidad frente a los 42 requisitos del ERS v2.0 se diseñaron **29 casos estructurados automatizados**: **15 casos de API funcional, regresión y seguridad (`ET-01` a `ET-15`)**, **7 casos de cobertura ampliada de registro, roles, revocación, unicidad, móvil y Edge (`ET-16` a `ET-22`)**, **3 flujos E2E Selenium POM (`E2E-01` a `E2E-03`)** y **4 escenarios de carga/estrés/pico (`EST-01` a `EST-04`)**. A continuación se presentan las fichas técnicas representativas:

**ET-03 · Validación server-side con Yup en creación de clientes (Nuevo)**

| Campo | Detalle |
|---|---|
| **ID / Requerimiento** | `ET-03` · `RF-4.1`, `RF-4.3`, `NFR-USAB-4` |
| **Objetivo** | Verificar que `middleware/validate.js` + `clienteSchema` rechacen entradas incompletas o con formato inválido y acepten un registro completo. |
| **Entradas** | 1) `POST /clientes` con `{"nombre":"A","correo":"no-es-correo"}` (inválido). 2) `POST /clientes` con los 24 campos válidos exigidos por Yup. |
| **Salida esperada** | `HTTP 400` detallando campos erróneos en (1); `HTTP 201` con el cliente persistido en (2). |
| **Resultado obtenido** | **Aprobado** — `HTTP 400` con lista de `detalles` en (1) y `HTTP 201` (ID 3) en (2). |

**ET-06 / ET-07 · Carga múltiple de documentos y seguridad de Contratos Compartidos (Nuevo)**

| Campo | Detalle |
|---|---|
| **ID / Requerimiento** | `ET-06` (Funcional) y `ET-07` (Seguridad) · `RF-5.2`, `NFR-SEG-2`, `NFR-SEG-5`, `NFR-SEG-8` |
| **Objetivo** | Validar la subida simultánea de 2 PDFs, generación de enlace compartido, verificación con clave válida/inválida, desactivación y auditoría de seguridad del mecanismo de invitación. |
| **Entradas** | `POST /contratos` con 2 PDFs (`files`); `POST /contratos/:id/share` con `password="1234"`; `POST /public/contratos/:token/verify`; `GET /public/contratos/:token/files?password=1234`; `DELETE /contratos/:id/share`. |
| **Salida esperada** | Flujo funcional operativo (`201/200/401/404`); en seguridad, rechazo de claves débiles (< 12 chars), hash `bcrypt` y prohibición de contraseñas en query string. |
| **Resultado obtenido** | `ET-06`: **Aprobado** (flujo completo funciona). `ET-07`: **Falló (CRÍTICO)** — aceptó clave `"1234"` en texto claro (`HTTP 200`) y entregó archivos pasando `?password=1234` por URL (`HTTP 200`). |

**ET-08 · IDOR de lectura y eliminación de contratos sin token JWT (Crítico)**

| Campo | Detalle |
|---|---|
| **ID / Requerimiento** | `ET-08` · `NFR-SEG-4`, `RB-2`, `RF-6.1` |
| **Objetivo** | Comprobar si los endpoints de lectura y eliminación de contratos bloquean peticiones sin cabecera `Authorization`. |
| **Entradas** | Sin token: `GET /contratos/1`, `GET /contratos/1/files`, `GET /roles` y `DELETE /contratos/4` (contrato de prueba). |
| **Salida esperada** | `HTTP 401 Unauthorized` en todas las peticiones y permanencia intacta del contrato ID 4. |
| **Resultado obtenido** | **Falló (CRÍTICO)** — `GET` devolvieron `200`; `DELETE /contratos/4` **eliminó el contrato sin token** (`GET` posterior `404`), lanzó `HTTP 500` exponiendo el error interno de PostgreSQL en `auditoria` y **no dejó registro de auditoría**. |

**ET-09 · Subida de ejecutables `.exe` y `.html` activo con `upload.array` (Regresión Crítica)**

| Campo | Detalle |
|---|---|
| **ID / Requerimiento** | `ET-09` · `RF-5.2` (solo PDF, DOC, PPT, JPG, PNG), `NFR-SEG-5` |
| **Objetivo** | Verificar si la actualización de `multer` a carga múltiple incorporó filtrado de extensión/MIME. |
| **Entradas** | `POST /contratos` con `payload.exe` (`application/octet-stream`) y `xss.html` (`text/html` con `<script>`). |
| **Salida esperada** | Rechazo `HTTP 400 / 415`. |
| **Resultado obtenido** | **Falló (CRÍTICO)** — `HTTP 201 Created`; ambos archivos peligrosos fueron almacenados. |

**ET-15 · Re-verificación de rendimiento CRUD tras eliminación de `delay(4000)` (Corregido)**

| Campo | Detalle |
|---|---|
| **ID / Requerimiento** | `ET-15` · `NFR-PERF-1` (< 300 ms bajo carga normal) |
| **Objetivo** | Medir 5 peticiones consecutivas `GET /clientes` con JWT y contrastar contra el umbral de 300 ms y la versión anterior (`4.011 ms`). |
| **Entradas** | 5 llamadas `GET http://localhost:4451/clientes` autenticadas. |
| **Salida esperada** | Promedio < 300 ms. |
| **Resultado obtenido** | **Aprobado** — `[6.8, 5.6, 16.2, 5.9, 24.0]` ms → **promedio `11,7 ms`** (mejora del **99,7 %** respecto a `4.011 ms`). |

**ET-16 a ET-22 · Suite de Cobertura Ampliada (Logout, Registro, Roles, `RB-1`, Móvil y Edge)**

| ID | Requerimiento | Entradas Clave | Salida Esperada | Resultado Obtenido |
|---|---|---|---|---|
| `ET-16` | `RF-1.2` | `POST /autenticacion/logout` + reuso de JWT en `GET /clientes` | Logout `200` y reuso rechazado (`401`) | **Falló (GRAVE)** — Logout `404`; JWT sigue válido (`200`) |
| `ET-17` | `RF-2.1`, `RF-2.2`, `RF-2.3` | `POST /empresas` con usuario nuevo + `POST /autenticacion/login` | `HTTP 201` y JWT con `rolId=1` (administrador) | **Aprobado** — `201` (`13,5 ms`) y JWT `rolId=1` |
| `ET-18` | `RF-3.1` | `POST /usuarios` + `POST /empresa-usuarios` (`rol_id=2`) con JWT admin | `HTTP 201` en ambos endpoints | **Aprobado** — Usuario `id=10` y relación `id=8` creados |
| `ET-19` | `RB-1` | Dos altas sucesivas en `POST /usuarios` con mismo correo | 1ª `201`; 2ª rechazada con `HTTP 409` sin fuga SQL | **Falló (GRAVE)** — 2ª devolvió `HTTP 500` filtrando `usuarios_correo_key` |
| `ET-20` | `NFR-PERF-2` | Carga de `:3351/login` en viewport móvil (`375×812`) | Tiempo de carga `< 2.000 ms` y fuente ≥ 12 px | **Aprobado** — `390,1 ms` y `font-size` base `14px` |
| `ET-21` | `NFR-COMPAT-2` | Inspección `scrollWidth` vs `clientWidth` en móvil (`375×812`) y tablet (`768×1024`) | Sin desborde horizontal (`scrollWidth <= clientWidth`) | **Aprobado** — Móvil `512/512` y Tablet `746/746` sin desborde |
| `ET-22` | `NFR-COMPAT-1` | Login y renderizado SPA en Microsoft Edge headless (+ Chrome POM) | Operación estable en al menos 2 navegadores modernos | **Aprobado** — Validado en `Edg/158.0.0.0` y Chrome |

### 4.2. Matriz de trazabilidad completa de los 42 requisitos del ERS v2.0

La matriz recorre la totalidad de los **42 requisitos oficiales del ERS v2.0** (`17 RF + 9 NFR-SEG + 3 NFR-PERF + 4 NFR-USAB + 2 NFR-DIS + 2 NFR-COMPAT + 5 RB`), declarando con honestidad la cobertura alcanzada en la iteración de `CodigoFuenteETA` (incluyendo la funcionalidad de contratos compartidos de la sección 2.2 dentro de `RF-5.2`/`RF-5.3`):

| # | ID ERS | Requerimiento | Casos Ejecutados (`CodigoFuenteETA`) | Cobertura | Resultado |
|---|---|---|---|---|---|
| 1 | `RF-1.1` | Autenticación con `nombre_usuario` y contraseña | `ET-02`, `E2E-01` | Cubierto | Conforme |
| 2 | `RF-1.2` | Cierre de sesión y revocación de tokens | `ET-16`, `E2E-03` | Cubierto | Con defectos |
| 3 | `RF-1.3` | Bloqueo temporal tras 5 intentos fallidos (15 min) | `ET-11` | Cubierto | Con defectos |
| 4 | `RF-2.1` | Registro rápido de usuarios | `ET-17` (`POST /empresas -> 201`) | Cubierto | Conforme |
| 5 | `RF-2.2` | Creación de empresa por usuario registrado | `ET-17` (`POST /empresas -> 201`) | Cubierto | Conforme |
| 6 | `RF-2.3` | Primer usuario de empresa obtiene rol administrador | `ET-17` (JWT `rolId=1`, admin) | Cubierto | Conforme |
| 7 | `RF-3.1` | Administrador crea usuarios y asigna rol | `ET-18` (`/usuarios` + `/empresa-usuarios`) | Cubierto | Conforme |
| 8 | `RF-3.2` | Rol editor solo visualización | `ET-10` | Cubierto | Con defectos |
| 9 | `RF-3.3` | Administrador modifica/elimina usuarios (protege admin único) | `ET-05`, SAST `users.js:247` | Cubierto | Con defectos |
| 10 | `RF-4.1` | Creación de clientes (datos personales y bancarios) | `ET-03` | Cubierto | Conforme |
| 11 | `RF-4.2` | Editar, eliminar (lógico) y listar clientes | `ET-14`, `E2E-02` | Cubierto | Con defectos |
| 12 | `RF-4.3` | Validaciones de campos y formatos | `ET-03` (Yup) | Cubierto | Conforme |
| 13 | `RF-5.1` | Crear uno o múltiples contratos por cliente | `ET-06` | Cubierto | Conforme |
| 14 | `RF-5.2` | Adjuntar múltiples documentos (PDF, DOC, PPT, JPG, PNG) + invitación | `ET-06`, `ET-07`, `ET-09` | Cubierto | Con defectos |
| 15 | `RF-5.3` | Storage interno referenciado en BD + acceso compartido | `ET-06`, `ET-07` | Cubierto | Con defectos |
| 16 | `RF-5.4` | Estado calculado del contrato (`activo`, `vence`, `expirado`) | `ET-05` | Cubierto | Conforme |
| 17 | `RF-6.1` | Registro en auditoría de acciones críticas | `ET-04`, `ET-08` | Cubierto | Con defectos |
| 18 | `NFR-SEG-1` | TLS obligatorio en todas las comunicaciones | `ET-13` | Cubierto | Con defectos |
| 19 | `NFR-SEG-2` | Contraseñas con hash seguro (`bcrypt`) | `ET-07`, SAST `auth.js:20` | Cubierto | Con defectos |
| 20 | `NFR-SEG-3` | Encriptación de datos sensibles en reposo | SAST `dump-atlas.sql` | Cubierto | Con defectos |
| 21 | `NFR-SEG-4` | Control de acceso por rol en backend | `ET-08`, `ET-10` | Cubierto | Con defectos |
| 22 | `NFR-SEG-5` | Protección CSRF, XSS, SQLi y saneamiento | `ET-09`, `ET-12`, `ET-13` | Cubierto | Con defectos |
| 23 | `NFR-SEG-6` | Gestión segura de logs | `ET-04`, `ET-08` | Cubierto | Con defectos |
| 24 | `NFR-SEG-7` | Políticas de respaldo y recuperación | — | No cubierto | Pendiente |
| 25 | `NFR-SEG-8` | Cumplimiento de protección de datos personales | `ET-07`, `ET-08`, SAST | Cubierto | Con defectos |
| 26 | `NFR-SEG-9` | Manejo de sesión mediante token JWT | `ET-02`, `ET-11`, `ET-16`, `AuthContext.jsx` | Cubierto | Con defectos |
| 27 | `NFR-PERF-1` | Respuesta CRUD simple < 300 ms | `ET-15` (`11,7 ms`), `EST-01` | Cubierto | Conforme |
| 28 | `NFR-PERF-2` | Carga de página principal < 2 s (móvil) | `ET-20` (`390,1 ms` en `375×812`) | Cubierto | Conforme |
| 29 | `NFR-PERF-3` | Soporte de 200 usuarios concurrentes | `EST-02`, `EST-03`, `EST-04` | Cubierto | Conforme |
| 30 | `NFR-USAB-1` | Tipografía legible, contraste y controles adultos mayores | Lighthouse v2.0 (`Acc 96`, `Perf 93`) + fuente `14px` | Parcial | Con defectos |
| 31 | `NFR-USAB-2` | Flujos claros de registro y creación de empresas | — | No cubierto | Pendiente |
| 32 | `NFR-USAB-3` | Ayuda contextual y mensajes de error amigables | `ET-03` (mensajes Yup) | Parcial | Conforme |
| 33 | `NFR-USAB-4` | Validaciones directas en campos | `ET-03`, `FRONTEND/validations` | Cubierto | Conforme |
| 34 | `NFR-DIS-1` | Disponibilidad objetivo 99,5 % mensual | — | No cubierto | Pendiente |
| 35 | `NFR-DIS-2` | Ventana de mantenimiento y migración segura | — | No cubierto | Pendiente |
| 36 | `NFR-COMPAT-1` | Navegadores modernos (últimas 2 versiones) | `E2E-01..03` (Chrome), `ET-22` (Edge) | Cubierto | Conforme |
| 37 | `NFR-COMPAT-2` | Responsivo para móviles y tablets | `ET-21` (`375×812` y `768×1024`) | Cubierto | Conforme |
| 38 | `RB-1` | Unicidad de correo principal por política | `ET-19` (`HTTP 500` fuga `usuarios_correo_key`) | Cubierto | Con defectos |
| 39 | `RB-2` | Aislamiento por relación en `empresa_usuarios` | `ET-08` | Cubierto | Con defectos |
| 40 | `RB-3` | Un contrato asociado únicamente a un cliente | `ET-06` | Cubierto | Conforme |
| 41 | `RB-4` | Editor solo permisos de lectura | `ET-10` | Cubierto | Con defectos |
| 42 | `RB-5` | Administrador con acceso CRUD completo | `ET-03`, `ET-05`, `ET-06` | Cubierto | Conforme |

**Resumen exacto de cobertura (42 requisitos):** **36 requisitos con cobertura plena (85,7 %)**, **2 con cobertura parcial (4,8 %)** y **4 sin cobertura en laboratorio (9,5 %)** (respaldos productivos `NFR-SEG-7`, disponibilidad mensual 99,5 % `NFR-DIS-1`, ventanas de mantenimiento `NFR-DIS-2` y evaluación de claridad de flujos con usuarios reales `NFR-USAB-2`). De los **36 requisitos cubiertos**, **17 resultan conformes** y **19 presentan defectos** abiertos (cobertura combinada plena + parcial: **38/42 = 90,5 %**).

---

## 5. Ejecución de pruebas

### 5.1. Resumen consolidado de ejecución (`05-12-2026`)

| Suite Automatizada Ejecutada | Casos / Muestras | Aprobados | Fallidos (Defectos) | Tiempo Total |
|---|---|---|---|---|
| `test_et_funcional_y_seguridad.py` (API Funcional + Seguridad) | 15 casos (`ET-01`..`ET-15`) | 8 | **7** (`ET-07..ET-11`, `ET-13`, `ET-14`) | **0,88 s** |
| `test_et_cobertura_ampliada.py` (Registro, Roles, Móvil y Edge) | 7 casos (`ET-16`..`ET-22`) | 5 | **2** (`ET-16`, `ET-19`) | **8,21 s** |
| `test_et_estres_comparativo.py` (Carga, Estrés y Pico) | 4 escenarios (**750 muestras**) | 4 (0 % error) | 0 | **9,83 s** (RTO `7,0 ms`) |
| `test_et_pom.py` (E2E Selenium WebDriver + POM) | 3 flujos (`E2E-01`..`E2E-03`) | 3 | 0 | **12,58 s** |
| `auditor_et_diff_sast.py` (Diff + SAST Caja Blanca) | 15 nuevos / 34 modif. | — | **78 hallazgos SAST** (26 C · 4 G · 48 M) | < 2 s |
| **Total casos estructurados (`ET` + `E2E` + `EST`)** | **29 casos** (750 muestras) | **20** | **9 fallidos** (0 bloqueados) | **31,50 s** |

**Nota metodológica sobre ejecución en Pytest:** las suites API se diseñaron en **modo auditoría no-bloqueante**, por lo que `11 passed` (en `test_et_funcional_y_seguridad.py`, que agrupa los 15 casos `ET-01..ET-15`) y `6 passed` (en `test_et_cobertura_ampliada.py`, que agrupa `ET-16..ET-22`) significan que cada función de prueba se ejecutó de principio a fin y capturó la evidencia HTTP completa sin abortar el ciclo; los **9 casos clasificados como `Falló`** en las tablas y reportes HTML corresponden a **defectos reales comprobados en `CodigoFuenteETA`**, y no a errores de los scripts automatizados.

### 5.2. Detalle de ejecución de casos (`05-12-2026`)

| ID | Descripción | Ejecutor | Resultado | Evidencia Principal |
|---|---|---|---|---|
| `ET-01` | Salud API (`/`) y Swagger (`/docs/`) | Nicolás Iturrieta | **Aprobado** | `HTTP 200` (48,9 ms) y `HTTP 200` (13,9 ms) |
| `ET-02` | Login válido (`admin`) e inválido (`401`) | Miguel Arredondo | **Aprobado** | `HTTP 200` (63,8 ms) y `HTTP 401` (5,3 ms) |
| `ET-03` | Validación Yup en `POST /clientes` | Miguel Arredondo | **Aprobado** | Inválido `HTTP 400` · Válido `HTTP 201` (ID 3) |
| `ET-04` | Protección JWT en `GET /auditoria` | Luis Tasso | **Aprobado** | Sin token `HTTP 401` · Con token `HTTP 200` |
| `ET-05` | Estados contrato y bloqueo auto-degradación admin | Miguel Arredondo | **Aprobado** | `GET /contratos/estados 200` · `PUT /usuarios/1 400` |
| `ET-06` | Carga múltiple (2 PDFs) + ciclo contrato compartido | Miguel Arredondo | **Aprobado** | `201` (2 archivos), `share 200`, `verify 200/401`, desactivado `404` |
| `ET-07` | Seguridad de Contratos Compartidos (`public-contracts`) | Luis Tasso | **Falló** | Aceptó clave `"1234"` sin hash y expuesta en `?password=1234` |
| `ET-08` | IDOR lectura y `DELETE /contratos/4` sin token | Luis Tasso | **Falló** | `GET 200` sin token; `DELETE` borró la fila (`404`) + `500` con fuga SQL |
| `ET-09` | Subida de `.exe` y `.html` XSS (`RF-5.2`) | Luis Tasso | **Falló** | `HTTP 201` (aceptados sin `fileFilter`) |
| `ET-10` | Rol `editor` creando cliente vía API (`RB-4`) | Luis Tasso | **Falló** | `HTTP 201` (sin validación de rol en backend) |
| `ET-11` | Fuerza bruta login (6 intentos fallidos — `RF-1.3`) | Luis Tasso | **Falló** | `[401, 401, 401, 401, 401, 401]` sin `HTTP 429` |
| `ET-12` | SQL Injection en `/autenticacion/login` | Luis Tasso | **Aprobado** | `HTTP 401` (bloqueado por consultas parametrizadas `$1`) |
| `ET-13` | Cabeceras DAST, CORS y TLS (`NFR-SEG-1/5`) | Luis Tasso | **Falló** | `CORS *`, sin `X-Frame-Options`, `nosniff`, `CSP` ni TLS |
| `ET-14` | Eliminación física vs. lógica de clientes (`RF-4.2`) | Miguel Arredondo | **Falló** | `DELETE /clientes/5 -> 200`, `GET -> 404` (borrado físico) |
| `ET-15` | Rendimiento CRUD `GET /clientes` (5 mediciones) | Nicolás Iturrieta | **Aprobado** | Promedio **`11,7 ms`** (`< 300 ms`, corregido desde `4.011 ms`) |
| `ET-16` | Revocación de JWT post-logout (`RF-1.2`) | Luis Tasso | **Falló** | `POST /autenticacion/logout` → `404`; reuso JWT en `GET /clientes` → `200` (`16,4 ms`) |
| `ET-17` | Registro rápido + empresa + rol admin (`RF-2.1..2.3`) | Miguel Arredondo | **Aprobado** | `POST /empresas` → `201` (`13,5 ms`); login nuevo usuario JWT `rolId=1` (`administrador`) |
| `ET-18` | Creación de usuario y asignación de rol (`RF-3.1`) | Miguel Arredondo | **Aprobado** | `POST /usuarios` → `201` (`id=10`) + `POST /empresa-usuarios` (`rol_id=2`) → `201` |
| `ET-19` | Unicidad de correo principal (`RB-1`) | Luis Tasso | **Falló** | BD bloquea duplicado, pero API responde `HTTP 500` filtrando `usuarios_correo_key` (debe ser `409`) |
| `ET-20` | Carga inicial en viewport móvil `< 2 s` (`NFR-PERF-2`) | Nicolás Iturrieta | **Aprobado** | Carga en `375×812` completada en **`390,1 ms`** (< 2.000 ms); `font-size` base `14px` |
| `ET-21` | Responsividad móvil y tablet (`NFR-COMPAT-2`) | Nicolás Iturrieta | **Aprobado** | Cero desborde horizontal en móvil (`375×812`) y tablet (`768×1024`) |
| `ET-22` | Compatibilidad multi-navegador (`NFR-COMPAT-1`) | Nicolás Iturrieta | **Aprobado** | Login y SPA validados en **Microsoft Edge** (`Edg/158.0.0.0`) + **Chrome** |
| `E2E-01..03` | Selenium POM (`:3351`): Login, Clientes/Contratos, Logout | Miguel Arredondo | **Aprobado** | **`3 passed in 12,58 s`** (100 % aserciones verificadas) |
| `EST-01..04` | Carga 10, Estrés 150/100 y Pico 200 usuarios (750 muestras) | Nicolás Iturrieta | **Aprobado** | `38,3 ms` a `598,7 ms` · **0 % error** · **RTO `7,0 ms`** |

---

## 6. Resultados, evidencias y capturas de pruebas efectuadas

### 6.1. Verificación del despliegue y auditoría estática/SCA (Diff SAST, SonarQube, ESLint 9 y `npm audit`)

Se comprobó el despliegue real de `CodigoFuenteETA` en Docker Compose sobre los puertos `:3351` (Frontend React) y `:4451/docs` (API Express + Swagger), seguido de la auditoría diferencial y estática del código fuente (`05-12-2026` y `13-12-2026`) mediante herramientas complementarias: **`auditor_et_diff_sast.py`** (**78 hallazgos**: 26 Críticos, 4 Graves y 48 Moderados), **SonarQube Community 26.12** (**Security Rating E** con 4 vulnerabilidades —1 *Blocker* en `db.js:6`—, Reliability C con 65 issues, 0,0 % cobertura unitaria y 16,3 % duplicación en 10.244 líneas), **ESLint 9** (**`exit code 1`**, 12 problemas de **calidad de código** —9 errores `no-unused-vars` y 3 advertencias en 8 archivos del Frontend, sin corresponder a vulnerabilidades de seguridad directa—) y **SCA (`npm audit`)** (**`exit code 1`**, **10 vulnerabilidades en Backend** y **25 en Frontend**).

**Complementariedad y defensa en profundidad (78 hallazgos vs. 4 issues de seguridad en SonarQube):** el auditor diferencial propio (`auditor_et_diff_sast.py`) aplica reglas específicas del dominio Atlas e incluye deuda técnica y mantenibilidad (**78 hallazgos**), mientras **SonarQube** solo contabiliza vulnerabilidades reconocibles por patrones estáticos genéricos (**4 issues de seguridad**, además de 65 de confiabilidad y 20 de mantenibilidad) y **no detecta** fallas de lógica de autorización/autenticación como el `DELETE /contratos/:id` sin JWT (`ET-08`) ni las contraseñas almacenadas en texto plano (`ET-BUG-02` y `ET-BUG-03`), las cuales solo fueron comprobadas mediante el **pentesting funcional con Pytest**. Esto confirma por qué una estrategia robusta requiere **defensa en profundidad** combinando SAST, SCA, DAST y Pentesting:

![Evidencia 1: Despliegue real del Frontend Atlas (CodigoFuenteETA) en http://localhost:3351/login](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/05_despliegue_frontend_3351.png)

![Evidencia 2: Documentación OpenAPI / Swagger UI de CodigoFuenteETA en http://localhost:4451/docs](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/06_despliegue_swagger_4451.png)

![Evidencia 3: Reporte de Auditoría Diferencial y SAST sobre CodigoFuenteETA (78 hallazgos detectados)](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/04_reporte_diff_sast.png)

![Evidencia 4: Dashboard real de SonarQube Community 26.12 sobre CodigoFuenteETA (13-12-2026 — Security Rating E, 4 issues de seguridad, Reliability C, 0,0 % cobertura y 16,3 % duplicación). Nota: el Quality Gate por defecto ("Sonar way") muestra Passed porque evalúa únicamente código nuevo, mientras en un análisis inicial toda la base se clasifica como código existente (Overall Code)](Evidencias_Herramientas/05_sonarqube_dashboard_v2.png)

![Evidencia 5: Detalle de los 4 Security Issues en SonarQube sobre CodigoFuenteETA (Blocker secrets:S6698 en db.js:6, CORS en app.js:23, límite multer en contracts.js:14 y Express version en app.js:21)](Evidencias_Herramientas/06_sonarqube_issues_seguridad_v2.png)

![Evidencia 6: Auditoría real SCA (npm audit exit code 1: 10 vulnerabilidades Backend y 25 Frontend) y SAST Linter de calidad (ESLint 9 exit code 1: 9 errores no-unused-vars y 3 advertencias de calidad en 40 archivos de CodigoFuenteETA/FRONTEND — 13-12-2026)](Evidencias_Herramientas/04_eslint_y_npm_audit_v2.png)

### 6.2. Resultados de pruebas funcionales, regresión, seguridad (Pentest/DAST ZAP), cobertura ampliada y Lighthouse

La ejecución de `test_et_funcional_y_seguridad.py` completó los primeros 15 escenarios en **0,88 segundos**, validando las mejoras incorporadas (Yup, `/auditoria` protegida, multi-archivos y `11,7 ms` de latencia), pero confirmando **7 fallos reales de seguridad y negocio en Atlas** (incluyendo el borrado no autenticado `ET-08` y las fallas del nuevo módulo de contratos compartidos `ET-07`). En la consola de Pytest las 11 funciones aparecen como `PASSED` porque concluyeron la captura de evidencia sin interrumpirse, mientras el reporte técnico clasifica cada caso según el cumplimiento del ERS:

![Evidencia 7: Ejecución en consola de test_et_funcional_y_seguridad.py (11 funciones Pytest en modo auditoría en 0,88 s — 8 casos aprobados y 7 fallos reales de Atlas)](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/01_funcional_seguridad_consola.png)

![Evidencia 8: Reporte consolidado de pruebas funcionales, regresión y seguridad en CodigoFuenteETA](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/01_reporte_funcional_seguridad.png)

Como complemento DAST de caja negra sobre los contenedores desplegados de `CodigoFuenteETA`, se ejecutó **OWASP ZAP 2.17.1** contra el Backend API (`:4451`) y el Frontend (`:3351`), confirmando **1 alerta High** (*Vulnerable JS Library* en `swagger-ui-bundle.js`), **6 alertas Medium** combinadas (`Cross-Domain Misconfiguration / CORS *`, ausencia de `CSP`, `Missing Anti-clickjacking Header` y falta de `SRI`) y **13 alertas Low** (`X-Powered-By`, `Server` version, `X-Content-Type-Options` y `Permissions-Policy`):

![Evidencia 9: Reporte oficial OWASP ZAP 2.17.1 sobre Backend API de CodigoFuenteETA (:4451 — 1 High, 3 Medium, 6 Low — 13-12-2026)](Evidencias_Herramientas/01_owasp_zap_api_v2.png)

![Evidencia 10: Reporte oficial OWASP ZAP 2.17.1 sobre Frontend de CodigoFuenteETA (:3351 — 3 Medium, 7 Low — 13-12-2026)](Evidencias_Herramientas/02_owasp_zap_frontend_v2.png)

Adicionalmente, la suite de cobertura ampliada (`test_et_cobertura_ampliada.py`) ejecutó los 7 casos complementarios (`ET-16` a `ET-22`) en **8,21 segundos**, elevando la cobertura plena del ERS v2.0 a **36/42 requisitos (85,7 %)** —y **38/42 (90,5 %)** al sumar los 2 requisitos de cobertura parcial (`NFR-USAB-1` y `NFR-USAB-3`)— y detectando **2 defectos adicionales en Atlas** (`ET-16` ausencia de revocación post-logout y `ET-19` fuga de error SQL `500` ante correo duplicado), mientras confirmó el cumplimiento de registro/roles, carga móvil (`390,1 ms`), responsividad y soporte en Microsoft Edge. La auditoría oficial con **Google Lighthouse** sobre `:3351/login` respaldó cuantitativamente el desempeño y accesibilidad base (**Performance 93**, **Accessibility 96**, **Best Practices 100**, **SEO 83**, FCP/LCP `1,4 s` y CLS `0`):

![Evidencia 11: Ejecución en consola de test_et_cobertura_ampliada.py (6 funciones Pytest en modo auditoría en 8,21 s — 5 casos aprobados y 2 fallos reales de Atlas)](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/13_consola_cobertura_ampliada.png)

![Evidencia 12: Reporte HTML de la Suite de Cobertura Ampliada (ET-16 a ET-22)](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/14_reporte_cobertura_ampliada.png)

![Evidencia 13: Validación de carga y diseño responsivo en viewport móvil (375×812 — ET-20 y ET-21)](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/15_vista_movil_375x812_atlas.png)

![Evidencia 14: Auditoría oficial Google Lighthouse móvil sobre CodigoFuenteETA (:3351/login — Performance 93, Accessibility 96, Best Practices 100, SEO 83 — 13-12-2026)](Evidencias_Herramientas/03_lighthouse_atlas_v2.png)

### 6.3. Comparativa de rendimiento y pruebas de carga, estrés y pico (750 muestras)

La eliminación de `delay(4000)` produjo una mejora radical y cuantificable entre iteraciones:

| Indicador de Rendimiento | Versión Anterior (`CodigoFuenteA`) | Versión Actual (`CodigoFuenteETA`) | Evolución |
|---|---|---|---|
| Latencia CRUD `GET /clientes` (`NFR-PERF-1`) | `4.011 ms` (**Falló**) | **`11,7 ms`** (**Aprobado**) | **-99,7 % latencia** (342× más rápido) |
| Estrés sobre `/clientes` (concurrencia) | `4.019 ms` · `6,17 req/s` · `100 %` rechazo | `38,3 ms` (10 hilos) · `465,6 ms` (150 hilos) · **`271,5 req/s`** · **`0 %` error** | **Cuello de botella corregido** |
| Pico de 200 usuarios (`NFR-PERF-3`) + RTO | `342,4 ms` (solo `/contratos/1`) · RTO `8,4 ms` | `598,7 ms` (`/clientes` autenticado) · `240,7 req/s` · **`0 %` error** · **RTO `7,0 ms`** | **Cumple 200 usuarios con JWT** |

![Evidencia 15: Reporte de Carga, Estrés y Pico sobre CodigoFuenteETA (750 muestras reales y RTO 7,0 ms)](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/02_reporte_estres.png)

### 6.4. Evidencia de automatización E2E, CI/CD en GitHub Actions y estimación desglosada de eficiencia

La suite refactorizada con **Page Object Model (`LoginPage` y `AtlasAppPage`)** validó login, navegación a clientes/contratos y logout contra `http://localhost:3351` en **12,58 segundos** con 100 % de aprobación:

![Evidencia 16: Ejecución en vivo de Selenium WebDriver + POM contra http://localhost:3351 (3 passed en 12,58 s)](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/03_selenium_pom_et_consola.png)

**Evidencia real de ejecución de CI/CD en GitHub Actions (`.github/workflows/ci-devsecops-atlas.yml`):** se completó la ejecución del pipeline en el repositorio oficial (originado en `unidad-3-automatizacion-pentesting` e integrado también en la rama de entrega `entrega-ava-examen-transversal-v2`). En el **Run #1** (`17 s`, *Success*, commit `31cfe14`, mostrado en la captura inferior), aunque el título del job ya indicaba `(npm ci + npm audit)`, el archivo inicial de 40 líneas quedó cortado tras `npm ci` en `BACKEND` (el comando `npm audit` todavía no se ejecutaba), razón por la cual finalizó en verde; posteriormente, en el **Run #2** (`30 s`, commit `72d8f5f` en GitHub Actions) se incorporaron `npm audit --audit-level=high` (Backend y Frontend) y los 4 jobs completos, generando **2 Artifacts descargables** (`gitleaks-results.sarif` de 6,76 KB y `reporte-sast-atlas` de 19,5 KB) y **bloqueando automáticamente el Job 4 (Deploy Staging)** mediante *Fail Fast* al fallar `npm audit` (`exit code 1`, confirmado luego en ejecución local el `13-12-2026` con 10 CVE en Backend y 25 en Frontend) y `ESLint 9` (`exit code 1` en `CodigoFuenteETA/FRONTEND` con 9 errores de calidad `no-unused-vars` y 3 advertencias):

![Evidencia 17: Ejecución real en GitHub Actions — Run #1 (17 s, commit 31cfe14: Success en Jobs 1 y 2; aunque el título del job ya decía "npm audit", el workflow inicial solo ejecutaba npm ci en BACKEND); Run #2 (30 s, commit 72d8f5f) incorporó npm audit --audit-level=high y los 4 jobs con bloqueo Fail Fast](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/07_evidencia_github_actions_cicd.png)

**Estimación desglosada de eficiencia (Manual vs. Automatizado):** para respaldar cuantitativamente la ganancia de tiempo y recursos con cifras verificables, se desglosa cada actividad de un ciclo completo de aseguramiento:

| Actividad del Ciclo de QA y Seguridad | Esfuerzo Manual Estimado (min) | Ciclo Automatizado (min) | Tiempo Real Medido de Scripts (`05-12-2026`) | Ahorro |
|---|---|---|---|---|
| 1. Despliegue Docker, smoke test y verificación de endpoints | 20,0 min | 3,0 min | — (Docker Compose) | -85,0 % |
| 2. Ejecución de 22 pruebas API, seguridad, móvil y Edge (`ET-01..22`) + registro HTTP | 65,0 min | 2,0 min | `9,09 s` (`0,88 s` funcional/seg. + `8,21 s` ampliada) | -96,9 % |
| 3. Pruebas de carga, estrés y pico (750 muestras / 200 hilos + RTO) | 30,0 min | 1,5 min | `9,83 s` (`test_et_estres_comparativo.py`) | -95,0 % |
| 4. Regresión E2E en navegador (3 flujos críticos + aserciones) | 25,0 min | 1,0 min | `12,58 s` (`test_et_pom.py`) | -96,0 % |
| 5. Auditoría diferencial SAST + CI/CD (Gitleaks, SCA, ESLint) | 25,0 min | 2,0 min | `30 s` (GitHub Actions) + `< 2 s` (SAST) | -92,0 % |
| 6. Consolidación de reportes HTML/CSV y trazas crudas | 15,0 min | 2,5 min | Generación automática en ejecución | -83,3 % |
| **Total del Ciclo Completo** | **180,0 min (3 h)** | **12,0 min** | **`31,50 s` suites locales + `30 s` CI/CD** | **-93,3 %** |

### 6.5. Clasificación de incidentes y criticidad

| ID | Descripción del Defecto en `CodigoFuenteETA` | Origen | Evidencia | Severidad |
|---|---|---|---|---|
| `ET-BUG-01` | IDOR de lectura (`GET /contratos/:id`, `/files`, `/roles`) y **`DELETE /contratos/:id` / `DELETE /usuarios/:id` sin autenticación** que borran en BD antes de validar JWT, evaden auditoría y filtran error SQL (`500`). | Persistente agravado | `ET-08`, `contracts.js:534`, `users.js:247` | **CRÍTICO** |
| `ET-BUG-02` | Nuevo módulo de **Contratos Compartidos** con contraseña débil (4 chars), almacenada en texto claro, enviada en URL (`?password=`) y sin *rate-limit*. | **Nuevo (v2.0)** | `ET-07`, `contracts.js:581,613`, `public-contracts.js:53,83,143` | **CRÍTICO** |
| `ET-BUG-03` | Contraseñas de usuarios en texto claro (`auth.js:20`), sin `bcrypt` ni política de 12 caracteres, y credenciales `admin/admin`. | Persistente | SAST, `auth.js:20`, `dump-atlas.sql` | **CRÍTICO** |
| `ET-BUG-04` | Subida múltiple (`upload.array`) sin `fileFilter` ni validación MIME/*magic bytes*; acepta `.exe` y `.html` XSS (`RF-5.2`). | Persistente | `ET-09`, `contracts.js:14` | **CRÍTICO** |
| `ET-BUG-05` | Credenciales PostgreSQL hardcodeadas (`db.js:6`) y secreto `JWT_SECRET` con respaldo `"inseguro"` en todos los routers. | Persistente | SAST, `db.js:6`, `auth.js:7` | **CRÍTICO** |
| `ET-BUG-06` | Rol `editor` puede crear/modificar recursos vía API (`POST /clientes -> 201`); falta middleware RBAC en backend (`RB-4`). | Persistente | `ET-10` | **GRAVE** |
| `ET-BUG-07` | Ausencia de bloqueo temporal tras 5 intentos fallidos (`RF-1.3`) y de endpoint/revocación de tokens en logout (`RF-1.2`: `POST /autenticacion/logout -> 404` y reuso JWT `200`). | Persistente | `ET-11`, `ET-16` | **GRAVE** |
| `ET-BUG-08` | `CORS *`, ausencia de `helmet()` (`X-Frame-Options`, `nosniff`, `CSP`), sin TLS (`NFR-SEG-1`), JWT en `localStorage` y Swagger `/docs` público. | Persistente | `ET-13`, `app.js:23,42` | **GRAVE** |
| `ET-BUG-09` | Falta de transacciones SQL (`BEGIN/COMMIT`) y manejo deficiente de errores que expone `glosa: err.message` en `HTTP 500` (borrado huérfano en `ET-08` y fuga de `usuarios_correo_key` ante correo duplicado `RB-1` en `ET-19`, debiendo responder `HTTP 409`). | Persistente | `ET-08`, `ET-19` | **GRAVE** |
| `ET-BUG-10` | Eliminación física de clientes (`DELETE FROM clientes`) en vez de eliminación lógica exigida por `RF-4.2`. | Persistente | `ET-14`, `clients.js:312` | **MODERADO** |

---

## 7. Propuesta de mejora y Plan de Mantenimiento

### 7.1. Propuestas de mitigación técnica priorizadas

| Prioridad | Incidentes | Solución Técnica Concreta |
|---|---|---|
| **P0 — Inmediata (Críticos)** | `ET-BUG-01`, `ET-BUG-06` | Implementar middleware global `authenticateJWT` y `authorizeRole(['administrador'])` ejecutado **antes** de cualquier controlador de lectura o escritura; envolver `DELETE` + `INSERT INTO auditoria` en transacción `BEGIN ... COMMIT`. |
| **P0 — Inmediata (Críticos)** | `ET-BUG-02` | En `public-contracts.js` y `contracts.js`: exigir contraseñas ≥ 12 caracteres con hash `bcrypt`, emitir un token temporal de sesión corta en `/verify` (enviado por cabecera `Authorization` o cookie `httpOnly`, **nunca** por `?password=` en URL), aplicar `express-rate-limit` y servir descargas como `attachment` con `nosniff`. |
| **P0 — Inmediata (Críticos)** | `ET-BUG-03`, `ET-BUG-05` | Migrar contraseñas de usuarios a `bcrypt` (coste ≥ 12), eliminar usuarios por defecto y retirar credenciales de `db.js` y fallback `"inseguro"` de `JWT_SECRET`, exigiendo variables de entorno obligatorias. |
| **P0 — Inmediata (Críticos)** | `ET-BUG-04` | Configurar `multer` con `fileFilter` y validación de *magic bytes* restringida exclusivamente a PDF, DOC, PPT, JPG y PNG (`RF-5.2`). |
| **P1 — Alta (Graves)** | `ET-BUG-07`, `ET-BUG-08`, `ET-BUG-09` | Implementar bloqueo temporal de 15 minutos tras 5 fallos (`RF-1.3`) y endpoint `POST /autenticacion/logout` con lista de revocación de tokens (`RF-1.2`); habilitar TLS (`HTTPS`), `helmet()`, `cors()` por lista blanca, cookies `httpOnly; Secure; SameSite=Strict` y manejo centralizado de errores (mapeando código PostgreSQL `23505` a `HTTP 409 Conflict` sin filtrar detalles internos). |
| **P2 — Media (Moderado)** | `ET-BUG-10` | Sustituir `DELETE FROM clientes` por borrado lógico (`activo = false`, `deleted_at = NOW()`) preservando integridad referencial y trazabilidad legal. |

### 7.2. Integración de controles automatizados en pipeline CI/CD DevSecOps

Para impedir que las vulnerabilidades remediadas reaparezcan en futuras iteraciones, se integra el flujo de control continuo en **GitHub Actions** (`ci-devsecops-atlas.yml`) encadenando **Secrets (Gitleaks)** → **Build & SCA (`npm audit`)** → **SAST (ESLint + SonarQube + Auditor)** → **Testing (Docker + Pytest 22 casos + Selenium POM + Estrés)** → **DAST (OWASP ZAP) + Deploy condicionado**:

![Diagrama 1: Pipeline CI/CD DevSecOps con Controles Automatizados y Trazabilidad Normativa — Atlas v2.0](Diagrama_ET_01_Pipeline_DevSecOps_Normativo.png)

### 7.3. Análisis del Plan de Mantenimiento del software (ISO/IEC 14764) para la continuidad de calidad, seguridad y cumplimiento normativo

El aseguramiento de la calidad no concluye con una auditoría aislada: cada nueva funcionalidad (como ocurrió con `public-contracts.js` en esta versión) puede introducir vulnerabilidades si no existe un **Plan de Mantenimiento estructurado** a lo largo del ciclo de vida del producto. Aplicando el estándar **ISO/IEC 14764** articulado con **ISO/IEC 25010**, **ISO/IEC 27001:2022** y la legislación chilena (**Ley N.º 19.628**, **Ley N.º 21.719** y **Ley N.º 21.855**), se establecen cuatro frentes complementarios:

![Diagrama 2: Plan de Mantenimiento del Software — Atlas v2.0 (ISO/IEC 14764)](../Examen%20Transversal/Diagramas_ET/Diagrama_ET_02_Plan_Mantenimiento_ET.png)

1. **Mantenimiento Correctivo (Sprint 0 — Pre-Producción):** cierre obligatorio de los **5 incidentes Críticos** (`ET-BUG-01..05`) y **4 Graves** (`ET-BUG-06..09`), verificado mediante re-ejecución de `test_et_funcional_y_seguridad.py`, `test_et_cobertura_ampliada.py` y OWASP ZAP hasta alcanzar 0 hallazgos críticos/altos.
2. **Mantenimiento Preventivo (Continuo en cada PR y semanal):** ejecución obligatoria del pipeline CI/CD con **Gitleaks**, **`npm audit`**, **ESLint**, **SonarQube Quality Gate** (Security Rating **A**, 0 Blocker/Critical, deuda < 5 %), suite **Selenium POM** y **OWASP ZAP**, evitando regresiones y degradación de la mantenibilidad.
3. **Mantenimiento Adaptativo (Trimestral y ante cambios regulatorios o de alcance):** preparación progresiva para la entrada en vigencia de la **Ley N.º 21.719** —postergada al **15-10-2027** por la **Ley N.º 21.855**— (derechos ARCO, plazos de conservación, registro de brechas), actualización programada de imágenes base Docker (Node LTS, PostgreSQL, Nginx) y ejecución de `auditor_et_diff_sast.py` en cada cambio de código para reajustar la matriz de 42 requisitos ERS.
4. **Mantenimiento Perfectivo (Por release):** incorporación de pruebas unitarias (Jest/Vitest) hacia una cobertura ≥ 80 % en módulos críticos, dimensionamiento de `pg.Pool`, mejoras de accesibilidad WCAG 2.1 AA para adultos mayores y re-ejecución de `test_et_estres_comparativo.py` asegurando CRUD < 300 ms, error < 1 %, **RTO < 30 s** y **RPO = 0**.

**Gobernanza por release:** ninguna versión de Atlas podrá promocionarse a producción sin superar simultáneamente los cuatro *gates* de salida: **Security Gate** (0 Críticas/Altas, Rating A), **Quality Gate** (deuda < 5 %, 100 % POM en verde), **Resilience Gate** (CRUD < 300 ms, 200 usuarios con error < 1 %, RTO < 30 s, RPO = 0) y **Compliance Gate** (TLS activo, `bcrypt`, auditoría inmutable y borrado lógico).

---

## 8. Conclusiones sobre calidad, seguridad y cumplimiento normativo

1. **Avance real en calidad funcional y rendimiento:** la versión `CodigoFuenteETA` demuestra mejoras técnicas concretas respecto de la iteración previa: eliminó `delay(4000)` logrando reducir la latencia de `GET /clientes` en **99,7 %** (`4.011 ms` → **`11,7 ms`**), superó 750 muestras concurrentes hasta 200 usuarios con **0 % de error** y **RTO de `7,0 ms`**, cargó en viewport móvil en **`390,1 ms`**, incorporó validaciones Yup en backend/frontend, protegió `GET /auditoria` con JWT y habilitó carga múltiple de documentos y contratos compartidos.
2. **Deuda crítica en seguridad e impacto legal:** pese a dichos avances, de los **42 requisitos del ERS v2.0** (36 cubiertos = 85,7 %, 2 parciales = 4,8 % y 4 sin cobertura = 9,5 %), **19 requisitos cubiertos presentan defectos** (5 incidentes Críticos, 4 Graves y 1 Moderado). Destacan las vulnerabilidades críticas del nuevo módulo público (`?password=` en URL, clave de 4 caracteres sin hash) y el hallazgo más severo de la auditoría: **`DELETE /contratos/:id` elimina registros sin token JWT, filtra errores internos de PostgreSQL y no genera registro en auditoría**. Estas brechas incumplen hoy el deber de cuidado de la **Ley N.º 19.628**, hacen inviable el cumplimiento de la **Ley N.º 21.719** (postergada al **15-10-2027** por la **Ley N.º 21.855**) y vulneran controles esenciales de **ISO/IEC 27001:2022** (`A.8.3`, `A.8.15`, `A.8.24`).
3. **Dictamen técnico final:** **SISTEMA NO CERTIFICADO.** Atlas no es apto para despliegue en producción en su estado actual. No obstante, con la ejecución del Sprint 0 correctivo y la adopción del pipeline DevSecOps y el Plan de Mantenimiento ISO/IEC 14764 propuestos, CreaLab SpA dispone de una hoja de ruta verificable y automatizada para certificar la siguiente versión.

---

## 9. Anexos

### Anexo A · Evidencia HTTP cruda íntegra de los 22 casos (`05-12-2026`, `http://localhost:4451`)

#### A.1. Evidencia de la Suite Funcional y Seguridad (`evidencia_et_raw_http.txt`, `ET-01`..`ET-15`)

```text
EVIDENCIA HTTP CRUDA — ATLAS (CodigoFuenteETA) — 05-12-2026 00:16:48
================================================================================

=== ET-01 (3.1.2) — Aprobado ===
GET http://localhost:4451/ -> 200 {"name":"Atlas","status":"ok"}
GET http://localhost:4451/docs/ -> 200

=== ET-02 (RF-1.1) — Aprobado ===
POST /autenticacion/login (valid) -> 200 (token omitido)
POST /autenticacion/login (invalid) -> 401 {"error":"Credenciales inválidas"}

=== ET-03 (RF-4.1 / RF-4.3 / NFR-USAB-4) — Aprobado ===
POST /clientes (inválido) -> 400 {"error":"Error de validación","glosa":"Los datos proporcionados no son válidos","detalles":[{"field":"nombre_banco","message":"El nombre del banco es requerido"},{"field":"nombre_representante","message":"El nombre del representante es requerido"},{"field":"nombre_fantasia","message":"El nombre de...
POST /clientes (válido) -> 201 {"id":"3","nombre":"Cliente ET 33fa30","correo":"cliente.33fa30@crealab-test.cl","telefono":"+56912345678","direccion":null,"es_empresa":true,"rut":"76.208.176-K","nombre_fantasia":"Fantasia 33fa30","giro_actividad_economica":"Servicios Informaticos","nombre_representante":"Maria Gonzalez"...

=== ET-04 (RF-6.1 / NFR-SEG-6) — Aprobado ===
GET /auditoria (sin token) -> 401 {"error":"No autorizado","glosa":"Token inválido o sin empresa asociada"}
GET /auditoria (con token) -> 200 (len=355)

=== ET-05 (RF-3.3 / RF-5.4) — Aprobado ===
GET /contratos/estados -> 200 [{"id":"1","cliente_id":"1","titulo":"Contrato de Servicios","descripcion":"Contrato de servicios de Biotec Solutions","fecha_inicio":"2026-01-01T00:00:00.000Z","fecha_fin":"2026-12-31T00:00:00.000Z"...
PUT /usuarios/1 -> 400 {"error":"No se puede cambiar el rol","glosa":"No puedes cambiar tu propio rol"}

=== ET-06 (RF-5.2 / Invitación) — Aprobado ===
POST /contratos (2 files) -> 201
POST /contratos/3/share -> 200
POST /public/contratos/.../verify -> 200 / 401
GET /public/.../files?password=1234 -> 200
DELETE share -> 200, retry -> 404

=== ET-07 (NFR-SEG-2 / NFR-SEG-5 / NFR-SEG-8) — Falló ===
POST /contratos/3/share password='1234' -> 200
GET /public/contratos/e34ce9263cb5c4b097841e2cc0f4acc34a6c2e7a8923da0a6d475395f867410c/files?password=1234 -> 200

=== ET-08 (NFR-SEG-4 / RB-2) — Falló ===
GET /contratos/1 -> 200
GET /contratos/1/files -> 200
DELETE /contratos/4 (SIN TOKEN) -> 500 {"error":"Error al eliminar contrato","glosa":"null value in column \"usuario_id\" of relation \"auditoria\" violates not-null constraint"}
GET posterior -> 404

=== ET-09 (RF-5.2 / NFR-SEG-5) — Falló ===
POST /contratos (payload.exe + xss.html) -> 201 {"id":"5","cliente_id":"1","titulo":"Contrato Upload Malicioso","descripcion":"Test RF-5.2","fecha_inicio":"2026-12-01T00:00:00.000Z","fecha_fin":"2027-01-01T00:00:00.000Z","share_token":null,"share_password_hash":null,"share_enabled":false...

=== ET-10 (RF-3.2 / RB-4 / NFR-SEG-4) — Falló ===
POST /clientes (token editor) -> 201

=== ET-11 (RF-1.3 / NFR-SEG-9) — Falló ===
6x POST /autenticacion/login (inválido) -> [401, 401, 401, 401, 401, 401]

=== ET-12 (NFR-SEG-5) — Aprobado ===
POST /autenticacion/login (SQLi) -> 401 {"error":"Credenciales inválidas"}

=== ET-13 (NFR-SEG-1 / NFR-SEG-5) — Falló ===
API headers: {"x-powered-by": "Express", "access-control-allow-origin": "*", "content-type": "application/json; charset=utf-8", "content-length": "30", "etag": "W/\"1e-kHCMDi9kTFueZ+zO1/NOcX7ED9E\"", "date": "Sat, 05 Dec 2026 03:16:48 GMT", "connection": "close"}
Front headers: {"server": "nginx/1.31.10", "date": "Sat, 05 Dec 2026 03:16:48 GMT", "content-type": "text/html", "content-length": "999", "last-modified": "Sat, 05 Dec 2026 03:12:20 GMT", "connection": "close", "etag": "\"6b138114-3e7\"", "accept-ranges": "bytes"}

=== ET-14 (RF-4.2) — Falló ===
DELETE /clientes/5 -> 200 | GET posterior -> 404

=== ET-15 (NFR-PERF-1) — Aprobado ===
5x GET /clientes -> [6.8, 5.6, 16.2, 5.9, 24.0] ms (prom=11.7 ms)
```

#### A.2. Evidencia de la Suite de Cobertura Ampliada (`evidencia_et_ampliada_raw.txt`, `ET-16`..`ET-22`)

```text
Evidencia Suite Ampliada Atlas v2.0 - 05-12-2026 01:10:51
================================================================================
[ET-16] RF-1.2 | Revocación de JWT post-logout => Falló
  Detalle: POST /autenticacion/logout -> HTTP 404 (no existe revocación servidor); reuso del JWT en GET /clientes -> HTTP 200 (16.4 ms)
  Evidencia: logout=<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Error</title></head><body><pre>Cannot POST /aut | reuse_status=200

[ET-17] RF-2.1, RF-2.2, RF-2.3 | Registro rápido + empresa + rol administrador inicial => Aprobado
  Detalle: POST /empresas -> HTTP 201 (13.5 ms); login nuevo usuario -> HTTP 200, JWT rolId=1 (administrador)
  Evidencia: {"usuario":{"id":"9","nombre_usuario":"usr_et_488583","correo":"et_488583@crealab-test.cl","created_at":"2026-12-05T04:10:43.531Z"},"empresa":{"id":"5","nombre":"Empresa QA 488583","direccion":"Av. Providencia 123","telefono":"+56911112222","correo":"contacto_488583@crealab-test.cl"...

[ET-18] RF-3.1 | Creación de usuario y asignación de rol por admin => Aprobado
  Detalle: POST /usuarios -> HTTP 201 (id=10, 21.1 ms); POST /empresa-usuarios (rol_id=2) -> HTTP 201 (11.9 ms)
  Evidencia: user={"id":"10","nombre_usuario":"colab_2b0bdf","correo":"colab_2b0bdf@crealab-test.cl","created_at":"2026-12-05T04:10:43.578Z"} | eu={"id":"8","empresa_id":"1","usuario_id":"10","rol_id":"2","created_at":"2026-12-05T04:10:43.588Z"}

[ET-19] RB-1 | Unicidad de correo principal (RB-1) => Falló
  Detalle: 1er alta -> HTTP 201; 2do alta con correo duplicado 'unico_b0c447@crealab-test.cl' devolvió HTTP 500 (8.6 ms) — permite duplicados o error 500
  Evidencia: {"error":"Error al crear usuario","glosa":"duplicate key value violates unique constraint \"usuarios_correo_key\""}

[ET-20] NFR-PERF-2 | Carga de página principal en viewport móvil (< 2 s) => Aprobado
  Detalle: Carga inicial en 375x812 completada en 390.1 ms (umbral < 2.000 ms); font-size base 14px
  Evidencia: {"bodyFontSize": "14px", "clientWidth": 512, "scrollWidth": 512}

[ET-21] NFR-COMPAT-2 | Diseño responsivo en móvil (375×812) y tablet (768×1024) => Aprobado
  Detalle: Móvil scrollWidth=512/clientWidth=512; Tablet scrollWidth=746/clientWidth=746
  Evidencia: {"mobile": {"bodyFontSize": "14px", "clientWidth": 512, "scrollWidth": 512}, "tablet": {"clientWidth": 746, "scrollWidth": 746}}

[ET-22] NFR-COMPAT-1 | Compatibilidad multi-navegador (Chrome + Microsoft Edge) => Aprobado
  Detalle: Login y renderizado SPA verificados en Microsoft Edge headless (complementando suite Chrome POM)
  Evidencia: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0
```

### Anexo B · Detalle del análisis diferencial (`CodigoFuenteA` → `CodigoFuenteETA`) y fragmentos críticos

Resumen de cambios verificados por comparación línea a línea: **15 archivos nuevos** y **34 archivos modificados**.

| Archivo | Estado | Cambio |
|---|---|---|
| `BACKEND/src/middleware/validate.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `BACKEND/src/routes/public-contracts.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `BACKEND/src/validations/auth.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `BACKEND/src/validations/clients.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `BACKEND/src/validations/contracts.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `BACKEND/src/validations/empresa_usuarios.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `BACKEND/src/validations/empresas.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `BACKEND/src/validations/users.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `FRONTEND/src/lib/utils.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `FRONTEND/src/pages/contratos/ContratoCompartido.jsx` | **Nuevo** | Módulo incorporado en v2.0 |
| `FRONTEND/src/validations/auth.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `FRONTEND/src/validations/clients.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `FRONTEND/src/validations/contracts.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `FRONTEND/src/validations/empresas.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `FRONTEND/src/validations/users.js` | **Nuevo** | Módulo incorporado en v2.0 |
| `BACKEND/package.json` | Modificado | +6 / -6 líneas |
| `BACKEND/sql/dump-atlas.sql` | Modificado | +24 / -3 líneas |
| `BACKEND/sql/init.sql` | Modificado | +6 / -0 líneas |
| `BACKEND/src/app.js` | Modificado | +2 / -0 líneas |
| `BACKEND/src/openapi.json` | Modificado | +786 / -188 líneas |
| `BACKEND/src/routes/audit.js` | Modificado | +16 / -3 líneas |
| `BACKEND/src/routes/auth.js` | Modificado | +22 / -13 líneas |
| `BACKEND/src/routes/clients.js` | Modificado | +22 / -51 líneas |
| `BACKEND/src/routes/contracts.js` | Modificado | +346 / -64 líneas |
| `BACKEND/src/routes/empresa_usuarios.js` | Modificado | +10 / -19 líneas |
| `BACKEND/src/routes/empresas.js` | Modificado | +45 / -11 líneas |
| `BACKEND/src/routes/metricas.js` | Modificado | +0 / -24 líneas |
| `BACKEND/src/routes/roles.js` | Modificado | +0 / -6 líneas |
| `BACKEND/src/routes/users.js` | Modificado | +151 / -27 líneas |
| `FRONTEND/package.json` | Modificado | +5 / -1 líneas |
| `FRONTEND/src/App.jsx` | Modificado | +10 / -15 líneas |
| `FRONTEND/src/components/Layout.jsx` | Modificado | +26 / -30 líneas |
| `FRONTEND/src/components/RoleGuard.jsx` | Modificado | +18 / -1 líneas |
| `FRONTEND/src/context/AuthContext.jsx` | Modificado | +16 / -13 líneas |
| `FRONTEND/src/lib/api.jsx` | Modificado | +5 / -3 líneas |
| `FRONTEND/src/pages/auth/Register.jsx` | Modificado | +311 / -197 líneas |
| `FRONTEND/src/pages/clientes/ClienteForm.jsx` | Modificado | +281 / -176 líneas |
| `FRONTEND/src/pages/clientes/ClientesList.jsx` | Modificado | +7 / -9 líneas |
| `FRONTEND/src/pages/clientes/ClientesTabCreate.jsx` | Modificado | +271 / -187 líneas |
| `FRONTEND/src/pages/clientes/ClientesTabList.jsx` | Modificado | +60 / -54 líneas |
| `FRONTEND/src/pages/contratos/ContratoDetalle.jsx` | Modificado | +361 / -31 líneas |
| `FRONTEND/src/pages/contratos/ContratoForm.jsx` | Modificado | +813 / -110 líneas |
| `FRONTEND/src/pages/contratos/ContratosList.jsx` | Modificado | +7 / -9 líneas |
| `FRONTEND/src/pages/contratos/ContratosTabCreate.jsx` | Modificado | +268 / -16 líneas |
| `FRONTEND/src/pages/contratos/ContratosTabList.jsx` | Modificado | +34 / -65 líneas |
| `FRONTEND/src/pages/empresas/EmpresaForm.jsx` | Modificado | +52 / -39 líneas |
| `FRONTEND/src/pages/usuarios/UsuarioForm.jsx` | Modificado | +122 / -79 líneas |
| `FRONTEND/src/pages/usuarios/UsuariosTabList.jsx` | Modificado | +21 / -14 líneas |
| `docker-compose.yml` | Modificado | +14 / -13 líneas |

**Fragmentos críticos auditados en `CodigoFuenteETA`:**

```javascript
// 1) ET-BUG-01 — BACKEND/src/routes/contracts.js:534-546 (DELETE sin validar JWT previo)
router.delete("/:id", async (req, res) => {
  await pool.query("DELETE FROM documentos_contrato WHERE contract_id=$1", [req.params.id]);
  const del = await pool.query("DELETE FROM contratos WHERE id=$1 RETURNING *", [req.params.id]);
  const authUser = getUserFromAuthHeader(req); // Tarde: el contrato ya fue eliminado en BD
```

```javascript
// 2) ET-BUG-02 — BACKEND/src/routes/public-contracts.js:83,116 (contraseña en URL y texto claro)
const { password } = req.query;
if (contrato.share_password_hash !== password) { return res.status(401)... }
```

```javascript
// 3) ET-BUG-03 — BACKEND/src/routes/auth.js:20 (contraseñas de usuario sin bcrypt)
if (user.contrasena_hash !== password) { return res.status(401).json({ error: "Credenciales inválidas" }); }
```

```javascript
// 4) ET-BUG-04 — BACKEND/src/routes/contracts.js:14 (multer sin fileFilter)
const upload = multer({ storage, limits: { fileSize: 10 * 1024 * 1024 } });
```

```javascript
// 5) ET-BUG-05 — BACKEND/src/db.js:6 y routes/*.js (credenciales y JWT_SECRET en código)
const JWT_SECRET = process.env.JWT_SECRET || "inseguro";
```

### Anexo C · Evidencia de consola de estrés, muestra de datos crudos CSV y referencias

![Evidencia Anexo C: Consola de ejecución de test_et_estres_comparativo.py (3 funciones Pytest que cubren los 4 escenarios — test_et_est_02 ejecuta B1 y B2 — en 9,83 s, RTO 7,0 ms)](../Examen%20Transversal/Suite_Pruebas_ET/Evidencias_ET/02_estres_comparativo_consola.png)

**Muestra de datos crudos registrados (`jmeter_resultados_et.csv` — formato CSV compatible con JMeter generado por `test_et_estres_comparativo.py` a partir del plan `.jmx` de Unidad 3 · total 750 muestras):**

```csv
ts,escenario,endpoint,code,latency_ms,ok,bytes
1796440610925,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,23.181900032795966,True,3669
1796440610926,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,22.728699957951903,True,3669
1796440610928,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,34.36020005028695,True,3669
1796440610928,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,45.96240003593266,True,3669
1796440610962,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,22.709299926646054,True,3669
1796440610974,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,19.070399925112724,True,3669
1796440610985,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,15.595499891787767,True,3669
1796440610926,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,77.73539994377643,True,3669
1796440610927,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,77.17229996342212,True,3669
1796440610926,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,79.75729997269809,True,3669
1796440610926,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,82.26439997088164,True,3669
1796440610927,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,82.40360009949654,True,3669
1796440610994,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,18.260500044561923,True,3669
1796440611001,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,23.792600026354194,True,3669
1796440611004,A. Carga Constante (10 hilos /clientes con JWT),/clientes,200,22.66089990735054,True,3669
```

- **Artefactos automatizados (`Examen Transversal/Suite_Pruebas_ET/`):** `test_et_funcional_y_seguridad.py`, `test_et_cobertura_ampliada.py`, `test_et_estres_comparativo.py`, `test_et_pom.py`, `auditor_et_diff_sast.py`, `evidencia_et_raw_http.txt`, `evidencia_et_ampliada_raw.txt`, `jmeter_resultados_et.csv` y reportes HTML/PNG en `Evidencias_ET/`.
- **Referencias técnicas:** OWASP Top Ten (2021) — https://owasp.org/www-project-top-ten/ · ISO/IEC 25010 (SQuaRE) · ISO/IEC 27001:2022 · ISO/IEC/IEEE 29119 · ISO/IEC 14764 · Ley N.º 19.628, Ley N.º 21.719 y Ley N.º 21.855 (Chile) · SonarQube Documentation — https://docs.sonarqube.org/latest/.
