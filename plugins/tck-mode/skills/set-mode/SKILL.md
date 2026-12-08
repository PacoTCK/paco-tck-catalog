---
name: set-mode
description: Elige el arnés de desarrollo de la carpeta actual (code-factory, implementer-reviewer o ninguno) instalándolo a scope project (queda en enabledPlugins de su .claude/settings.json). Úsala cuando el usuario diga "/tck-mode:set-mode code-factory", "en esta carpeta quiero el arnés SDD", "usa el arnés ligero aquí", "quita el arnés" o similar.
argument-hint: "code-factory | implementer-reviewer | ninguno"
---

1. Decide el modo a partir de lo que pide el usuario: `code-factory`, `implementer-reviewer` o `ninguno`. Si no está claro, pregunta cuál y espera.
2. Ejecuta, desde la raíz de la carpeta de trabajo:
   `python "${CLAUDE_PLUGIN_ROOT}/scripts/mode.py" <modo>`
3. Responde en una línea qué modo queda activo y que el cambio se aplica al ejecutar `/reload-plugins` o al abrir una sesión nueva. Con `code-factory`, añade que en esa sesión el arnés crea `sdd/` solo, si la carpeta no la tiene.

Solo puede haber un arnés activo por carpeta; el script desactiva el otro.
