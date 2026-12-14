# Registro longitudinal de deuda MC-EG-PR
**Corte:** 2026-12-14 · **Carril:** MC-EG-PR (alias provisional) · **Estado:** candidato F.3 para AHE.

Complementa, no reemplaza, [deuda FLF v0.1](https://github.com/ricardojuanmorales/rideg-101/blob/3aeaeb491d83ce566867022cb5b4b73076e2e17a/20_MANTENIMIENTO_Y_EVOLUCION/Deuda_Tecnica/Deuda_FLF_v0_1.md). Responsable de decisiones: autoridad humana del proyecto; ejecución técnica bajo autorización. Sin plazos artificiales.

| ID / prioridad | Estado | Reactivación y criterio de pago |
|---|---|---|
| D01–D04 / resuelta | Pagada | Integridad, referencias fijadas, índice y 15 pruebas F.1 |
| D06 / resuelta | Pagada | AHE consolidada y publicación PR #23 |
| D05 / técnica | Parcial | 7 pruebas de coexistencia superadas; implementar y probar adaptadores TypeScript V5 solo si necesidad demostrada |
| D07 / inmediata | Parcial | PR #23 merged; cerrar al verificar merge F.3 y reentrada accesible |
| D10 / inmediata | Preparada | Verificar enlaces desde README e índice general y registro posterior a AHE/merge F.3 |
| D08a / crítica antes de datos privados | Diferida, bloqueante | Implementar autenticación, atributos y metadatos granulares, permisos efectivos, protección contra inferencia, versionado/revocación; revisión de seguridad con casos adversos antes de uso real |
| D08b / técnica | Diferida | Resolución de versiones, reconciliación IDs, valores literales, fechas parciales, escalamiento; pruebas justificadas por casos reales |
| D09a / documental | Diferida | CV extenso, cotejo de fuentes externas y perfil autorizado; custodia privada fuera de Git |
| D09b / empírica | Diferida | Validar protocolo con colegas y documentar hallazgos y límites; no inferir afiliaciones |
| D09c / investigativa | Siguiente ciclo | Recibir corpus, formular primera propuesta, revisar con investigador; invitación a colaboradores independiente |
| D09d / evolutiva | Diferida | Transferencia al Framework maestro solo tras evidencia y decisión independiente |
| F3-01 / gobernanza | Pendiente | AHE exacta del lote F.3, PR, revisión y merge; verificar main |
| F3-02 / continuidad | Pendiente | Confirmar referencias finales y dejar primer y prompt recuperables; reconciliar estados por evento posterior |

**Regla:** ninguna deuda diferida bloquea la lectura de fuentes autorizadas. D08a bloquea tratamiento privado real mediante el prototipo, no la custodia local segura. Cada nueva fuente o versión registra deuda de referencia o no aplica; crítica antes de avanzar, importante al cierre de bloque, restante al cierre de sesión. No confundir deuda preparada con deuda efectivamente pagada en GitHub.
