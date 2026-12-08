# paco-tck-catalog

Catálogo de plugins de Claude Code de PacoTCK. Cada plugin vive en su propio repo; este repo solo los lista, salvo `mode`, que vive aquí.

| Plugin | Qué hace | Repo |
|---|---|---|
| `jarvis` | Skills `claude-architect` y `eval-builder` con sus wikis | [PacoTCK/Jarvis](https://github.com/PacoTCK/Jarvis) (`brain/`) |
| `code-factory` | Arnés SDD: ciclo de 7 fases, subagentes, gates y guard | [PacoTCK/data-eng-harness-v2](https://github.com/PacoTCK/data-eng-harness-v2) |
| `mode` | `/mode code-factory \| implementer-reviewer \| ninguno`: elige el arnés de la carpeta actual | aquí (`plugins/mode/`) |

## Instalar

```
/plugin marketplace add PacoTCK/paco-tck-catalog
/plugin install jarvis@paco-tck-catalog
/plugin install mode@paco-tck-catalog
```

Para tenerlos en todas las carpetas, instálalos con scope *user*. Los arneses no se instalan a mano: los activa `/mode` en cada carpeta.

Instalar un plugin solo funciona si tienes acceso de lectura a su repo.
