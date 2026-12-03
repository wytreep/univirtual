# Graph Report - univirtual  (2026-12-03)

## Corpus Check
- 123 files · ~119,416 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 35 file(s) not represented in the graph (top: .puml 23, (none) 9, .css 2)
- WARNING: 35 of 171 files seen (20%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1258 nodes · 2231 edges · 102 communities (34 shown, 68 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 168 edges (avg confidence: 0.84)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0b2dd892`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Librería FPDF
- Periodo académico dinámico
- Resumen ejecutivo del avance
- Modelo entidad-relación
- Videollamadas Jitsi
- Casos de uso del sistema
- Stub de FPDF
- Pruebas y aceptación
- Esquema de base de datos
- Login y autenticación
- Configuración del sistema
- Arquitectura lógica
- API del profesor
- API del directivo
- Ruta crítica y sprints
- Generador XLSX
- API de usuarios
- Modelo estudiante
- Asserts de contrato JSON
- ADRs de arquitectura
- Modelo calificación
- Tests contrato API
- Tests API de calificación
- Tests E2E de calificación
- Sprint 1 fundamentos
- Esquema legado
- Generador XLSX Python
- Controlador de pruebas
- Tests login Selenium
- Acta y cronograma
- Dashboard directivo React
- API admin de usuarios
- Helpers de autenticación
- Tests panel estudiante
- API videollamadas
- Tests panel directivo
- Tests panel profesor
- Tests dashboards API
- Login y CRUD usuarios
- Aula virtual del profesor
- Correcciones UV-16 y Jitsi
- Modelo base
- Dependencias Selenium
- test_uv16_uv18.py
- Tests de reportes
- Modelo actividad
- Snapshots de dashboards
- Tests panel admin
- API comunicados
- admin/dashboard.php
- Tablas del modelo
- Modelo entrega
- Modelo material
- Tests videollamadas
- Reporte de notas API
- API materias
- API reportes
- Documento de arquitectura
- Dashboard estudiante UV-10
- Estudiante
- Tests contrato JSON
- Tests CRUD profesor API
- Tests CRUD profesor E2E
- PRD y roles
- Repositorio y backend base
- Modelo asistencia
- Modelo foro
- Modelo mensaje
- Modelo profesor
- Tests E2E API
- Migraciones de base de datos — UNI-VIRTUAL
- PRD, SRS y C4
- Layout React y API
- Plantilla de configuración
- Configuración y helpers DB
- UV-19 y UV-31 directivo
- Script setup Git
- Driver Selenium
- Tabla entregas
- TestContratoJSON
- 000_create_schema_migrations.sql
- 005_tabla_pruebas.sql

## God Nodes (most connected - your core abstractions)
1. `FPDF` - 88 edges
2. `FPDF` - 29 edges
3. `DirectivoController` - 28 edges
4. `ProfesorController` - 24 edges
5. `Controller` - 20 edges
6. `Model` - 20 edges
7. `XlsxWriter` - 19 edges
8. `get_json()` - 18 edges
9. `get_json()` - 18 edges
10. `SRS UNI-VIRTUAL (IEEE 830)` - 18 edges

## Surprising Connections (you probably didn't know these)
- `Conteo unificado de 21 tablas (19 base + 2 UV-19)` --references--> `README del proyecto UNI-VIRTUAL`  [AMBIGUOUS]
  avance-historias/05-entrega/checklist-entrega.md → docs/README.md
- `Arquitectura MVC de tres capas con Singleton PDO` --conceptually_related_to--> `MVC (Modelo–Vista–Controlador)`  [INFERRED]
  README.md → avance-historias/06-anexos/glosario.md
- `Patrón Singleton (db())` --conceptually_related_to--> `Arquitectura MVC de tres capas con Singleton PDO`  [INFERRED]
  avance-historias/06-anexos/glosario.md → README.md
- `Patrón Template Method (includes/View.php)` --conceptually_related_to--> `Arquitectura MVC de tres capas con Singleton PDO`  [INFERRED]
  avance-historias/06-anexos/glosario.md → README.md
- `Bloque de arquitectura (React CDN → API PHP → PDO → MySQL → uploads/)` --conceptually_related_to--> `Arquitectura MVC de tres capas con Singleton PDO`  [INFERRED]
  avance-historias/06-anexos/guion-edwin.md → README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Autenticación y control de acceso por rol** — avance_historias_03_historias_uv_08_login_historia, avance_historias_03_historias_uv_08_login_jerarquia_roles, avance_historias_03_historias_uv_09_crud_usuarios_historia, avance_historias_03_historias_uv_29_backend_controller [EXTRACTED 1.00]
- **Avance anticipado del Sprint 3** — avance_historias_01_gestion_cronograma_sprint3, avance_historias_01_gestion_matriz_historias_uv16, avance_historias_01_gestion_matriz_historias_uv18, avance_historias_01_gestion_matriz_historias_uv19, avance_historias_01_gestion_matriz_historias_uv31 [EXTRACTED 1.00]
- **Cadena plan → casos → resultados → reporte de tests** — avance_historias_04_pruebas_plan_pruebas, avance_historias_04_pruebas_casos_aceptacion, avance_historias_04_pruebas_resultados, docs_reporte_tests_scrum124 [EXTRACTED 1.00]
- **Los cinco fallos corregidos de la demo** — avance_historias_06_anexos_correcciones_demo_zona_horaria, avance_historias_06_anexos_correcciones_demo_creada_en, avance_historias_06_anexos_correcciones_demo_roomname_duplicado, avance_historias_06_anexos_correcciones_demo_archivoentrega_urlarchivo, avance_historias_06_anexos_correcciones_demo_columnas_inexistentes [EXTRACTED 1.00]
- **Notificaciones emitidas por eventos académicos** — avance_historias_03_historias_uv_18_notificaciones_notificar, avance_historias_03_historias_uv_12_inscripciones_historia, avance_historias_03_historias_uv_13_notas_historia, avance_historias_03_historias_uv_16_videollamadas_historia, avance_historias_03_historias_uv_19_mensajes_directivo_historia [EXTRACTED 1.00]
- **Paquete de entrega del avance (checklist, ejecutable, demo, riesgos)** — avance_historias_05_entrega_checklist_entrega, avance_historias_05_entrega_ejecutable, avance_historias_05_entrega_guion_demo, avance_historias_05_entrega_riesgos_y_deuda [EXTRACTED 1.00]
- **Documentacion de producto del avance (PRD, SRS, arquitectura, ADRs, modelo, manual)** — avance_historias_02_producto_prd, avance_historias_02_producto_srs_ieee830, avance_historias_02_producto_arquitectura, avance_historias_02_producto_adrs, avance_historias_02_producto_modelo_datos, avance_historias_02_producto_manual_instalacion [INFERRED 0.85]
- **Documentación técnica, arquitectura y base de datos** — avance_historias_03_historias_uv_25_documentacion_prd, avance_historias_03_historias_uv_25_documentacion_srs, avance_historias_03_historias_uv_26_arquitectura_adr, avance_historias_03_historias_uv_27_repositorio_historia, avance_historias_03_historias_uv_28_base_datos_esquema_v8 [INFERRED 0.85]
- **Estado consolidado de las 17 historias** — avance_historias_00_resumen_ejecutivo_avance_17_hu, avance_historias_readme_17_hu, avance_historias_06_anexos_guion_james_tabla_estados [INFERRED 0.85]
- **Gobernanza documental de la entrega de avance** — avance_historias_01_gestion_equipo, avance_historias_01_gestion_acta_entrega_avance, avance_historias_01_gestion_matriz_historias, avance_historias_01_gestion_cronograma [INFERRED 0.85]
- **Gobernanza de proceso: Jira, Git workflow y README** — docs_jira_board, docs_git_workflow, docs_readme [INFERRED 0.85]
- **Reparto de la exposición entre los seis integrantes** — avance_historias_06_anexos_guion_diagramas_reparto_exposicion, avance_historias_06_anexos_guion_james_apertura_alcance, avance_historias_06_anexos_guion_edwin_bloque_arquitectura, avance_historias_06_anexos_guion_edwin_bloque_calificacion [INFERRED 0.85]

## Communities (102 total, 68 thin omitted)

### Community 1 - "Periodo académico dinámico"
Cohesion: 0.06
Nodes (24): periodoAcademico(), periodoAnio(), periodoEtiqueta(), periodoFin(), periodoInicio(), periodoNesimoLunes(), periodoSemanaActual(), periodoSemanasTotales() (+16 more)

### Community 2 - "Resumen ejecutivo del avance"
Cohesion: 0.06
Nodes (51): Resumen ejecutivo del avance (corte 31 oct 2026), Avance de 17 historias: 13 vencidas + 4 del Sprint 3, Hallazgos H-01 a H-06 del avance, Decisión recomendada: entregar con salvedades documentadas, Correcciones aplicadas después de la demo, Fallo 4: archivoEntrega frente a urlArchivo, Fallo 5: columnas inexistentes en materiales y grabaciones, Fallo 2: columna creada_en en lugar de creado_en (+43 more)

### Community 3 - "Modelo entidad-relación"
Cohesion: 0.07
Nodes (50): Modelo entidad-relación - UNI-VIRTUAL (MySQL 8, 3FN), Tabla asistencias, Tabla calificaciones, Tabla entregas, Tabla estudiantes, Tabla grabaciones, Tabla inscripciones, Tabla materias (+42 more)

### Community 4 - "Videollamadas Jitsi"
Cohesion: 0.10
Nodes (31): Diagrama de secuencia: creación y acceso a una videollamada, Estudiante (actor que se une a la videollamada), Fase Acceso (pasos 9-18: dashboard, próximas videollamadas, registro de asistencia, apertura de enlace Jitsi), Fase Creación (pasos 1-8: POST /api/videollamadas, sala Jitsi, INSERT videollamadas, notificaciones), Jitsi Meet (meet.jit.si) - sala de videollamada externa, MySQL 8 (tablas videollamadas, notificaciones, asistencias), NotificacionModel (notificarInscritos, notificaciones por inscrito), Profesor (actor que crea la videollamada) (+23 more)

### Community 5 - "Casos de uso del sistema"
Cohesion: 0.16
Nodes (30): Diagrama de casos de uso - UNI-VIRTUAL, Acceso y perfil (paquete de casos de uso), Administración (paquete de casos de uso), Administrador (actor), Calificar entrega y retroalimentar (caso de uso), Comunicación y reportes (paquete de casos de uso), Configurar perfil (caso de uso), Consultar notas (caso de uso) (+22 more)

### Community 7 - "Pruebas y aceptación"
Cohesion: 0.10
Nodes (28): Casos de aceptación CP-01 a CP-34, Contrato JSON {status, mensaje, data}, CP-13 Dashboard del profesor (observación abierta), CP-31/31a/31b Comunicado del directivo (UV-19), Periodo académico dinámico (includes/periodo.php), Plan de pruebas UNI-VIRTUAL (sprints 1 y 2), Estrategia de pruebas en cuatro niveles (caja negra), Resultados de pruebas (corte 31 oct 2026) (+20 more)

### Community 8 - "Esquema de base de datos"
Cohesion: 0.10
Nodes (29): actividades, asistencia, aulas_virtuales, carreras, configuracion, directivos, entregas, estudiantes (+21 more)

### Community 9 - "Login y autenticación"
Cohesion: 0.10
Nodes (27): Diagrama de secuencia - Inicio de sesión con redirección por rol, ApiClient, Auth (sesión), AuthController, MySQL 8 (base de datos), React LoginPage, Usuario (actor), UsuarioModel (+19 more)

### Community 10 - "Configuración del sistema"
Cohesion: 0.10
Nodes (4): ConfiguracionController, Controller, NotificacionesController, StatsController

### Community 11 - "Arquitectura lógica"
Cohesion: 0.16
Nodes (26): Arquitectura lógica - UNI-VIRTUAL (SPA React + API JSON en PHP), Almacenamiento de archivos entregables y grabaciones .mp4, Cliente API (fetch + manejo de sesión), Controllers (Auth, Usuario, Materia, Inscripción, Entrega, Calificación, Videollamada, Notificación, Reporte), Generador de reportes (FPDF), Jitsi Meet (meet.jit.si) - enlace externo en nueva pestaña, Middleware de seguridad (sesión, CSRF, roles), Models (PDO) - sentencias preparadas (+18 more)

### Community 14 - "Ruta crítica y sprints"
Cohesion: 0.18
Nodes (18): Sprint 2 - Nucleo academico, UV-11 Dashboard del Profesor, UV-12 Inscripcion de estudiantes a materias, UV-13 Registro y actualizacion de notas, UV-28 Modelo ER y script SQL 3FN, UV-32 Plan de pruebas y casos de aceptacion, UV-9 CRUD de usuarios por Admin, Modelo de datos UNI-VIRTUAL (21 tablas) (+10 more)

### Community 19 - "ADRs de arquitectura"
Cohesion: 0.13
Nodes (3): Registro de decisiones de arquitectura (ADRs), Manual de instalacion y ejecucion local, Datos semilla (4 facultades, 13 carreras, 9 usuarios)

### Community 24 - "Sprint 1 fundamentos"
Cohesion: 0.16
Nodes (14): Sprint 1 - Fundamentos, UV-10 Dashboard del Estudiante, UV-25 PRD y SRS IEEE 830, UV-26 Arquitectura y ADRs, UV-27 Repositorio, ramas y entorno XAMPP, UV-29 Backend base (autoload, PDO, Controller, API JSON), UV-30 Layout React y consumo de API, UV-8 Login con redireccion por rol (+6 more)

### Community 25 - "Esquema legado"
Cohesion: 0.31
Nodes (14): actividades, asistencia, aulas_virtuales, entregas, estudiantes, foros, inscripciones, materiales (+6 more)

### Community 26 - "Generador XLSX Python"
Cohesion: 0.21
Nodes (4): apply_header(), build_border(), gen_asistencia(), gen_notas()

### Community 29 - "Acta y cronograma"
Cohesion: 0.24
Nodes (10): Acta de entrega de avance AV-2026-10-31, Cronograma y dependencias de sprints 1 a 4, Sprint 3 - Clases y comunicacion, Sprint 4 - Reportes y cierre, Equipo UNI-VIRTUAL (6 integrantes), Matriz de historias de usuario, UV-16 Videollamada por materia (Jitsi), UV-18 Notificaciones internas por evento academico (+2 more)

### Community 30 - "Dashboard directivo React"
Cohesion: 0.37
Nodes (12): API(), ChartCanvas(), Configuracion(), Estudiantes(), fmtNota(), fmtPct(), MateriasFacultad(), MensajesDirectivo() (+4 more)

### Community 32 - "Helpers de autenticación"
Cohesion: 0.29
Nodes (7): contarNotifs(), estaLogueado(), nivelRol(), requireLogin(), requireNivel(), rolActual(), tieneNivel()

### Community 35 - "Tests panel directivo"
Cohesion: 0.22
Nodes (11): Hash dummy anti-enumeración, UV-08 Login con redirección por rol, Jerarquía de roles ROL_NIVEL, Contrato unificado codigo con compatibilidad codigoEst/codigoProf, Creación de usuario transaccional con validación previa, UV-09 CRUD de usuarios por Admin, Soft delete de usuarios, Clase base Controller con contrato JSON (+3 more)

### Community 39 - "Aula virtual del profesor"
Cohesion: 0.27
Nodes (10): Aula virtual del profesor, UV-11 Dashboard del Profesor, Validación de propiedad de la materia, UV-12 Inscripción de estudiantes a materias, Restricción UNIQUE(idEstudiante, idMateria), Validación de créditos mínimos y tope de 20 créditos, UV-13 Registro y actualización de notas, Normalización de nota al rango 0–5 (+2 more)

### Community 40 - "Correcciones UV-16 y Jitsi"
Cohesion: 0.22
Nodes (10): Corrección urlArchivo en entregas, UV-16 Crear y lanzar videollamada por materia, Integración Jitsi Meet por materia, Permisos de videollamada por profesor dueño, Ventana de disponibilidad y estado calculado, Tablas comunicados y comunicado_destinatarios, Catálogo de ADRs, Esquema v8 (config/database_v8.sql) (+2 more)

### Community 44 - "test_uv16_uv18.py"
Cohesion: 0.09
Nodes (9): _enviar(), pytest_runtest_makereport(), get_json(), get_raw(), login_session(), notificaciones_de(), post_raw(), TestUV16Videollamadas (+1 more)

### Community 51 - "admin/dashboard.php"
Cohesion: 0.28
Nodes (14): Alert(), api, ChartCanvas(), Configuracion(), Dashboard(), exportCSV(), Inscripciones(), Materias() (+6 more)

### Community 52 - "Tablas del modelo"
Cohesion: 0.25
Nodes (7): Tablas comunicados y comunicado_destinatarios (UV-19), Tabla estudiantes, Tabla inscripciones (matricula y notas), Tabla materias, Tabla notificaciones, Tabla profesores, Tabla usuarios

### Community 59 - "Documento de arquitectura"
Cohesion: 0.29
Nodes (5): Documento de arquitectura UNI-VIRTUAL, Composite con mensajes.idPadre, Front Controller ligero en api/v1/*.php, MVC en tres capas + API JSON, Singleton db() (PDO)

### Community 60 - "Dashboard estudiante UV-10"
Cohesion: 0.29
Nodes (7): Endpoint dashboard del estudiante, UV-10 Dashboard del Estudiante, Identidad del estudiante resuelta por sesión, Indicadores académicos del estudiante, Cálculo de promedio y estado por materia, Polling de 30 segundos de notificaciones, Reportes consolidados por carrera, materia y profesor

### Community 65 - "PRD y roles"
Cohesion: 0.33
Nodes (5): PRD UNI-VIRTUAL, Rol Administrador (nivel 4), Rol Directivo (nivel 3), Rol Estudiante (nivel 1), Rol Profesor (nivel 2)

### Community 66 - "Repositorio y backend base"
Cohesion: 0.33
Nodes (6): Entorno XAMPP unificado, Flujo de ramas main/develop con feature branches, UV-27 Repositorio, ramas y entorno XAMPP, UV-29 Estructura base del backend, Model con CRUD genérico, Conexión PDO Singleton db()

### Community 72 - "Migraciones de base de datos — UNI-VIRTUAL"
Cohesion: 0.29
Nodes (6): Compatibilidad, Instalación limpia, Migraciones de base de datos — UNI-VIRTUAL, Orden de aplicación, Regla para nuevas migraciones, Verificar qué se aplicó

### Community 73 - "PRD, SRS y C4"
Cohesion: 0.50
Nodes (5): UV-25 PRD y SRS del proyecto, PRD del producto UNI-VIRTUAL, SRS estilo IEEE 830, Vistas C4 de la arquitectura, UV-26 Documento de arquitectura y ADRs

### Community 74 - "Layout React y API"
Cohesion: 0.40
Nodes (5): UV-30 Layout base React y consumo de API, React 18 UMD por CDN sin build step, URL de API codificada /univirtual/api/v1, includes/View.php con Template Method, Periodo académico dinámico (includes/periodo.php)

### Community 75 - "Plantilla de configuración"
Cohesion: 0.60
Nodes (3): db(), estudiantesDeMateria(), notificar()

### Community 76 - "Configuración y helpers DB"
Cohesion: 0.60
Nodes (3): db(), estudiantesDeMateria(), notificar()

### Community 77 - "UV-19 y UV-31 directivo"
Cohesion: 0.67
Nodes (4): Aislamiento por facultad de los comunicados, UV-19 Mensajes del Directivo, UV-31 Dashboard del Directivo, Segmentación por facultad del directivo

## Ambiguous Edges - Review These
- `Tabla calificaciones` → `Tabla notificaciones`  [AMBIGUOUS]
  avance-historias/06-anexos/diagramas/Figura_04_modelo_er.png · relation: references
- `Conteo unificado de 21 tablas (19 base + 2 UV-19)` → `README del proyecto UNI-VIRTUAL`  [AMBIGUOUS]
  avance-historias/05-entrega/checklist-entrega.md · relation: references

## Knowledge Gaps
- **62 isolated node(s):** `Datos semilla (4 facultades, 13 carreras, 9 usuarios)`, `Fallo 5: columnas inexistentes en materiales y grabaciones`, `Fallo 2: columna creada_en en lugar de creado_en`, `Verificación en proyecto original y copia ejecutable`, `ADR (Architecture Decision Record)` (+57 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 392 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **68 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `periodoAcademico()` connect `Periodo académico dinámico` to `Modelo estudiante`, `Configuración del sistema`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **What connects `Datos semilla (4 facultades, 13 carreras, 9 usuarios)`, `Fallo 5: columnas inexistentes en materiales y grabaciones`, `Fallo 2: columna creada_en en lugar de creado_en` to the rest of the system?**
  _62 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Librería FPDF` be split into smaller, more focused modules?**
  _Cohesion score 0.05669050051072523 - nodes in this community are weakly interconnected._
- **Why does `Controller` connect `Configuración del sistema` to `API videollamadas`, `API del profesor`, `API del directivo`, `API de usuarios`, `API comunicados`, `API materias`, `API reportes`, `Controlador de pruebas`, `API admin de usuarios`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `Periodo académico dinámico` be split into smaller, more focused modules?**
  _Cohesion score 0.06458635703918723 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Tabla calificaciones` and `Tabla notificaciones`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._
- **What is the exact relationship between `Conteo unificado de 21 tablas (19 base + 2 UV-19)` and `README del proyecto UNI-VIRTUAL`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._