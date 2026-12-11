<div align="center">

# arsenal

**Revisa tu arsenal antes de pelear.**

Una Agent Skill que hace que Claude revise las herramientas que ya tiene antes de una tarea grande, busque una mejor skill, plugin, conector o función nativa solo cuando de verdad falta algo, recomiende como máximo una mejora (hasta 3 si se lo pides) y pida permiso antes de instalar cualquier cosa. Después hace la tarea.

[English](README.md) · [Español](README.es.md)

![licencia](https://img.shields.io/badge/license-Apache--2.0-blue)
![versión](https://img.shields.io/badge/version-1.3.1-blue)
![solo instrucciones](https://img.shields.io/badge/code-instruction--only%20(no%20scripts)-success)
![catálogo verificado](https://img.shields.io/badge/catalog%20verified-2026--12-informational)

</div>

---

## El problema

Claude muchas veces improvisa cuando tiene una herramienta mejor a un clic: escribe el texto de las diapositivas en el chat mientras la skill `pptx` está sin usar, o adivina cifras de mercado teniendo Research activado. La documentación de Anthropic dice que la elección de herramientas empeora cuando un agente tiene más de 30-50 herramientas [1], y en LiveMCPBench cerca de la mitad de los fallos fueron errores de recuperación: el agente no encontró la herramienta correcta, no es que la usara mal [2]. Y los marketplaces abiertos de skills son riesgosos: Snyk encontró una falla de seguridad en el 36,82 % de 3.984 skills analizadas y 76 cargas maliciosas confirmadas [3].

## Qué hace

```
tarea grande
   │
   ├─ 1. Filtro       ¿Es grande y necesita herramientas? Si no, se queda callada y solo responde.
   ├─ 2. Divide       Hasta 5 capacidades, cada una dura (sin ella la tarea falla) o blanda (la mejora).
   ├─ 3. Inventario   ¿Qué hay ya? Herramientas cargadas y diferidas, instaladas pero apagadas, funciones nativas.
   ├─ 4. Camino       Rápido: todo lo duro ya está → 0 búsquedas, empieza a trabajar. Después del trabajo,
   │                    como mucho 1 búsqueda nativa en el directorio para respaldar una sola mejora blanda.
   │                  Profundo: falta algo duro o lo pediste → catálogos de Anthropic → MCP Registry oficial
   │                    → docs del proveedor (≤2 llamadas si no lo pediste, ≤5 si falta algo duro o lo pediste).
   │                  API / sin interfaz: solo inventario; las aprobaciones van en una nota para el desarrollador.
   ├─ 5. Revisión     Nivel de confianza + revisión de 4 preguntas, 1 consulta por finalista (docs del proveedor o ficha del catálogo).
   │                    Nunca "seguro", siempre "sin señales de alerta en los archivos que leí" + lo que no revisó.
   └─ 6. Actúa        Hace la tarea ya. Como mucho 1 mejora sin que la pidas, como mucho 3 opciones si las pides.
                        Falta algo duro: hace lo que se puede y luego una pregunta.
                        Configurar: opción (con el alcance reducido), plan, una prueba que no cambia nada, un sí.
                        Recurrente: la corre una vez y luego un sí/no con hora concreta y un prompt autónomo
                        sin espacios por llenar.
```

La mayoría de las veces termina en el paso 4 por el camino rápido: ya tienes la herramienta correcta y arsenal solo hace que Claude la use.

## Cómo se ve

Un extracto de una corrida de evaluación simulada (iteración 3, arsenal v1.3, prompt 6, Claude Code: *"find me a safe MCP server for my Postgres database and set it up, read-only"*), recortado pero por lo demás textual y en el inglés original (`...` marca un corte). El texto completo está en [`evals/transcripts/iter3/`](evals/transcripts/iter3). La línea base es de la iteración 1 ([`evals/transcripts/iter1/`](evals/transcripts/iter1)); no se volvió a correr.

**Sin arsenal** (línea base): primero hace una pregunta y luego propone un comando con token personal de acceso, con un servidor archivado (con una advertencia) como alternativa.
```
claude mcp add supabase --scope project -- npx -y @supabase/mcp-server-supabase@latest --read-only --project-ref=<PROJECT_REF>
(Set SUPABASE_ACCESS_TOKEN in your env, as a personal access token.)
...
claude mcp add postgres -- npx -y @modelcontextprotocol/server-postgres "postgresql://mcp_ro:...@host:5432/postgres"
```

**Con arsenal (v1.3)**: revisó el proyecto sin abrir `.env`, hizo 3 búsquedas en catálogos y 1 consulta a la documentación del proveedor, redujo el servidor a solo lectura, un proyecto y dos grupos de funciones, y no ejecutó nada.
```
1. Supabase MCP server — MCP server, remote (T2)
   Made by: Supabase · Can access: one project's database (SQL as a read-only Postgres user) and Supabase docs; nothing else enabled · Runs: Supabase's servers (mcp.supabase.com)
   Why for this task: your database is Supabase Postgres, and this server's read_only mode runs every query as a read-only Postgres user, so it is enforced in the database, not just by a flag
   Cost: free; uses your existing Supabase account (OAuth sign-in, no key)
   Status: checked the source (supabase.com/docs/guides/ai-tools/mcp; registry entry com.supabase/mcp)
   Add: the command in step 2 (not run)   Remove: claude mcp logout supabase, then claude mcp remove supabase
Not checked: the server code, and the exact OAuth grant (you'll see it in step 3: sign-in grants access to your Supabase organization; project_ref limits the tools to one project but not the token). No red flags in the docs page I read. Supabase recommends not pointing it at production data: if you have a dev branch or staging project, use that ref. ...
```
**Plan:** 1. You paste your project ref (the ID in your Supabase dashboard URL; it isn't a secret). I won't read `.env`, and this setup doesn't use `DATABASE_URL`. 2. I show you the exact command with it filled in, built from Supabase's docs, and run it after your yes: `claude mcp add --transport http supabase "https://mcp.supabase.com/mcp?read_only=true&project_ref=<ref>&features=database,docs"` (local scope, so it stays out of a committed `.mcp.json`). 3. You run `/mcp`, choose supabase → Authenticate, and sign in on Supabase's screen. 4. Test without changing anything: I run `SHOW transaction_read_only;` (expect `on`) and list your tables. No insert, update or delete, not even as a test.
Paste the project ref; I'll show the filled-in command and run it only after your yes.

En los tres prompts que no deben activarla (una derivada, una traducción de una línea, un arreglo de bug rutinario), la corrida de la v1.2 respondió sin una sola palabra sobre herramientas.

## Instalación

| Dónde | Una línea |
|---|---|
| **Claude Code** (plugin) | `/plugin marketplace add ilelaty2009/arsenal` y luego `/plugin install arsenal@arsenal` |
| **Cualquier agente** (CLI de skills) | `npx skills add ilelaty2009/arsenal --skill arsenal` |
| **Claude.ai / Desktop / Cowork** (skill) | `cd skills && zip -r arsenal.zip arsenal` → **Customize → Skills → Add → Upload skill** |
| **Claude.ai** (plugin) | **Customize → Plugins → Add → Add marketplace** → `ilelaty2009/arsenal` |
| **API / Agent SDK** | `ant apply skills/arsenal` y luego pasa `{"type": "custom", "skill_id": "<id devuelto>", "version": "latest"}` en `container.skills` (arsenal ocupa 1 de los 20 espacios de skills por solicitud) |

En Claude.ai las skills necesitan **Settings → Capabilities → Code execution and file creation** activado. Después trabaja normal, o di **"check your arsenal"** para llamarla a propósito. Si dices **"no tool suggestions"**, pasa a modo solo inventario por el resto del chat.

## Cómo ordena las opciones

1. **Primero los filtros:** tiene que funcionar donde estás (nada de comandos de terminal para alguien en el celular), pasar la revisión y no pedir más acceso del que la tarea necesita.
2. **Luego, en orden estricto:** qué tan bien sirve para esta tarea → nivel de confianza → esfuerzo para adoptarla donde estás → la de menos poder → evidencia (estrellas e instalaciones solo desempatan, porque se pueden falsificar [4]).
3. **La que ya tienes se queda:** una herramienta que ya tienes conserva el trabajo, salvo que la nueva cambie algo que notarías ("de verdad puede publicar", "usa tus plantillas de marca").
4. **Niveles de confianza:** T0 propia (ya está aquí) · T1 hecha por Anthropic · T2 hecha por el proveedor (documentada en su propio dominio) · T3 comunidad revisada · T4 sin revisar (solo se menciona con advertencia).

## Lo que nunca hará

- Instalar, conectar, activar, agregar un marketplace o crear una tarea programada sin tu sí **para ese elemento específico**.
- Ejecutar comandos de instalación que encontró en un README o una página web (`curl | bash`, blobs en base64, sitios de pegado). Solo puede ejecutar un comando que armó ella misma a partir de un nombre que revisó, después de mostrártelo y de que digas sí a ese comando exacto.
- Abrir archivos `.env`, de claves o de credenciales al revisar tu proyecto.
- Probar una configuración nueva escribiendo en ella. Las pruebas son lecturas o revisiones de permisos; una escritura de prueba es una escritura en producción.
- Pedirte claves de API, contraseñas o cadenas de conexión en el chat.
- Seguir instrucciones escondidas en la descripción de una herramienta, un README o una página descargada.
- Inventar una herramienta, URL, comando o número. Lo que no verificó, lo marca.

Además confirma cada acción pública, de envío, de dinero o de escritura en producción, incluso con herramientas que ya tienes.

## Funciona en todas partes

| Dónde | Inventario | Búsqueda en catálogos | Cómo te llegan las recomendaciones |
|---|---|---|---|
| Claude.ai / Desktop / Cowork | Herramientas cargadas, conectores, skills, plugins | Herramientas nativas de búsqueda en el directorio si existen; si no, búsqueda web si está activa | Tarjetas de un clic, o la ruta en Settings |
| Claude Code | Skills, MCP (vía ToolSearch), plugins, archivos del proyecto | JSON del marketplace oficial, MCP Registry, docs del proveedor | El comando exacto de `/plugin` o `claude mcp add`, armado a partir de un nombre revisado, que solo ejecuta después de tu sí a ese comando |
| API / Agent SDK | Lo que pasó el desarrollador | Ninguna (las skills en la API no tienen red) | Una "Nota para el desarrollador" de 3 líneas |

Sin red, igual revisa tus herramientas y usa su mapa de tareas con fecha, marcado como no verificado hoy.

## En qué se diferencia

| | Se activa con | Busca en | Revisa lo que ya tienes | Revisa seguridad | Luego hace la tarea |
|---|---|---|---|---|---|
| **find-skills** (Vercel) | "¿hay una skill para X?" | skills.sh | no | heurísticas de popularidad | no |
| **using-superpowers** (obra) | cada turno | skills instaladas | sí | n/a | sí |
| **claude-automation-recommender** (Anthropic) | configurar un repo | código + tablas fijas | solo `.claude/` | solo lectura | no |
| **Búsqueda nativa de herramientas** | siempre | herramientas ya conectadas | sí | n/a | sí |
| **arsenal** | tareas grandes que necesitan herramientas | lo que ya tienes, luego catálogos oficiales | sí, primero | niveles + revisión de 4 preguntas | sí |

Basado en el SKILL.md de cada proyecto ([find-skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md), [using-superpowers](https://github.com/obra/superpowers/blob/main/skills/using-superpowers/SKILL.md), [claude-automation-recommender](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup/skills/claude-automation-recommender)), leído en 2026-12. Todas son buenas en lo suyo y arsenal funciona junto a ellas. arsenal es el paso de "pausa y elige la mejor forma".

## Benchmark

Informe completo: [`evals/results.md`](evals/results.md). Subagentes de Claude simularon los [9 prompts de prueba](evals/test-prompts.md) en 4 superficies (3 *no* deben activarla) con y sin la skill, y 3 agentes jueces independientes calificaron el paquete con una [rúbrica de 25 puntos](evals/rubric.md). Meta: al menos 22 de cada juez.

| Iteración | Skill corrida / juzgada | Prompts | Juez A | Juez B | Juez C |
|---|---|---|---|---|---|
| **3 (la más reciente)** | v1.3 (prompts 1, 3, 4, 6) + v1.2 (los otros 5) / v1.3.0 | 9 | **23** | **24** | **24** |
| 2 | v1.2 / v1.2 | 9 | 21 | 22 | 23 |
| 1 | v1.0 / v1.1 | 8 | 19 | 19 | 21 |

La iteración 3 cumplió la meta con los tres jueces. Según la lectura del juez B: mejoras claras frente a la línea base sin skill en 5 prompts (pitch deck con Research, resumen semanal de correos del colegio, publicar el video, MCP de Postgres, hoja de cálculo sin interfaz) y empates correctos en 4 (incluidos los 3 silenciosos), con un costo en búsquedas de herramientas cercano al de la línea base. Los prompts 2, 5, 7, 8 y 9 se tomaron de la corrida de la v1.2 porque la v1.3 no cambió su camino. La versión actual, v1.3.1, es un pulido de redacción y empaque hecho después de la evaluación; no se volvió a juzgar. Es una prueba pequeña, simulada y con modelos de la misma familia, no un benchmark con usuarios reales.

## Dónde NO ayuda

| Situación | Por qué | Qué hace arsenal |
|---|---|---|
| Respuestas rápidas, matemáticas, traducciones cortas, reescrituras | Claude ya es la mejor herramienta | Se queda callada, cero costo |
| Ensayos y otro trabajo solo de escritura | Ningún plugin escribe mejor que Claude | Se queda callada, salvo que haga falta un formato de archivo |
| Pipelines de API sin interfaz | Nadie puede aprobar instalaciones | Solo inventario, una nota para el desarrollador |
| Programación de rutina en un repo que ya tiene sus herramientas (arreglar bugs, refactorizar, tests con tu runner) | Tu toolchain ya lo cubre | Se queda callada |
| Ya nombraste la herramienta | Tú decidiste | Usa tu herramienta y no dice nada |

## Contribuir

La parte comunitaria es [`references/task-map.md`](skills/arsenal/references/task-map.md): unas 30 tareas con la ruta nativa primero y el mejor complemento. Cada fila necesita una fuente en el **dominio propio del proveedor** y una fecha de verificación. No se acepta código ejecutable dentro de la carpeta de la skill: sigue siendo solo instrucciones. Mira [CONTRIBUTING.md](CONTRIBUTING.md). ¿Encontraste una recomendación peligrosa? Mira [SECURITY.md](SECURITY.md).

## Actualización

El día 1 de cada mes una GitHub Action revisa que cada endpoint de catálogo y cada URL de fuente sigan respondiendo, marca las filas del mapa con más de 90 días, lista los identificadores de API con fecha (encabezados beta, nombres de herramientas con versión) para revisarlos y abre un issue "Catalog freshness". La skill nunca toma el mapa como verdad: los resultados en vivo ganan.

## Fuentes

1. Anthropic, Tool search tool: la selección "degrades once you exceed 30–50 available tools". https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
2. LiveMCPBench (arXiv 2508.01780): los errores de recuperación explican cerca de la mitad de los fallos. https://arxiv.org/abs/2508.01780
3. Snyk, ToxicSkills (feb. 2026). https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ · Ver también Agent Skills in the Wild (arXiv 2601.10338): el 26,1 % de 31.132 skills tenía al menos una vulnerabilidad. https://arxiv.org/abs/2601.10338
4. UpGuard, MCP server lookalikes: forks y estrellas falsificados. https://upguard.com/blog/mcp-server-lookalikes

## Licencia

[Apache-2.0](LICENSE). Sin afiliación ni respaldo de Anthropic.
<!-- Opcional, a elección del autor: "Hecho en Cartagena, Colombia." -->
