# Sistema de Aplicaciones Laborales con IA
## CVs y Cartas de Presentación Personalizadas — Cómo Funciona

---

### 1. El Problema que Resolvemos

Las aplicaciones laborales hoy están rotas desde ambos lados:

**Para los candidatos:**
- Cada oferta laboral requiere un CV y carta de presentación a medida — las versiones genéricas se descartan
- Los sistemas ATS (Applicant Tracking Systems) rechazan el 75% de los CVs antes de que un humano los vea, simplemente porque no tienen las palabras clave correctas
- Personalizar un CV correctamente para una oferta toma 2-4 horas: analizar la descripción del puesto, identificar qué importa, reescribir los bullets, verificar calidad, formatear
- La mayoría de candidatos envía el mismo CV a todos lados (baja conversión) o se agota después de 5-10 aplicaciones

**Para reclutadores y RRHH:**
- Reciben cientos de CVs genéricos y mal formateados que no responden a los requisitos del puesto
- No pueden distinguir si un candidato encaja porque el CV no fue escrito para responder las preguntas de la oferta
- Buenos candidatos se pierden en el ruido porque sus CVs no hablan el idioma del reclutador

**El insight clave:** Un CV debería ser una *respuesta* a la descripción del puesto. Cada bullet debería demostrar que el candidato ha hecho lo que el rol requiere. Este sistema automatiza esa lógica.

---

### 2. Qué Construimos

Un pipeline impulsado por IA que toma el historial completo de un candidato y una descripción de puesto, y produce un CV y carta de presentación completamente personalizados — con cada bullet adaptado al rol específico, optimizado para ATS, y verificado en calidad antes de la entrega.

El sistema funciona sobre **Claude Code** (el asistente de IA de Anthropic) usando skills personalizados (comandos automatizados) que aplican una metodología rigurosa en cada paso.

**Números del prototipo actual:**
- 5 aplicaciones procesadas de principio a fin
- ~15-20 minutos por aplicación completa (vs. 2-4 horas manual)
- Cada entregable es único — no hay dos CVs iguales, incluso para roles similares
- Validación temprana: una aplicación recibió llamada de reclutador en días (la empresa contrató internamente, pero el CV pasó el filtro)

---

### 3. El Pipeline — Paso a Paso

El sistema sigue un pipeline estricto de 4 pasos. Cada paso produce un entregable específico, y nada avanza sin aprobación humana.

```
PASO 1               PASO 2               PASO 3            OPCIONAL
Analizar Oferta  →   Escribir Bullets  →  Ensamblar CV  →   Optimizar ATS
                                       ↘  Carta de Presentación
```

#### Paso 1: Analizar la Descripción del Puesto

**Entrada:** La oferta laboral (pegada por el candidato)

**Qué hace la IA:**
- Construye un **Perfil del Candidato Ideal** — una descripción narrativa del candidato perfecto (seniority, expertise, estilo de liderazgo, profundidad técnica, soft skills, fit cultural)
- Extrae **Requisitos Clave** — separando imprescindibles de deseables, con ubicación exacta en la oferta
- Mapea **Palabras Clave ATS** — cada keyword que el sistema de tracking buscará, agrupadas por categoría (habilidades técnicas, herramientas, metodologías, industria, soft skills)
- Ejecuta un **Análisis de Brechas** — compara el CV maestro del candidato contra la oferta para identificar:
  - **Fortalezas**: requisitos que el candidato cumple claramente (con logros específicos que lo demuestran)
  - **Brechas**: requisitos donde falta evidencia directa (con sugerencias de cómo reencuadrar)
  - **Oportunidades de Reencuadre**: experiencia existente que puede reposicionarse para encajar

**Salida:** Un documento de análisis estructurado que se convierte en el plano de todo lo que sigue.

**Checkpoint humano:** El candidato revisa el análisis y aprueba antes de continuar.

#### Paso 2: Escribir Bullets Personalizados

**Entrada:** El análisis del Paso 1 + la biblioteca completa de logros del candidato

**Qué hace la IA:**
- Para cada rol en la carrera del candidato, selecciona los logros más relevantes para ESTA oferta específica
- Reescribe cada bullet usando la **Fórmula XYZ**: Verbo de Acción → Entregable Específico → Impacto Cuantificado
- Aplica 6 principios de personalización (detallados en la Sección 4)
- Integra keywords ATS de forma natural en el lenguaje de los bullets
- Aborda brechas identificadas reencuadrando experiencia existente
- Añade anotaciones de trazabilidad: cada bullet muestra de qué logro viene, qué principios se aplicaron, y qué keywords se integraron

**Salida:** Un set completo de bullets personalizados con trazabilidad total.

