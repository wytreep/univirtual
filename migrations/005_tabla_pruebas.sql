-- 005 — Tabla `pruebas` para persistir resultados de pytest/Selenium
--
-- SCRUM-129/130: `models/Prueba.php`, `api/v1/PruebasController.php` y
-- `tests/conftest.py` ya usan esta tabla; el esquema no la creaba.
-- El baseline `config/database_v8.sql` la incluye desde esta versión.
-- Requiere haber ejecutado 000_create_schema_migrations.sql.
-- Idempotente: se puede ejecutar varias veces.

CREATE TABLE IF NOT EXISTS `pruebas` (
  `idPrueba`      int(11)       NOT NULL AUTO_INCREMENT,
  `nombre_test`   varchar(255)  NOT NULL,
  `clase_test`    varchar(150)  NOT NULL DEFAULT 'General',
  `estado`        enum('PASSED','FAILED','ERROR') NOT NULL,
  `duracion_seg`  decimal(8,3)  DEFAULT 0.000,
  `mensaje_error` text          DEFAULT NULL,
  `ejecutado_en`  timestamp     NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`idPrueba`),
  KEY `idx_pruebas_ejecutado` (`ejecutado_en`),
  KEY `idx_pruebas_estado` (`estado`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `schema_migrations` (`version`, `descripcion`)
VALUES ('005', 'Tabla pruebas para resultados automatizados')
ON DUPLICATE KEY UPDATE `descripcion` = 'Tabla pruebas para resultados automatizados';
