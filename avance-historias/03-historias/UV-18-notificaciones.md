# UV-18 — Notificaciones internas por evento académico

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

**Como** estudiante o profesor  
**Quiero** recibir notificaciones internas cuando ocurra un evento académico (nota, entrega calificada, nuevo material o actividad)  
**Para** enterarme sin depender del correo externo.

---

## 2. Alcance propuesto (criterios al iniciar el Sprint 3)

1. Toda nota registrada genera una notificación al estudiante.
2. Calificar una entrega notifica al estudiante con el título de la actividad.
3. Nuevos materiales y actividades notifican a los inscritos de la materia.
4. Las notificaciones se listan, se marcan como leídas y navegan a su URL de destino.
5. La bandeja se refresca sin recargar la página.

---

## 3. Avance actual en el código

| Pieza | Archivo | Lo que ya hace |
|---|---|---|
| Emisor central | `config/config.php::notificar()` | Inserta notificación para uno o varios usuarios con tipo y URL. |
| Evento: inscripción | `api/v1/inscripciones.php` | Notifica al estudiante inscrito. |
| Evento: entrega calificada | `api/v1/profesor.php` (375) | Notifica con título de la actividad. |
| Evento: nota guardada | `api/v1/profesor.php` (430) | Notifica la materia y el campo de nota. |
| Evento: nuevo material | `api/v1/profesor.php` (583) | Notifica a los inscritos de la materia. |
| Evento: actividad | `api/v1/profesor.php` (674) | Notifica sobre la actividad del aula. |
| Evento: videollamada | `api/v1/videollamadas.php` | Notifica a los inscritos al programar la clase, con `creado_en`. |
| Lectura y marcado | `api/v1/estudiante.php` | `action=notificaciones` y `mark_notifs` con URL de destino. |
| Polling | `pages/*/dashboard.php` | `setInterval` de 30 segundos en estudiante, profesor y directivo. |
| Clic → navega | dashboards | La notificación abre su `url` asociada. |

---

## 4. Lo logrado / Pendiente

**Lo logrado**
- 7 eventos académicos ya emiten notificación real: nota, entrega calificada, material, actividad, videollamada, inscripción y comunicado del directivo.
- Polling de 30s en los tres paneles; sin recarga de página.
- Clic en la notificación navega al contenido (URL de destino).
- El `INSERT` usa la columna real `creado_en` y la creación de la clase es transaccional.

**Verificado (3 dic 2026)**
- Caso CP-20 formalizado en `04-pruebas/casos-aceptacion.md`.
- Suite `tests/test_uv16_uv18.py`: contrato de la bandeja, campos obligatorios, marcado como leídas, notificación al crear una videollamada y 401 sin sesión.
- La URL de destino se genera con `BASE_URL` y apunta al panel correspondiente.

**Extensiones futuras (fuera del alcance comprometido de UV-18)**
- Eventos de foro y respuesta a comunicados.
- Segmentación de eventos por facultad del directivo.
- Deduplicación de eventos repetidos.

---

## 5. Cómo demostrarlo en la demo

1. Profesor guarda una nota o califica una entrega (UV-13).
2. Entrar como estudiante: la campana refleja la notificación sin recargar.
3. Clic en la notificación: navega a la vista correspondiente.

---

## 6. Avance

**100%.** El núcleo de notificaciones por evento está operativo con siete tipos de evento, polling y pruebas automatizadas; el fallo de `creada_en` se corrigió y se verificó el 6 de noviembre de 2026. Las extensiones a foros y mensajería quedan como evolución posterior, no como deuda del alcance comprometido.
