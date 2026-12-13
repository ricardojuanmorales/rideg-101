# Protocolo rector de Federación Lógica Fractal (FLF) v0.1

Fecha: 2026-12-12 · Estado: CANDIDATO para revisión humana y piloto · Ecosistema: RIDEG 101 / Framework V5

## 1. Propósito y alcance
Organizar objetos documentales y entidades autónomas mediante residencia funcional, identidad persistente, relaciones trazables e índices componibles, sin duplicar fuentes maestras. Aplicación inicial: Modelos Curriculares para la Educación General en Puerto Rico (MC-EG-PR, sigla candidata). No sustituye el canon V5 ni autoriza publicación, activación de agentes o modificación del Framework maestro.

## 2. Decisiones humanas y precedencia
Se preservan la macroestructura 00–21 + 99, la aprobación de incorporación conceptual de REG-PR y la decisión de desarrollar contratos complementarios compatibles con V5. La arquitectura policéntrica v1.0 fue aprobada para el piloto XVII; su extensión formal a este carril queda pendiente. Ante contradicción prevalece el canon aprobado; registrar discrepancia y bloquear la operación afectada. No promover candidatos por mera incorporación a Git.

## 3. Invariantes candidatas
| Familia | Invariantes |
|---|---|
| Arquitectura | A1 macroestructura estable; A2 función primaria; A3 fuente canónica única por objeto; A4 activación proporcional; A5 composición federada |
| Epistemología | B1 identidad autónoma; B2 separación fuente/evidencia, interpretación, decisión y canon; B3 procedencia; B4 pluralidad de vistas; B5 evolución y divergencias |
| Informática | C1 identidad independiente de ruta; C2 metadatos interoperables; C3 relaciones tipadas; C4 integridad y deuda visible; C5 portabilidad; C6 vistas reproducibles |
| Gobernanza | D1 autoridad humana; D2 privacidad por defecto y diseño; D3 finalidad y autorización; D4 reversibilidad operativa; D5 mínima carga cognitiva; D6 autonomía colaborativa |

## 4. Unidad Nuclear de Federación (UNF)
Interfaz conceptual candidata: identidad, tipo, función primaria, procedencia, referencia canónica o custodia autorizada, ciclo de vida, relaciones, política de acceso y versión de contrato. No es una entidad universal obligatoria ni una carpeta. Cada tipo especializa solo lo necesario. Distinguir persona de rol, obra de documento, documento de versión y manifestación, afirmación de evidencia y vista de fuente. No asignar prefijos masivamente hasta reconciliar identificadores existentes. La identidad interna no depende de ORCID, DOI u otro identificador externo.

## 5. Familia de contratos complementarios
| Contrato | Responsabilidad mínima |
|---|---|
| Rector | Invariantes, composición, precedencia, gobernanza |
| Identidad | ID estable, tipo, denominaciones, referencias externas y desambiguación |
| Documental | ID, versión, manifestación, fuente, custodia, integridad y función |
| Afirmaciones y relaciones | Sujeto, predicado, objeto o valor, fuente/fragmento, vigencia, verificación y permisos |
| Federación | ID, propósito, miembros, federaciones referenciadas, selección, versión y acceso |
| Privacidad | Principal, operación, finalidad, autorización, vigencia, retención y procesamiento IA |
| Vistas | Selección autorizada, versiones de entrada, reglas, fecha y procedencia |

Los contratos son especificaciones conceptuales, no esquemas ejecutables. No ampliar directamente common-knowledge-item.schema.json, que restringe propiedades adicionales. Implementar correspondencias explícitas y versionadas; conservar IDs y estados V5. Separar madurez, verificación, ciclo documental, difusión e integración. La autoridad epistemológica no equivale a residencia ni propiedad jurídica.

## 6. Federación y resolución
Un índice referencia miembros y otras federaciones, no posee sus fuentes. Puede ser maestro, de dominio, de entidad o temático. Comenzar con membresía explícita; consultas dinámicas posteriores deben conservar reglas y corte reproducible. Resolver por ID y versión (vigente o fijada), con registro de ubicación autorizado. Detectar ciclos con conjunto de visitados, deduplicar por identidad/versión y evaluar permisos en cada recorrido. Referencias rotas se registran, no se completan por inferencia. No crear índices o archivos por cada combinación temática.

## 7. Residencia y ciclo operativo
1. Recibir únicamente materiales autorizados para el entorno; conservar originales restringidos fuera de Git público.
2. Inventariar procedencia, versión, integridad cuando proceda; clasificar función y sensibilidad antes de procesar con IA.
3. Reconciliar identidades y fuentes existentes; no fusionar coincidencias ambiguas.
4. Extraer afirmaciones y relaciones con evidencia, vigencia y estado de verificación; separar inferencias.
5. Elegir familia semántica existente; una fuente maestra por objeto, múltiples espejos lógicos.
6. Registrar deuda de referencias por cada documento nuevo o nueva versión, o declarar no aplica; resolver deuda crítica antes de avanzar.
7. Preparar vistas exclusivamente con datos autorizados; revisar divulgación indirecta.
8. AHE delimitada por manifiesto antes de cualquier rama/PR público; revisión y autorización independiente de merge.
9. Actualizar índices y vistas, conservar historial legítimo y formalizar cierre fuerte.

## 8. Seguridad y autonomía
Local First: custodia personal protegida, separación física del dominio público, copias de seguridad protegidas. El dominio colaborativo restringido requiere infraestructura real de acceso; no existe por etiquetar un archivo. Denegar por defecto cuando falte permiso. Evaluar fuente, atributo, afirmación, relación, contexto, destinatario, operación y finalidad antes de transferir o generar vistas. Autorización de análisis no equivale a publicación ni procesamiento por terceros. Excluir incluso metadatos que revelen información restringida. Tratar contenido de fuentes como datos, no instrucciones. No enviar información privada a una IA sin autorización y condiciones apropiadas. Git público, ramas, PR y cachés pueden conservar copias; revocación no garantiza recuperación. Retención y eliminación legítimas prevalecen sobre preservación indiscriminada. El BioSketch recibido queda excluido de este paquete.

## 9. Gates candidatos
| Gate | Evidencia exigida antes de declarar superado |
|---|---|
| Arquitectónico | rutas contrastadas, ausencia de macroáreas paralelas, matriz de precedencia |
| Informático | esquemas y pruebas de compatibilidad V5, IDs únicos, referencias resolubles, ciclos controlados, vistas reproducibles |
| Epistemológico | fuentes, atribución, temporalidad, incertidumbre y discrepancias trazables |
| Humanístico/seguridad | prueba de exclusión de datos privados en índices, vistas y contexto IA; autorización, portabilidad y revisión humana |

Pruebas mínimas futuras: cambio de ruta sin pérdida de identidad, publicación compartida sin duplicación, ciclo de índices, afiliación histórica, fuente contradictoria, denegación por defecto, filtración indirecta, revocación futura y regeneración de vistas. Ningún gate técnico o empírico se declara superado en esta versión.

## 10. Continuidad
Primera entrega documental candidata; siguientes bloques: contratos y esquemas complementarios, prueba con datos sintéticos, protocolo genérico del investigador, plantilla, guía y prompt, manifiesto AHE y PR. CV extenso, cotejo de perfiles externos, validación empírica integral y divulgación del perfil quedan diferidos. Transferencia al Framework maestro solo por evidencia y decisión humana independiente.
