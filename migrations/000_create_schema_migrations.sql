-- 000 — Tabla de control de migraciones
-- Idempotente: se puede ejecutar varias veces.

CREATE TABLE IF NOT EXISTS `schema_migrations` (
  `version`      varchar(10)  NOT NULL,
  `descripcion`  varchar(200) NOT NULL,
  `aplicada_en`  timestamp    NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`version`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `schema_migrations` (`version`, `descripcion`)
VALUES ('000', 'Tabla de control de migraciones')
ON DUPLICATE KEY UPDATE `descripcion` = 'Tabla de control de migraciones';
