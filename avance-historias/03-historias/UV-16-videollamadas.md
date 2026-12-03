# UV-16 — Crear y lanzar videollamada por materia

| Campo | Valor |
|---|---|
| Sprint | 3 (2–13 nov 2026) |
| Vence | 13 de noviembre de 2026 |
| Épica | Clases y comunicación |
| Prioridad | Alta |
| Estado | ✅ Completada |
| Responsable | Equipo UNI-VIRTUAL |
| Avance | **100%** |

> Historia del Sprint 3 construida durante los sprints 1 y 2 y cerrada el 3 de diciembre de 2026 con la suite `tests/test_uv16_uv18.py` (11/11).

---

## 1. Historia

**Como** profesor  
**Quiero** crear y lanzar una videollamada para una materia  
**Para** dictar la clase sincrónica sin salir de la plataforma.

---

## 2. Alcance propuesto (criterios al iniciar el Sprint 3)

1. El profesor crea una videollamada asociada a la materia y su aula.
2. Se genera un enlace Jitsi Meet accesible a los inscritos.
3. El estudiante ve la sesión activa en su panel y puede entrar.
4. El profesor puede finalizar la sesión.
5. Cada sesión queda registrada en la tabla `videollamadas`.

---

## 3. Avance actual en el código

| Pieza | Archivo | Lo que ya hace |
|---|---|---|
| API de videollamadas | `api/v1/videollamadas.php` | Endpoints `lista`, `activa`, `crear`, `finalizar`, `eliminar` y `subir_grabacion`. |
| Permisos | `api/v1/videollamadas.php` | Solo el profesor dueño de la materia crea, finaliza, elimina y sube grabación; el admin solo monitorea. |
| Disponibilidad | `api/v1/videollamadas.php` | `estadoCalculado` y `puedeUnirse`; la sala abre 10 minutos antes y cierra al terminar la duración. |
| Notificación | `api/v1/videollamadas.php` + `notificaciones` | Avisa a los inscritos al crear la clase, con `creado_en`. |
| Radio de profesor | `profesor.php::resolverIdProfesor` | Resuelve `idProfesor` a partir del usuario autenticado. |
| Jitsi en el panel del profesor | `pages/profesor/dashboard.php` | Sección "Clases Virtuales - Jitsi Meet" con SDK `external_api.js`. |
| Jitsi en el panel del estudiante | `pages/estudiante/dashboard.php` | Consulta `action=lista` por materia y muestra las sesiones. |
| Registro en BD | `config/database_v8.sql` | Tabla `videollamadas` con semillas (2 sesiones). |

---

## 4. Lo logrado / Pendiente

**Lo logrado**
- API completa de videollamadas (crear, listar, activar, finalizar, eliminar).
- Integración con Jitsi Meet en los dos dashboards principales.
- Persistencia de sesiones con datos semilla.
- Permisos por profesor, sala única (`-2`, `-3`), notificación a inscritos y ventana de disponibilidad.
- Hora unificada en `America/Bogota` y estado calculado con `NOW()` de MySQL.

**Verificado (3 dic 2026)**
- Caso CP-16 formalizado en `04-pruebas/casos-aceptacion.md`.
- Suite `tests/test_uv16_uv18.py`: listado por materia, 403 en materia ajena, 403 al crear como estudiante, 422 con fecha pasada, creación con enlace Jitsi, notificación a inscritos y finalización por el profesor dueño.
- La ventana de disponibilidad devuelve `data=null` fuera del rango y el enlace es directo (`https://meet.jit.si/<roomName>`), sin iframe.

**Recomendación operativa (no bloqueante):** hacer una prueba manual con dos navegadores para validar audio/video antes de una clase real.

---

## 5. Cómo demostrarlo en la demo

1. Ingresar como profesor (`james@univirtual.edu.co`).
2. Abrir una materia → pestaña "Clases Virtuales - Jitsi Meet".
3. Programar una clase para dentro de 10 minutos y mostrar que aparece disponible.
4. Entrar como estudiante (`edwin@univirtual.edu.co`) y ver la notificación y el botón “Unirse a la clase”.
5. Entrar como admin e intentar crear una clase: la API responde 403 y el panel solo permite monitorear.

---

## 6. Avance

**100%.** La API y la integración de Jitsi están construidas, operativas y cubiertas por pruebas automatizadas. Los fallos de hora, notificación y sala duplicada se corrigieron y verificaron el 6 de noviembre; la formalización de pruebas se cerró el 3 de diciembre de 2026. La parte de grabaciones queda en UV-17 (Sprint 4).