**Checkpoint humano:** El candidato revisa cada bullet y puede ajustar, intercambiar o pedir cambios.

#### Paso 3: Verificación de Calidad + Ensamblaje

**Entrada:** Los bullets aprobados

**Qué hace la IA — 4 verificaciones automáticas de calidad:**

| Verificación | Qué Evalúa |
|-------------|------------|
| **Línea Recta** | ¿La carrera se lee como una progresión lógica hacia ESTE rol? |
| **Intriga** | ¿Un reclutador querría preguntar "¿cómo hiciste eso?" para cada bullet? |
| **Regla de Una Línea** | ¿Cada bullet tiene menos de ~130 caracteres? Fuerza claridad y contundencia. |
| **Verbos de Acción** | Sin verbos débiles (Asistí, Ayudé, Participé). Solo fuertes (Lideré, Desarrollé, Lancé, Construí). |

Cualquier bullet que falle una verificación se marca con una sugerencia de mejora.

Después de pasar las verificaciones, el sistema:
- Genera un **tagline** de una línea personalizado para el rol
- Ensambla el CV final en markdown
- Convierte a documento Word (.docx) con formato profesional usando un motor de formateo personalizado

**Salida:** CV final en markdown y .docx.

**Checkpoint humano:** El candidato revisa antes de enviar.

#### Opcional: Generación de Carta de Presentación

**Entrada:** Los bullets aprobados + análisis + motivación personal del candidato

**Qué hace la IA:**
- Pregunta al candidato por su motivación personal y conexión con la empresa
- Escribe una carta de 4 párrafos donde **cada oración tiene un propósito definido**:
  - Párrafo 1 (El Gancho): Identidad + diferenciador, prueba principal con métricas, observación específica del producto de la empresa
  - Párrafo 2 (Profundización): Experiencia más relevante, qué se entregó, metodología, puente a requisitos de la oferta
  - Párrafo 3 (Liderazgo): Estilo de liderazgo, prueba de un rol DIFERENTE, toolkit/frameworks
  - Párrafo 4 (Cierre): Valor para la empresa, agradecimiento, cierre con visión a futuro
- Máximo estricto: 450 palabras
- Todas las afirmaciones deben trazarse a logros reales — sin fabricación

**Salida:** Carta en markdown y .docx.

#### Opcional: Optimización ATS

Después de pasar el CV por un verificador ATS externo, el candidato puede pegar las keywords faltantes al sistema. La IA las integra en bullets existentes sin romper la calidad — o marca explícitamente las keywords que no se pueden añadir honestamente.

---

### 4. El Motor de Personalización — Por Qué Cada Resultado Es Único

El sistema no solo intercambia keywords. Aplica 6 principios de personalización respaldados por investigación en cada paso:

| # | Principio | Qué Hace | Ejemplo |
|---|-----------|----------|---------|
| P1 | **Reencuadrar Experiencia** | Presenta el trabajo pasado en términos que el rol objetivo valora | "Construí un pipeline de datos" → "Lancé un producto de analytics impulsado por IA" (mismo proyecto, diferente framing para un rol de PM de IA) |
| P2 | **Línea Recta** | La carrera se lee como una progresión lógica hacia este rol | Experiencia como cofundador se posiciona como "ownership completo del ciclo de vida del producto" |
| P3 | **Personalizar Cada Bullet** | Reflejar la terminología y prioridades de la oferta | Si la oferta dice "own discovery and delivery," los bullets usan esas palabras exactas |
| P4 | **Keywords ATS** | Integrar frases exactas de la oferta | Términos técnicos, metodologías, herramientas — integrados naturalmente, no forzados |
| P5 | **Intriga** | Dar suficiente detalle para generar curiosidad | "Lancé 3 iteraciones de plataforma en 3 semanas" — el lector quiere saber cómo |
| P6 | **Voltear Debilidades** | Reencuadrar brechas como fortalezas | Sin experiencia en healthcare → "Lideré discovery on-site en HQ del cliente, integrándome en departamentos para mapear workflows complejos" |

**El resultado:** Dos CVs del mismo candidato aplicando a empresas diferentes tendrán bullets distintos, diferente énfasis, diferente densidad de keywords, y diferentes narrativas de carrera — aunque partan del mismo material fuente.

---

### 5. El CV Maestro — La Base de Conocimiento

En el corazón del sistema hay una **Biblioteca Maestra de Logros** — un documento comprehensivo con cada logro de cada rol en la carrera del candidato, con contexto enriquecido:

- Logros crudos con métricas y alcance
- Narrativas contextuales explicando la historia detrás de cada logro
- Agrupados por rol y subcategoría (ej: "Visión y Estrategia," "Discovery e Investigación," "Entrega")

