"""
UNI-VIRTUAL — Pruebas de aceptación UV-16 y UV-18
==================================================

UV-16: crear, listar y finalizar videollamadas por materia.
UV-18: notificaciones internas por evento académico.

Ejecutar:
    python -m pytest tests/test_uv16_uv18.py -v

Prerrequisitos:
    - Apache y MySQL activos (puerto 3307)
    - Base `univirtual` importada con `config/database_v8.sql` y `migrations/`
    - pip install requests pytest
"""

import datetime
import unittest
import uuid

import requests

BASE_URL = "http://localhost/univirtual"
API = f"{BASE_URL}/api/v1"
TIMEOUT = 8

CREDENCIALES = {
    "profesor":   ("james@univirtual.edu.co", "123456"),  # idProfesor=1, materias 1,3,6,7,8
    "profesor2":  ("maria@univirtual.edu.co", "123456"),  # idProfesor=2, materias 2,4
    "estudiante": ("edwin@univirtual.edu.co", "123456"),  # idEstudiante=1, inscrito en materia 1
}


def login_session(rol: str) -> requests.Session:
    email, password = CREDENCIALES[rol]
    session = requests.Session()
    response = session.post(
        f"{BASE_URL}/pages/auth/login.php",
        data={"email": email, "password": password},
        timeout=TIMEOUT,
        allow_redirects=True,
    )
    if "dashboard" not in response.url:
        raise RuntimeError(f"Login fallido para {rol}. URL final: {response.url}")
    return session


def get_raw(session: requests.Session, path: str, **params) -> requests.Response:
    return session.get(f"{API}/{path}", params=params, timeout=TIMEOUT)


def post_raw(session: requests.Session, path: str, payload: dict) -> requests.Response:
    return session.post(
        f"{API}/{path}",
        json=payload,
        timeout=TIMEOUT,
        headers={"Content-Type": "application/json"},
    )


def get_json(session: requests.Session, path: str, **params) -> dict:
    r = get_raw(session, path, **params)
    assert r.status_code == 200, f"GET {path} -> {r.status_code}. Body: {r.text[:200]}"
    return r.json()


def notificaciones_de(session: requests.Session) -> list[dict]:
    resp = get_json(session, "estudiante.php", action="notificaciones")
    assert resp["status"] == "ok"
    return resp["data"]


