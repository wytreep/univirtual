# Migraciones de base de datos — UNI-VIRTUAL

Este directorio contiene las migraciones incrementales y versionadas del esquema.
La instalación limpia usa `config/database_v8.sql` como *baseline* (20 tablas) y
luego aplica las migraciones en orden.

## Orden de aplicación

| Versión | Archivo | Contenido | Idempotente |
|---|---|---|---|
| 000 | `000_create_schema_migrations.sql` | Crea la tabla de control `schema_migrations`. | Sí |
| 001 | `001_uv19_comunicados.sql` | Tablas `comunicados` y `comunicado_destinatarios` (UV-19). | Sí |
| 002 | `002_scrum120_grabaciones.sql` | Tabla `grabaciones_videollamadas` (SCRUM-120). | Sí |
| 003 | `003_fix_passwords_v8.sql` | Restablece el hash bcrypt de los usuarios semilla (solo local). | Sí |
| 004 | `004_fix_usuarios_activos.sql` | Activa los usuarios semilla desactivados (solo local). | Sí |
| 005 | `005_tabla_pruebas.sql` | Tabla `pruebas` para resultados de pytest/Selenium (SCRUM-129/130). | Sí |

> Las migraciones 003 y 004 son **reparaciones de datos para entorno local/académico**.
> No deben ejecutarse en producción.

## Instalación limpia

```powershell
# 1. Baseline: crea las 20 tablas base y los datos semilla
C:\xampp\mysql\bin\mysql.exe -h 127.0.0.1 -P 3307 -u root univirtual < config\database_v8.sql

# 2. Control de versiones
C:\xampp\mysql\bin\mysql.exe -h 127.0.0.1 -P 3307 -u root univirtual < migrations\000_create_schema_migrations.sql

# 3. Migraciones en orden
C:\xampp\mysql\bin\mysql.exe -h 127.0.0.1 -P 3307 -u root univirtual < migrations\001_uv19_comunicados.sql
C:\xampp\mysql\bin\mysql.exe -h 127.0.0.1 -P 3307 -u root univirtual < migrations\002_scrum120_grabaciones.sql
C:\xampp\mysql\bin\mysql.exe -h 127.0.0.1 -P 3307 -u root univirtual < migrations\003_fix_passwords_v8.sql
C:\xampp\mysql\bin\mysql.exe -h 127.0.0.1 -P 3307 -u root univirtual < migrations\004_fix_usuarios_activos.sql
C:\xampp\mysql\bin\mysql.exe -h 127.0.0.1 -P 3307 -u root univirtual < migrations\005_tabla_pruebas.sql
```

## Verificar qué se aplicó

```sql
SELECT version, descripcion, aplicada_en
  FROM schema_migrations
 ORDER BY version;
```

## Compatibilidad

Los archivos de `config/` se conservan porque el README, el manual de instalación y
las pruebas los referencian. Las copias de `migrations/` son las versionadas y las
que deben usarse para bases existentes. El resultado es el mismo: 22 tablas de
aplicación más `schema_migrations`.

## Regla para nuevas migraciones

1. Crear `migrations/NNN_descripcion_corta.sql` con el siguiente número.
2. Usar `CREATE TABLE IF NOT EXISTS`, `ALTER TABLE ... ADD COLUMN IF NOT EXISTS`
   o `INSERT ... ON DUPLICATE KEY UPDATE` para que sea re-ejecutable.
3. Registrar la versión al final:

```sql
INSERT INTO schema_migrations (version, descripcion)
VALUES ('NNN', 'Descripción breve')
ON DUPLICATE KEY UPDATE descripcion = 'Descripción breve';
```

4. Probarla en una base temporal antes de versionarla.