Esta biblioteca maestra **nunca es modificada** por el pipeline de aplicaciones. Es una base de conocimiento de solo lectura de la cual la IA selecciona y personaliza por aplicación.

Es como un guardarropa: el CV maestro contiene toda la ropa. Cada aplicación es un outfit diferente ensamblado para una ocasión específica.

---

### 6. Salvaguardas de Calidad

El sistema tiene múltiples capas asegurando la calidad:

1. **Paradas obligatorias** — Cada paso requiere aprobación humana para continuar. No hay encadenamiento automático.
2. **Trazabilidad** — Cada bullet en el resultado se traza a un logro real. Sin fabricación.
3. **4 verificaciones automáticas** — Línea Recta, Intriga, Regla de Una Línea, Fuerza de Verbos.
4. **Formato forzado** — La estructura de la Fórmula XYZ se aplica en cada bullet.
5. **Límites de palabras** — Las cartas de presentación tienen un máximo estricto de 450 palabras.
6. **Mapeo de propósito por oración** — Cada oración en la carta tiene un propósito definido. Sin relleno.
7. **Verificaciones cruzadas** — Las afirmaciones de la carta deben ser consistentes con los bullets del CV.
8. **Seguimiento de brechas** — El sistema muestra explícitamente qué brechas se abordaron y cómo.

---

### 7. Arquitectura Técnica (Simplificada)

```
┌───────────────────────────────────────────────┐
│         ESPACIO DE TRABAJO DEL CANDIDATO      │
│                                               │
│  Biblioteca Maestra de Logros (solo lectura)  │
│  Guía de Principios y Formato                 │
│  Línea de Tiempo y Contexto de Carrera        │
└──────────────────┬────────────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────────────┐
│          MOTOR DE IA (Claude Code)            │
│                                               │
│  5 Skills Personalizados:                     │
│  • /new-application  — Análisis de oferta     │
│  • /write-bullets    — Personalización        │
│  • /create-cv        — Calidad + ensamblaje   │
│  • /create-cover-letter — Carta               │
│  • /ats-optimize     — Integración keywords   │
│                                               │
│  + Dashboard (/cv) para seguimiento           │
└──────────────────┬────────────────────────────┘
                   │
                   ▼
┌───────────────────────────────────────────────┐
│         RESULTADO POR APLICACIÓN              │
│                                               │
│  jd.md          — Oferta guardada             │
│  analysis.md    — Análisis profundo           │
│  bullets.md     — Bullets personalizados      │
│  cv.md          — CV final (markdown)         │
│  cv.docx        — Documento Word estilizado   │
│  cover_letter   — Carta personalizada         │
│  status.json    — Seguimiento de aplicación   │
└───────────────────────────────────────────────┘
```

El sistema también incluye scripts en Python que convierten el markdown en documentos Word con formato profesional — con fuentes, colores, espaciado y diseño que siguen una plantilla probada.

---

### 8. Ejemplo Real — Mismo Candidato, Diferentes Resultados

Para ilustrar la personalización, así es como la misma experiencia produce bullets diferentes para roles distintos:

**Logro fuente (del CV Maestro):**
> "Lideré discovery on-site de 4 días en oficina de IPEM París, mapeando workflows en 3 departamentos"

**Para un rol de Product Manager de IA (Kaiko — IA Clínica):**
> "Led on-site discovery at client's Paris HQ, embedding across departments to map complex workflows and validate AI opportunities"
> *(Reencuadrado para: entornos complejos, validación de IA, discovery embebido)*

**Para un rol de Product de Datos:**
> "Led on-site discovery at client's Paris HQ, mapping cross-departmental data workflows to identify product opportunities"
> *(Reencuadrado para: workflows de datos, cross-departamental, identificación de oportunidades)*

Misma experiencia real. Diferente framing. Diferentes keywords. Ambos honestos. Ambos optimizados para el rol específico.

---

### 9. Dónde la Experiencia de RRHH Transformaría Este Sistema

El sistema actual fue construido por un product manager (el propio candidato) con investigación de metodologías de AI. Funciona — pero está construido desde la perspectiva del candidato. **Un profesional de RRHH con experiencia añadiría la mitad que falta: la perspectiva del reclutador.**

Áreas específicas donde la experiencia en RRHH sería invaluable:

#### A. Validación de las Verificaciones de Calidad
- ¿Nuestras 4 verificaciones son las correctas? ¿Qué buscan los reclutadores realmente en los primeros 6 segundos?
- ¿Qué hace que un reclutador deje de hacer scroll y lea un bullet cuidadosamente?
- ¿Hay anti-patrones que estamos pasando por alto — cosas que activan un "no" automático?

