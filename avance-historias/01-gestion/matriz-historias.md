# 01 — Matriz de historias de usuario

**Corte:** 31 de octubre de 2026  
**Alcance:** historias de usuario vencidas (sprints 1 y 2) y próximas a vencer (Sprint 3, inicia el 2 nov)  
**Fuente de verdad del alcance:** tablero Backlog de UNI-VIRTUAL (capturas del 29 oct 2026)

---

## 1. Matriz general

| ID | Historia | Épica | Sprint | Vence | Estado | Evidencia principal | Avance |
|---|---|---|---|---|---|---|---|
| UV-8 | Login con redirección por rol | EPIC-01 Autenticación | 1 | 16 oct | ✅ Completada | `pages/auth/login.php`, `includes/auth.php`, `index.php` | 100% |
| UV-25 | PRD y SRS del proyecto (estilo IEEE 830) | EPIC-08 Documentación | 1 | 16 oct | ✅ Completada | `02-producto/PRD.md`, `02-producto/SRS-IEEE830.md` | 100% |
| UV-26 | Documento de arquitectura y ADRs (API JSON + React por CDN) | EPIC-08 Documentación | 1 | 16 oct | ✅ Completada | `02-producto/arquitectura.md`, `02-producto/ADRs.md` | 100% |
| UV-27 | Repositorio, ramas y entorno unificado XAMPP | EPIC-08 Documentación | 1 | 9 oct | ✅ Completada | `docs/GIT_WORKFLOW.md`, `README.md`, ramas `main`/`develop`, `migrations/` | 100% |
| UV-28 | Modelo ER y script SQL 3FN con datos semilla | EPIC-09 Base de datos | 1 | 9 oct | ✅ Completada | `config/database_v8.sql`, `migrations/`, `02-producto/modelo-datos.md` | 100% |
| UV-29 | Estructura base del backend (autoload, PDO, clases base, API JSON) | EPIC-09 Base de datos | 1 | 16 oct | ✅ Completada | `config/config.php`, `api/v1/Controller.php`, `models/Model.php` | 100% |
| UV-30 | Layout base React, componentes compartidos y consumo de API | EPIC-02 Dashboards | 1 | 30 oct | 🟡 Con observaciones | `pages/*/dashboard.php`, `assets/css/panel.css`, `includes/View.php` | 85% |
| UV-9 | CRUD de usuarios por Admin | EPIC-01 Autenticación | 2 | 30 oct | ✅ Completada | `api/v1/usuarios.php`, `models/Usuario.php`, `pages/admin/dashboard.php` | 100% |
| UV-10 | Dashboard del Estudiante | EPIC-02 Dashboards | 2 | 30 oct | ✅ Completada | `api/v1/estudiante.php`, `pages/estudiante/dashboard.php` | 100% |
| UV-11 | Dashboard del Profesor | EPIC-02 Dashboards | 2 | 30 oct | ✅ Completada | `api/v1/profesor.php`, `pages/profesor/dashboard.php`, `06-anexos/correcciones-demo.md` | 100% |
| UV-12 | Inscripción de estudiantes a materias | EPIC-03 Gestión académica | 2 | 23 oct | ✅ Completada | `api/v1/inscripciones.php`, `pages/admin/dashboard.php` | 100% |
| UV-13 | Registro y actualización de notas | EPIC-03 Gestión académica | 2 | 30 oct | ✅ Completada | `api/v1/profesor.php` (`guardar_nota`), `api/v1/estudiante.php` (`notas`), `06-anexos/correcciones-demo.md` | 100% |
| UV-32 | Plan de pruebas y casos de aceptación | EPIC-10 Calidad | 2 | 16 oct | ✅ Completada | `04-pruebas/plan-pruebas.md`, `04-pruebas/casos-aceptacion.md` | 100% |
| UV-16 | Crear y lanzar videollamada por materia (Jitsi) | Clases y comunicación | 3 | 13 nov | ✅ Completada | `api/v1/videollamadas.php`, Jitsi en dashboards, `tests/test_uv16_uv18.py` | 100% |
| UV-18 | Notificaciones internas por evento académico | Clases y comunicación | 3 | 13 nov | ✅ Completada | `notificar()`, polling 30s, `tests/test_uv16_uv18.py` | 100% |
| UV-19 | Mensajes del Directivo a estudiantes y profesores | Clases y comunicación | 3 | 13 nov | ✅ Completada | `api/v1/comunicados.php`, `config/migracion_uv19_comunicados.sql`, dashboards | 100% |
| UV-31 | Dashboard del Directivo | Clases y comunicación | 3 | 13 nov | ✅ Completada | `pages/directivo/dashboard.php`, `api/v1/directivo.php`, `includes/periodo.php` | 100% |

