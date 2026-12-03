-- 003 — Reparación del hash de los usuarios semilla (SOLO ENTORNO LOCAL)
--
-- Contraseña resultante para todos los usuarios semilla: 123456
-- Hash bcrypt generado con password_hash('123456', PASSWORD_BCRYPT), coste 10.
--
-- ADVERTENCIA: no ejecutar en producción.
-- Requiere haber ejecutado 000_create_schema_migrations.sql.
-- Idempotente: se puede ejecutar varias veces.

UPDATE `usuarios`
   SET `password` = '$2y$10$5NZo3/bxwBeEkzKsG8v3M.SQa.5OSDm9Z3U7GF6LzpbaI//UXwYFq'
 WHERE `email` IN (
        'admin@univirtual.edu.co',
        'james@univirtual.edu.co',
        'maria@univirtual.edu.co',
        'edwin@univirtual.edu.co',
        'angel@univirtual.edu.co',
        'laura@univirtual.edu.co',
        'carlos@univirtual.edu.co',
        'diana@univirtual.edu.co',
        'roberto@univirtual.edu.co'
 );

INSERT INTO `schema_migrations` (`version`, `descripcion`)
VALUES ('003', 'Fix password semilla (local)')
ON DUPLICATE KEY UPDATE `descripcion` = 'Fix password semilla (local)';
