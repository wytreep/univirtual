-- 004 — Activar usuarios semilla desactivados (SOLO ENTORNO LOCAL)
--
-- Corrige el estado de Maria, Angel y Carlos para las pruebas de login.
-- ADVERTENCIA: no ejecutar en producción.
-- Requiere haber ejecutado 000_create_schema_migrations.sql.
-- Idempotente: se puede ejecutar varias veces.

UPDATE `usuarios`
   SET `activo` = 1
 WHERE `email` IN (
        'maria@univirtual.edu.co',
        'angel@univirtual.edu.co',
        'carlos@univirtual.edu.co'
 );

INSERT INTO `schema_migrations` (`version`, `descripcion`)
VALUES ('004', 'Activar usuarios semilla (local)')
ON DUPLICATE KEY UPDATE `descripcion` = 'Activar usuarios semilla (local)';