---

## 2. Avance por sprint

### Sprint 1 — 1 al 16 de octubre de 2026

| Métrica | Valor |
|---|---:|
| HU comprometidas | 7 |
| HU completamente cerradas | 6 |
| HU con observaciones | 1 |
| HU en corrección | 0 |
| Cumplimiento funcional | 100% (7/7 con artefactos) |
| Calidad documental | 100% (7/7 con evidencia) |

**Lectura:** el Sprint 1 deja la fundación completa. UV-27 y UV-28 se cerraron el 3 de diciembre de 2026; UV-30 conserva una observación de mantenibilidad (componentes compartidos), no de funcionalidad.

### Sprint 2 — 19 al 30 de octubre de 2026

| Métrica | Valor |
|---|---:|
| HU comprometidas | 6 |
| HU completamente cerradas | 4 |
| HU con observaciones | 2 |
| HU en corrección | 0 |
| Cumplimiento funcional | 100% (6/6 con flujo verificable) |
| Calidad documental | 100% (6/6 con evidencia) |

**Lectura:** el núcleo académico está operativo y cerrado. La creación de usuarios (UV-9), los dashboards (UV-11) y las notas (UV-13) quedaron corregidos, verificados en original y copia y cubiertos por las suites API/E2E del 3 de diciembre de 2026.

### Sprint 3 — 2 al 13 de noviembre de 2026 (cerrado)

El Sprint 3 se cerró el 3 de diciembre de 2026: las cuatro historias quedaron implementadas, probadas y documentadas.

| Métrica | Valor |
|---|---:|
| HU comprometidas | 4 |
| Completadas | 4 (UV-16, UV-18, UV-19, UV-31) |
| Avance promedio | 100% |

**Lectura:** las cuatro historias del Sprint 3 quedaron cerradas. UV-19 cerró el 19 de noviembre con bandeja, envío por facultad y notificación. UV-31 cerró el 26 de noviembre con segmentación, reportes y periodo dinámico. UV-16 y UV-18 cerraron el 3 de diciembre de 2026 con la suite `tests/test_uv16_uv18.py` (11/11).

---

## 3. Criterios de aceptación — resumen

