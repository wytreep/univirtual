-- 002 — SCRUM-120: grabaciones de videollamadas
--
-- Para bases creadas antes de SCRUM-120. El baseline `config/database_v8.sql`
-- ya incluye la tabla; esta migración es segura de ejecutar igualmente.
-- Requiere haber ejecutado 000_create_schema_migrations.sql.
-- Idempotente: se puede ejecutar varias veces.

CREATE TABLE IF NOT EXISTS `grabaciones_videollamadas` (
  `idGrabacion`    int(11)      NOT NULL AUTO_INCREMENT,
  `idVideoLlamada` int(11)      NOT NULL,
  `urlGrabacion`   varchar(500) NOT NULL,
  `duracion_seg`   int(11)      DEFAULT 0,
  `tamano_mb`      decimal(8,2) DEFAULT 0.00,
  `nombre`         varchar(255) DEFAULT NULL,
  `subida_por`     int(11)      NOT NULL,
  `creada_en`      timestamp    NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`idGrabacion`),
  KEY `idx_video` (`idVideoLlamada`),
  CONSTRAINT `grabaciones_videollamadas_ibfk_1` FOREIGN KEY (`idVideoLlamada`) REFERENCES `videollamadas` (`idVideoLlamada`) ON DELETE CASCADE,
  CONSTRAINT `grabaciones_videollamadas_ibfk_2` FOREIGN KEY (`subida_por`) REFERENCES `usuarios` (`idUsuario`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `schema_migrations` (`version`, `descripcion`)
VALUES ('002', 'SCRUM-120 grabaciones de videollamadas')
ON DUPLICATE KEY UPDATE `descripcion` = 'SCRUM-120 grabaciones de videollamadas';
