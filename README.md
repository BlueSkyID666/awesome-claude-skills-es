# Claude Skills en español 🇪🇸🇲🇽🇵🇪🇦🇷🇨🇴🇨🇱

**El catálogo comunitario de skills para Claude en español:** las mejores skills que
existen, explicadas en español, y skills hechas por la comunidad hispana.

> Una *skill* es una carpeta con instrucciones (`SKILL.md`) que le enseña a Claude a
> hacer algo nuevo: diseñar, editar video, programar mejor, vender. Funcionan en
> Claude Code y en claude.ai.

**¿Hiciste una skill o conoces una buena? [Súmala en 5 minutos](CONTRIBUTING.md).**
Tu nombre aparecerá en la lista de contribuidores.

---

## Cómo instalar una skill sin riesgos

Una de cada cuatro skills publicadas tiene algún problema de seguridad (robo de claves,
instrucciones ocultas). Antes de instalar, escanéala:

```bash
python3 skill_safe_install.py https://github.com/dueno/repo-de-skills
```

Usa [skill-safe-install](https://github.com/Brayan2103/skill-safe-install): la revisa con
dos escáneres y solo instala las limpias en `~/.claude/skills/`.

Para usarla en **claude.ai**: comprime la carpeta de la skill en `.zip` y súbela en
*Personalizar → Skills*.

---

## Catálogo

### Oficiales y básicas

| Skill | Qué hace | Idioma |
|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | Skills oficiales de Anthropic: documentos Word, Excel, PowerPoint, PDF, diseño web y más. | EN |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | `npx skills`: buscar e instalar skills desde la terminal. | EN |

### Video y animación

| Skill | Qué hace | Idioma |
|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Hacer videos con HTML y renderizarlos a MP4 desde Claude Code: explicativos, subtítulos, motion graphics. | EN |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Buenas prácticas para crear videos con código usando Remotion (React). | EN |
| [Orkas-AI/Orkas-VideoStudio: video-studio](https://github.com/Orkas-AI/Orkas-VideoStudio/tree/main/packages/skills/video-studio) | Organiza la edición de clips, la composición, los subtítulos y la revisión del MP4 desde un encargo en Claude Code. | EN |

### Marketing y negocio

| Skill | Qué hace | Idioma |
|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Copywriting, SEO, conversión, analítica y estrategia de contenido. | EN |
| [fatihaydost/brand-identity-skill](https://github.com/fatihaydost/brand-identity-skill) | Identidad de marca completa desde un brief: logo, tipografía, paleta y manual. | EN |
| [nateherkai/roast-room](https://github.com/nateherkai/roast-room) | Un consejo de asesores virtuales (Bezos, Hormozi, Buffett…) debate tu decisión de negocio. | EN |

### Programación

| Skill | Qué hace | Idioma |
|---|---|---|
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Hace que Claude escriba el cambio más pequeño y simple que resuelve la tarea. | EN |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | Convierte un proyecto en un mapa consultable para que Claude gaste menos tokens leyéndolo. | EN |

### Seguridad

| Skill | Qué hace | Idioma |
|---|---|---|
| [superagent-ai/skills](https://github.com/superagent-ai/skills) | `skill-security`: audita una skill antes de instalarla (inyección de prompts, robo de claves). | EN |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Escáner de seguridad de skills de NVIDIA. | EN |
| [Brayan2103/skill-safe-install](https://github.com/Brayan2103/skill-safe-install) | Instala skills solo después de escanearlas con los dos anteriores. | EN / ES |

### Herramientas para Claude Code

| Plugin | Qué hace | Idioma |
|---|---|---|
| [Brayan2103/claude-token-bar](https://github.com/Brayan2103/claude-token-bar) | Barra con los tokens del chat y botón para compactar cuando el contexto pesa. | EN / ES |

---

## Skills de la comunidad (en español)

Skills escritas en español por la comunidad, dentro de la carpeta [`skills/`](skills/).

| Skill | Qué hace | Autor |
|---|---|---|
| [escritura-clara-es](skills/escritura-clara-es) | Hace que Claude escriba en español claro, corto y sin anglicismos. | [@Brayan2103](https://github.com/Brayan2103) |

*¿La tuya va aquí? [Mira cómo sumarla](CONTRIBUTING.md).*

---

## Contribuir

Hay tres formas, de más fácil a más completa:

1. **Agregar una skill al catálogo** (una línea en esta tabla).
2. **Traducir al español** la descripción o la skill de un proyecto existente.
3. **Subir tu propia skill** en español a la carpeta `skills/`.

Todo está explicado paso a paso en [CONTRIBUTING.md](CONTRIBUTING.md). ¿Primera vez en
GitHub? Busca los issues marcados con
[`good first issue`](../../issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).

## Contribuidores

<a href="https://github.com/Brayan2103/awesome-claude-skills-es/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=Brayan2103/awesome-claude-skills-es" alt="Contribuidores" />
</a>

## Licencia

[MIT](LICENSE). Cada skill enlazada conserva la licencia de su autor.