| HU | Criterio clave | Resultado |
|---|---|---|
| UV-8 | Cada rol llega a su dashboard y no puede entrar al de otro rol. | ✅ Verificado por código y suite Selenium. |
| UV-9 | Admin crea, edita, activa/desactiva y elimina usuarios de los cuatro roles. | ✅ Crear los cuatro roles, listar, editar y desactivar verificados en original y copia. |
| UV-10 | El estudiante ve materias, promedio, asistencia, tareas y notificaciones. | ✅ Endpoint y vista implementados. |
| UV-11 | El profesor ve materias, estudiantes, entregas por calificar y actividad reciente. | ✅ Dashboard y listado con `urlArchivo`; suite Selenium y API aprobadas (3 dic 2026). |
| UV-12 | Admin inscribe y desinscribe estudiantes; se bloquea si no cumple créditos mínimos. | ✅ Validación implementada, tope de 20 créditos por semestre, motivo explícito y notificación al estudiante. |
| UV-13 | Profesor registra notas por parcial y el estudiante las ve. | ✅ Registro, calificación y notificación; validación de propiedad con HTTP 403 y suites aprobadas (3 dic 2026). |
| UV-25 | Existen PRD y SRS con estructura IEEE 830. | ✅ Documentos creados en esta entrega. |
| UV-26 | Existen arquitectura y ADRs alineados al stack real. | ✅ Documentos creados y validados contra el código. |
| UV-27 | Un tercero clona, configura y ejecuta el proyecto en XAMPP. | ✅ Clonación, plantilla de configuración, esquema base y migraciones documentados y verificados. |
| UV-28 | El script crea la BD en 3FN con datos semilla. | ✅ 20 tablas base + 2 de UV-19 + `pruebas`; código alineado y migraciones idempotentes. |
| UV-29 | Hay autoload, PDO singleton, clase base y respuesta JSON uniforme. | ✅ Implementado. |
| UV-30 | Hay layout React, navegación y consumo de API con sesión. | 🟡 Funciona; no hay componentes compartidos reales. |
| UV-32 | Hay plan de pruebas y casos de aceptación ejecutables. | ✅ 100% — plan y 36 casos; 70/70 pruebas re-ejecutadas el 3 dic 2026. |
| UV-16 | El profesor crea y lanza una videollamada por materia (Jitsi). | ✅ API completa, permisos por profesor, disponibilidad calculada, Jitsi en los dashboards y 6 pruebas de aceptación. |
| UV-18 | Notificaciones internas por evento académico. | ✅ 7 eventos con `notificar()`, `creado_en` corregido, polling 30s y 5 pruebas de bandeja/marcado. |
| UV-19 | El directivo envía mensajes a estudiantes y profesores. | ✅ Envío por facultad y público, bandeja del destinatario, marca de leído y notificación; verificado en original y copia. |
| UV-31 | El directivo ve su panel con resumen, reportes y segmentación por facultad. | ✅ Resumen, listados segmentados, reportes por carrera/materia/profesor, notas, asistencia y periodo dinámico; verificado en original y copia. |

---

## 4. Definition of Done aplicada

Una historia se considera cerrada cuando cumple los cinco puntos:

- [x] Criterios de aceptación escritos y verificables.
- [x] Implementación presente en el repositorio.
- [x] Evidencia ubicada (archivo, endpoint, tabla o prueba).
- [x] Revisión de seguridad básica (autenticación, permisos, consultas preparadas).
- [x] Documentación de la historia y de sus observaciones.

Cuando falla uno de los puntos, la historia se marca 🟡 o 🔴 y se registra la brecha. No se usa “done” como sinónimo de “existe código”.

---

## 5. Historias fuera del alcance formal del avance

| Sprint | HU | Tratamiento |
|---|---|---|
| 3 | UV-16, UV-18, UV-19, UV-31 | **Incluidas y cerradas** (vencen el 13 nov); UV-19 y UV-31 cerraron en noviembre; UV-16 y UV-18 cerraron el 3 dic 2026. |
| 4 | UV-17, UV-20, UV-21, UV-33, UV-34, UV-35 | Fuera del avance; se incluyen en el cronograma solo para mostrar dependencias. |

Se incluyen en el cronograma solo para mostrar dependencias con el avance.

---

## 6. Responsables

El tablero usa avatares del equipo. Para evitar atribuciones incorrectas, esta matriz no asigna responsables individuales. La asignación oficial se mantiene en Jira. El equipo completo (6 integrantes) es:

| Rol | Integrante | Enfoque |
|---|---|---|
| Product Owner | James Medina | Requerimientos, alcance, pruebas de funcionalidad |
| Scrum Master | Angel Angulo | Proceso, alcance, implantación |
| Developer | Edwin Carabali | Arquitectura, prototipo, capacitación |
| Desarrollador | Alexander Pineda | Codificación, módulo de usuarios |
| Desarrollador | Sebastián Chang | Módulos del prototipo, interfaz |
| Desarrollador | Yeison Montaño | Diseño, acceso a datos, pruebas de integración |

Fuente de los nombres y responsabilidades: `cronograma2_UNI-VIRTUAL.xlsx` (columna “Responsable”) y Tabla 11 del documento Grupo F.

---

## 7. Regla de actualización

Toda historia que cambie de estado debe actualizar, en el mismo commit:

1. Esta matriz.
2. Su ficha en `03-historias/`.
3. El resultado correspondiente en `04-pruebas/resultados.md`.

Así se evita que el avance documental se separe del código.