#### B. Inteligencia ATS
- ¿Cómo parsean y rankean realmente los sistemas ATS? (Nuestra integración de keywords está basada en investigación, pero el comportamiento real de los ATS puede diferir)
- ¿Cuál es la densidad óptima de keywords antes de que se sienta forzado?
- ¿Diferentes ATS (Greenhouse, Lever, Workday, SAP SuccessFactors) tienen comportamientos distintos?

#### C. Efectividad de la Carta de Presentación
- ¿Nuestra estructura de 4 párrafos coincide con lo que funciona para los reclutadores?
- ¿450 palabras es la extensión correcta? ¿Los reclutadores leen las cartas? ¿Cuándo importan más?
- ¿Qué tono funciona mejor en diferentes industrias?

#### D. Psicología del Reclutador y Patrones de Decisión
- ¿Cuál es el árbol de decisión real que sigue un reclutador al filtrar?
- ¿Cuánto importa el formato vs. el contenido?
- ¿Qué rol juegan los taglines? ¿Funcionan o se saltan?
- ¿Cómo se filtran diferente los roles senior vs. junior?

#### E. Reglas por Industria
- Diferentes industrias tienen diferentes convenciones de CV (finanzas vs. tech vs. FMCG vs. consultoría)
- Ciertos roles esperan ciertas estructuras o énfasis
- Diferencias internacionales en expectativas de CV (EEUU vs. Europa vs. UK vs. LATAM)

#### F. Precisión del Análisis de Brechas
- ¿Nuestras estrategias de "volteo" (P6) son realmente convincentes, o los reclutadores las detectan?
- ¿Qué brechas son verdaderamente descalificantes vs. cuáles no importan en la práctica?
- ¿Cuánto influye realmente el lenguaje de "fit cultural" en el filtro?

#### G. Escalabilidad a Diferentes Perfiles
- El sistema actual está construido para un PM senior. ¿Cómo debería cambiar para:
  - Candidatos junior con experiencia limitada?
  - Cambios de carrera (ej: ingeniero → PM)?
  - Candidatos con brechas laborales?
  - Backgrounds no tradicionales?

---

### 10. La Visión del Producto

Hoy es un prototipo funcional para un candidato. Pero la arquitectura está diseñada para escalar:

**Lo que existe hoy:**
- Un pipeline completo desde oferta → CV + carta personalizados
- 6 principios de personalización respaldados por investigación codificados en la IA
- Verificaciones de calidad que aseguran formato, claridad y honestidad
- Generación de documentos (markdown → .docx estilizado)
- Dashboard de seguimiento de aplicaciones

**Lo que podría ser un producto:**
- Una plataforma SaaS donde cualquier candidato sube su historial una vez
- Pegar un link de oferta, recibir un CV y carta completamente personalizados en minutos
- Scoring ATS incorporado antes del envío
- Analytics: qué versiones de bullets generan más entrevistas
- Funcionalidades del lado del reclutador: ayudar a empresas a entender qué hace que las aplicaciones destaquen
- Soporte multi-idioma para aplicaciones internacionales
- Plantillas y reglas por industria validadas por profesionales de RRHH

**La ventaja competitiva:** No es solo IA generando texto. Es una metodología estructurada (6 principios, 4 verificaciones de calidad, mapeo de propósito por oración) que asegura consistencia y calidad a escala. La capa de experiencia en RRHH lo haría defendible — conocimiento real de reclutadores que los competidores no pueden replicar fácilmente.

---

### 11. Resumen

| Aspecto | Cómo Lo Manejamos |
|---------|-------------------|
| **Personalización** | 6 principios aplicados a cada bullet; cada CV es único para la oferta |
| **Optimización ATS** | Keywords extraídos de la oferta e integrados naturalmente en los bullets |
| **Control de Calidad** | 4 verificaciones automáticas + aprobación humana en cada paso |
| **Honestidad** | Cada afirmación se traza a experiencia real; sin fabricación |
| **Velocidad** | ~15-20 min por aplicación vs. 2-4 horas manual |
| **Consistencia** | Formato forzado (fórmula XYZ), guía de estilo, y verificaciones de calidad |
| **Seguimiento** | Dashboard mostrando todas las aplicaciones y su estado |

El sistema demuestra que la IA puede producir aplicaciones laborales genuinamente personalizadas y de alta calidad — no plantillas genéricas con keywords intercambiados. Con experiencia de RRHH guiando la metodología, esto podría convertirse en un producto que transforme cómo las personas aplican a trabajos.

---

*Construido con Claude Code (Anthropic) — Febrero 2026*
