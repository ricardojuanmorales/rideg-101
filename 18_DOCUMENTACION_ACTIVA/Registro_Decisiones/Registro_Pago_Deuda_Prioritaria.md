# Registro de decisiones y pago de deuda prioritaria F.3
**Corte:** 2026-12-14 · **Carril:** MC-EG-PR (alias provisional) · **Estado:** candidato F.3 para AHE.

## Evidencias de autoridad y ejecución
- Decisiones humanas previas: incorporación conceptual REG-PR; contratos complementarios compatibles con V5; AHE de tres documentos rectores y cuatro instrumentos del investigador.
- AHE consolidada del lote exacto F.1: aprobación de siete contratos experimentales, índice y registro con identificadores provisionales, extensión experimental de la arquitectura policéntrica al carril, residencias, deuda y publicación de 30 archivos. Se excluyó expresamente el expediente personal; merge independiente.
- Autorización independiente de merge del PR #23 para el commit `366da65b74b9fdb666b50f86a8f0219974dc3948`; merge convencional confirmado por GitHub, `3aeaeb491d83ce566867022cb5b4b73076e2e17a` en main.
- Evidencia pública: [PR #23](https://github.com/ricardojuanmorales/rideg-101/pull/23), [commit](https://github.com/ricardojuanmorales/rideg-101/commit/3aeaeb491d83ce566867022cb5b4b73076e2e17a). Fuente adicional: declaraciones explícitas de autoridad en la conversación de proyecto. No se adjunta conversación completa ni información privada.

## Reconciliación de estados
| Objeto histórico | Estado vigente al corte | Efecto |
|---|---|---|
| [Acta AHE inicial](https://github.com/ricardojuanmorales/rideg-101/blob/3aeaeb491d83ce566867022cb5b4b73076e2e17a/18_DOCUMENTACION_ACTIVA/Registro_Decisiones/2026-12-13_AHE_FLF_v0_1.md) | AHE consolidada y merge ejecutado | No editar el acta histórica |
| [Índice](https://github.com/ricardojuanmorales/rideg-101/blob/3aeaeb491d83ce566867022cb5b4b73076e2e17a/00_CONTROL_MAESTRO/Indices_Maestros/Indice_MC_EG_PR_v0_1.json) con publicación pendiente | Lote publicado e integrado experimentalmente | Interpretar el estado como corte histórico; usar esta acta posterior |
| [Registro FLF](https://github.com/ricardojuanmorales/rideg-101/blob/3aeaeb491d83ce566867022cb5b4b73076e2e17a/00_CONTROL_MAESTRO/Indices_Maestros/Registro_MC_EG_PR_FLF_v0_1.json) | Publicado como artefacto experimental | Mantener denegación de operaciones y IDs provisionales; no activar permisos reales |
| [Deuda F.1](https://github.com/ricardojuanmorales/rideg-101/blob/3aeaeb491d83ce566867022cb5b4b73076e2e17a/20_MANTENIMIENTO_Y_EVOLUCION/Deuda_Tecnica/Deuda_FLF_v0_1.md) | D01–D04, D06 pagadas; D05 parcial; D07 parcial; D08–D09 diferidas; D10 preparada | Consultar registro longitudinal posterior |

## Auditoría y deuda prioritaria
| Operación | Evidencia / resultado |
|---|---|
| Integridad del ZIP F.1 | SHA-256 `44dde1fb3336cd6c0136640421cc89f575a0915465ec853aaaa3e9cbcfeb5ed1` coincide |
| Manifiesto | 29 SHA-256 de contenido correctos; manifiesto duplicado en paquete de transferencia e integración |
| Identidad Git | 30 Git blob SHA-1 calculados localmente coinciden con lista remota del PR #23 previamente recuperada; main comprobada hoy |
| Reconciliación documental | Este registro preparado; pago efectivo en repositorio tras F.3 merge |
| Navegación | Actualización aditiva propuesta de README raíz y README de índices, sin duplicar índice ni alterar contratos |
| Cierre y continuidad | Acta, primer, metodología, prompt y manifiesto preparados; integración pendiente |

No se han repetido las 22 pruebas ni auditado nuevamente todos los blobs remotos de main por separado. No hay certificación de producción. No se concede autorización a este lote F.3 por inferencia: requiere AHE específica y merge separado.
