# Contratos complementarios FLF v0.1
Candidato experimental. Base: Protocolo rector FLF v0.1 aprobado mediante AHE el 2026-12-13. No modifica el canon ni los esquemas V5. Todos los ejemplos son sintéticos.

## Ejecución
Python 3.10+; instalar `python -m pip install -r requirements.txt`; ejecutar `python validate.py`. `pruebas.txt` conserva la salida de la ejecución inicial. `examples/view.generated.json` es una vista de prueba, no una exportación pública autorizada.

## Contratos y residencia propuesta
Los siete esquemas JSON Schema 2020-12 corresponden a rector, identidad, documental, relación, índice, seguridad y vistas. Residencia candidata: `07_PLANTILLAS_Y_MODELOS/Modelos_Datos/`; validador: familia técnica del módulo 10; evidencias: módulo 15. Las subcarpetas del ZIP son de distribución y no prescriben nuevas carpetas en Git.

## Correspondencia V5
El registro FLF es lateral, no extensión directa del esquema cerrado common-knowledge-item. Los IDs V5 se conservan; solo objetos compatibles pueden mapearse (p. ej. document/obra a artifact o bibliographic_source según función). Persona, institución y red permanecen en FLF. No equiparar verification, maturity, lifecycle, diffusion e integration. Las relaciones V5 supports, contrasts, extends, supersedes, derived_from, used_in, related_to no se traducen automáticamente a predicados académicos. La invocación V5 conserva sus campos y requisitos PH/IT/AT; una vista FLF no constituye una invocación V5. No se ha ejecutado validación cruzada contra los esquemas originales en esta entrega.

## Límites y deuda
Prototipo local de selección, no mecanismo de seguridad real. Los archivos de prueba contienen todos los registros sintéticos. La salida de composición solo registra referencias seleccionadas y un digest interno; no publicar directamente índices, hashes, manifiestos ni mensajes de error sin revisión. El digest incluye contenido de índices internos: no es seguro para exposición pública y puede cambiar por modificaciones de miembros restringidos. Falta proyección pública de metadatos, control de atributos, autorización verificable, política de versiones de permisos, resolución de versión vigente, validación de predicados y fuentes contradictorias, manejo de valores literales, prueba de compatibilidad real V5, reconciliación con IDs existentes, pruebas de escalamiento y gates completos. Los permisos son explícitos por principal, operación, finalidad y vigencia; no sustituyen autenticación ni control de acceso. No se aplica a datos reales todavía. No se han creado ramas ni PR. AHE del bloque rector no implica aprobación de este bloque ni publicación.
