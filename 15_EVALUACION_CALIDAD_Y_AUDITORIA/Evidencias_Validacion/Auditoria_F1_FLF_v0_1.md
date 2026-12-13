# Auditoría F.1 FLF v0.1 — 2026-12-13
Base GitHub: 7bf04c26e2501e7b82f93332714793eb0f3b621b (lectura únicamente). 14 referencias normativas y seis de acopio localizadas en árbol; no se releyeron todas. Familias destino existentes; nuevas subcarpetas semánticas FLF_v0_1 propuestas en 07, 10 y 15, no numeradas. No se detectaron nombres FLF/MC_EG_PR existentes en el árbol. Los originales aprobados se conservan byte a byte; sus estados históricos se actualizan por acta, no por edición silenciosa.

Tres ZIP íntegros; hashes internos originales verificados (14 técnicos y cuatro de identidad). SHA-256 ZIP originales:
- FLF_Consolidacion_v0_1.zip: `9b0e5ae91cad84329386a6bbc3e148869c8f14fd52d112810a40290f580100d1`
- FLF_Contratos_v0_1.zip: `edd40cad3ceebb83d26834541071dc2900013fe8e61aab5a3c093a2139e08471`
- FLF_Identidad_Investigador_v0_1.zip: `150bed89d6329c37628a53b81aafb58bdc05450705bc8217376548dd1e608d3f`

## Pruebas
```
test_ai_separate (__main__.Tests.test_ai_separate) ... ok
test_cycle_dedup (__main__.Tests.test_cycle_dedup) ... ok
test_dangling (__main__.Tests.test_dangling) ... ok
test_default_deny (__main__.Tests.test_default_deny) ... ok
test_duplicate (__main__.Tests.test_duplicate) ... ok
test_expiry (__main__.Tests.test_expiry) ... ok
test_move (__main__.Tests.test_move) ... ok
test_no_publication (__main__.Tests.test_no_publication) ... ok
test_private (__main__.Tests.test_private) ... ok
test_relation_privacy (__main__.Tests.test_relation_privacy) ... ok
test_reproducible (__main__.Tests.test_reproducible) ... ok
test_revoke (__main__.Tests.test_revoke) ... ok
test_schemas (__main__.Tests.test_schemas) ... ok
test_source_hash (__main__.Tests.test_source_hash) ... ok
test_temporal (__main__.Tests.test_temporal) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.679s

OK

```
Registro candidato FLF: validación de esquemas y referencias superada; acceso publish denegado. Índice de navegación y registro FLF son dos representaciones diferenciadas; el segundo no autoriza publicación. No contiene BioSketch ni datos personales del expediente. La privacidad en producción no está certificada. Los identificadores son provisionales.

## Coexistencia V5
7/7 pruebas adicionales superadas. Se recuperaron los dos esquemas V5 y se reconstruyeron sus bytes exactos (coincidencia Git blob SHA-1); no se incluyen copias en el paquete. El script cotejo_V5.py exige los hashes exactos. Validación positiva de objetos V5 sintéticos y negativa de campos extra/persona FLF/vista como invocación. No se ejecutó la aplicación TypeScript ni se implementó un adaptador.

## Alcance de la revisión
Los tres ZIP fueron cotejados contra sus manifiestos internos cuando existían y cada archivo de contenido se preservó byte a byte. Los manifiestos originales técnicos y de identidad se conservan en los ZIP de origen, no se copian al árbol distribuido porque sus rutas cambian. El manifiesto maestro los reemplaza para el traslado. Los ejemplos con políticas y hashes internos son exclusivamente sintéticos. El índice de navegación es un inventario de referencias, no una fuente de autoridad ni un sistema de permisos. El registro FLF candidato deniega toda operación; una AHE de publicación autoriza el paquete documental, no modifica automáticamente las políticas de datos reales.