class TestUV16Videollamadas(unittest.TestCase):
    """UV-16: ciclo de vida de una videollamada y permisos por materia."""

    @classmethod
    def setUpClass(cls):
        cls.profesor = login_session("profesor")
        cls.profesor2 = login_session("profesor2")
        cls.estudiante = login_session("estudiante")

    def test_lista_materia_propia(self):
        resp = get_json(self.profesor, "videollamadas.php", action="lista", idMateria=1)
        self.assertEqual(resp["status"], "ok")
        self.assertIsInstance(resp["data"], list)

    def test_lista_materia_ajena_devuelve_403(self):
        r = get_raw(self.profesor, "videollamadas.php", action="lista", idMateria=2)
        self.assertEqual(r.status_code, 403)

    def test_estudiante_lista_materia_inscrita(self):
        resp = get_json(self.estudiante, "videollamadas.php", action="lista", idMateria=1)
        self.assertEqual(resp["status"], "ok")
        self.assertIsInstance(resp["data"], list)

    def test_crear_en_materia_ajena_devuelve_403(self):
        futura = (datetime.datetime.now() + datetime.timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S")
        r = post_raw(self.profesor, "videollamadas.php", {
            "action": "crear", "titulo": "UV-16 materia ajena",
            "idMateria": 2, "programada_en": futura, "duracion_min": 60,
        })
        self.assertEqual(r.status_code, 403)

    def test_crear_con_fecha_pasada_devuelve_422(self):
        pasada = (datetime.datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S")
        r = post_raw(self.profesor, "videollamadas.php", {
            "action": "crear", "titulo": "UV-16 fecha pasada",
            "idMateria": 1, "programada_en": pasada, "duracion_min": 60,
        })
        self.assertEqual(r.status_code, 422)

    def test_estudiante_no_puede_crear(self):
        futura = (datetime.datetime.now() + datetime.timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S")
        r = post_raw(self.estudiante, "videollamadas.php", {
            "action": "crear", "titulo": "UV-16 estudiante",
            "idMateria": 1, "programada_en": futura, "duracion_min": 60,
        })
        self.assertEqual(r.status_code, 403)

    def test_flujo_crear_notifica_y_finalizar(self):
        titulo = f"UV-16 prueba {uuid.uuid4().hex[:8]}"
        futura = (datetime.datetime.now() + datetime.timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S")

        r = post_raw(self.profesor, "videollamadas.php", {
            "action": "crear", "titulo": titulo,
            "idMateria": 1, "programada_en": futura, "duracion_min": 60,
        })
        self.assertEqual(r.status_code, 200, r.text[:300])
        creada = r.json()["data"]
        self.assertTrue(creada["urlJitsi"].startswith("https://meet.jit.si/"))
        self.assertIn("univirtual-", creada["roomName"])

        id_vl = creada["idVideoLlamada"]
        self.addCleanup(lambda: post_raw(self.profesor, "videollamadas.php", {
            "action": "eliminar", "idVideoLlamada": id_vl,
        }))

        # UV-18: la creación notifica a los inscritos con URL absoluta.
        notifs = notificaciones_de(self.estudiante)
        propias = [n for n in notifs if titulo in (n.get("titulo") or "")]
        self.assertTrue(propias, "La videollamada no generó notificación al estudiante inscrito")
        self.assertTrue(propias[0]["url"].startswith(BASE_URL), propias[0]["url"])

        # La clase no está activa todavía: la ventana empieza 10 minutos antes.
        activa = get_json(self.profesor, "videollamadas.php", action="activa", idMateria=1)
        self.assertIsNone(activa["data"])

        # Finalizar como profesor dueño.
        r = post_raw(self.profesor, "videollamadas.php", {
            "action": "finalizar", "idVideoLlamada": id_vl,
        })
        self.assertEqual(r.status_code, 200, r.text[:300])
        self.assertEqual(r.json()["status"], "ok")

    def test_profesor_ajeno_no_puede_finalizar(self):
        # Se crea con James y se intenta finalizar con Maria.
        futura = (datetime.datetime.now() + datetime.timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S")
        r = post_raw(self.profesor, "videollamadas.php", {
            "action": "crear", "titulo": f"UV-16 permiso {uuid.uuid4().hex[:8]}",
            "idMateria": 1, "programada_en": futura, "duracion_min": 60,
        })
        self.assertEqual(r.status_code, 200, r.text[:300])
        id_vl = r.json()["data"]["idVideoLlamada"]
        self.addCleanup(lambda: post_raw(self.profesor, "videollamadas.php", {
            "action": "eliminar", "idVideoLlamada": id_vl,
        }))

        r = post_raw(self.profesor2, "videollamadas.php", {
            "action": "finalizar", "idVideoLlamada": id_vl,
        })
        self.assertEqual(r.status_code, 403)


class TestUV18Notificaciones(unittest.TestCase):
    """UV-18: bandeja, contrato y marcado de notificaciones."""

    @classmethod
    def setUpClass(cls):
        cls.estudiante = login_session("estudiante")

    def test_bandeja_contrato_y_campos(self):
        notifs = notificaciones_de(self.estudiante)
        self.assertIsInstance(notifs, list)
        if notifs:
            for campo in ("idNotif", "titulo", "mensaje", "tipo", "url", "leida", "creado_en"):
                self.assertIn(campo, notifs[0])

    def test_marcar_notificaciones_como_leidas(self):
        r = post_raw(self.estudiante, "estudiante.php", {"action": "marcar_notifs"})
        self.assertEqual(r.status_code, 200, r.text[:300])
        self.assertEqual(r.json()["status"], "ok")

        notifs = notificaciones_de(self.estudiante)
        self.assertTrue(all(int(n["leida"]) == 1 for n in notifs),
                        "Quedaron notificaciones sin marcar como leídas")

    def test_polling_sin_sesion_devuelve_401(self):
        r = requests.get(
            f"{API}/estudiante.php", params={"action": "notificaciones"},
            timeout=TIMEOUT,
        )
        self.assertEqual(r.status_code, 401)


if __name__ == "__main__":
    unittest.main(verbosity=2)
