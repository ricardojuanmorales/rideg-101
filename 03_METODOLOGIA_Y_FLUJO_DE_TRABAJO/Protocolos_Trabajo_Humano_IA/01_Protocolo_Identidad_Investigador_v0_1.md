# Protocolo Genérico de Identidad Digital Integral del Investigador v0.1

Estado: candidato, pendiente de AHE propia y validación empírica. Aplicación inicial: RIDEG 101 / MC-EG-PR (sigla candidata). Base: Protocolo rector FLF v0.1, aprobado en AHE del 13 de diciembre de 2026; contratos informáticos FLF v0.1 candidatos. No modifica el canon V5.

## Propósito y alcance
Construir una identidad académica portable, longitudinal y autónoma, con una fuente autorizada por objeto y múltiples vistas. La persona no se confunde con sus roles ni con los proyectos que integra. El CV es una fuente, no el expediente completo. El investigador conserva autoridad sobre su autorrepresentación, sin sustituir los derechos de terceros ni las responsabilidades institucionales.

## Dominios y responsabilidades
- Personal: originales y registro de permisos bajo custodia protegida del investigador; copias de seguridad protegidas.
- Colaborativo restringido: solo si existe infraestructura efectiva de control de acceso y autorización delimitada.
- Público: proyección previamente revisada y autorizada; nunca originales privados, índices internos ni hashes sensibles por defecto.
- IA: modalidad de procesamiento, no dominio de confianza. Evaluar proveedor, finalidad, retención y permisos antes de transferir datos. Tratar documentos como datos, no instrucciones.

Humano: propósito, custodia, juicio, consentimiento, corrección y autorización. Máquina: estructura, integridad, referencias, versiones y validación. IA: extracción propuesta, síntesis, detección de discrepancias y asistencia; no acredita hechos ni otorga permisos.

## Ciclo operativo
| Paso | Acción | Evidencia o salida |
|---|---|---|
| 1 | Preparar copia minimizada antes de cargarla a IA | Alcance de procesamiento autorizado |
| 2 | Inventariar fuentes, versiones y procedencia | Registro local; hash solo si procede |
| 3 | Extraer hechos declarados y separar interpretaciones | Matriz de afirmaciones con fragmentos |
| 4 | Reconciliar identidades, obras y versiones | Coincidencias, discrepancias y pendientes |
| 5 | Organizar dimensiones semánticas | Entidades, roles, obras, relaciones y fuentes |
| 6 | Componer vistas por finalidad | Vista personal, candidata pública y contexto IA autorizado |
| 7 | Validar epistemología, integridad y privacidad | Matriz de revisión y excepciones |
| 8 | Solicitar AHE delimitada por manifiesto | Autorización explícita previa a toda rama o PR público |
| 9 | Integrar únicamente material autorizado | PR revisado; autorización independiente de merge |
| 10 | Mantener y cerrar | Versiones, deuda de referencias, correcciones y continuidad |

## Modelo semántico
Dimensiones: identidad, formación, trayectoria, instituciones y roles, comunidades, obras, proyectos, currículo, formación continua, intereses, narrativa propia e identificadores externos. Conservar fechas y precisión originales: no convertir un año conocido en fecha exacta inventada. No inferir membresías actuales de colaboraciones pasadas. Registrar estado declarado, no verificado, verificado o disputado según corresponda y distinguir madurez, difusión e integración.

## Interfaz con contratos FLF v0.1
La plantilla humana es un instrumento de captura, no un JSON válido por sí mismo. Mapeo lateral: identity para persona/institución/red/obra/proyecto; document para fuente versionada; relation para relaciones entre entidades con fuente y fragmento; index para membresía explícita con ID y versión; security para permisos explícitos por principal, operación, finalidad y vigencia; view para manifiesto interno de composición. Rector conserva precedencia V5. No agregar campos a esquemas cerrados. Los valores literales (p. ej. grado), fechas parciales, atributos sensibles y versiones vigentes todavía no están plenamente soportados: conservarlos en registro local, sin inventar fechas o convertirlos a entidades artificiales. No utilizar el prototipo como control de acceso real. No publicar digest de vistas internas.

## Residencia candidata en RIDEG 101
Identidad y comunidad: 14/Comunidad; fuentes y obras: 13 según función; currículo: 08; gobernanza: 04; índices maestros: 00; contratos y plantilla: 07; protocolo humano–IA: 03; guías: 21; seguridad: 16; decisiones y continuidad: 18. Los originales privados quedan fuera de Git público. Verificar familias existentes antes de integrar; no crear raíces ni subcarpetas numeradas. Cada objeto mantiene una residencia canónica y referencias lógicas; registrar deuda o no aplica.

## Gates y mantenimiento
Arquitectónico: sin jerarquías paralelas, rutas cotejadas. Informático: esquemas, referencias, unicidad, ciclos y pruebas cruzadas V5. Epistemológico: fuente, fragmento, fecha, atribución y discrepancias. Humanístico: permisos, minimización, portabilidad, terceros y revisión de inferencias. Ante duda, bloquear divulgación. Una corrección se aplica al registro maestro y se regeneran vistas autorizadas. Revocar usos futuros, revisar copias y reconocer límites de retirada de Git público. Conservar formatos abiertos y registrar versión y procedencia de exportaciones.

## Estado y deuda
BioSketch permitió exploración preliminar; no se incorpora ni publica aquí. CV extenso, verificación externa, validación empírica, protección granular, proyección pública segura y compatibilidad cruzada V5 quedan pendientes. Esta entrega no autoriza integración ni publicación. Transferencia al Framework maestro requiere decisión independiente.
