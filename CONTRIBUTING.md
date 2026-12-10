# Cómo contribuir

¡Gracias por sumar! Cualquier aporte cuenta, aunque sea una línea.

## Si nunca usaste GitHub

1. Entra a este repo y pulsa **Fork** (arriba a la derecha): se crea tu copia.
2. En tu copia, abre el archivo que quieras cambiar y pulsa el lápiz ✏️.
3. Haz tu cambio y pulsa **Commit changes** → **Propose changes**.
4. Pulsa **Create pull request**. Listo: lo revisamos y lo aceptamos.

No hace falta instalar nada: todo se puede hacer desde la web.

## 1. Agregar una skill al catálogo

Agrega una fila en la tabla de la categoría correcta del [README](README.md):

```markdown
| [dueno/repo](https://github.com/dueno/repo) | Qué hace, en una frase en español. | EN |
```

- Que la skill sea pública y que la hayas probado.
- Descripción en español, una sola frase, sin publicidad.
- En la columna Idioma: `ES`, `EN` o `EN / ES`.
- Si no existe la categoría, créala.

## 2. Traducir

- Mejorar la descripción en español de una skill del catálogo.
- Traducir al español una skill con licencia abierta y subirla a `skills/` como
  `<nombre>-es`, indicando el autor original y su licencia arriba del `SKILL.md`.

## 3. Subir tu propia skill

1. Copia la carpeta [`plantilla/`](plantilla/) a `skills/<nombre-de-tu-skill>/`.
2. Edita el `SKILL.md`:
   - `name`: igual al nombre de la carpeta, en minúsculas y con guiones.
   - `description`: qué hace y cuándo usarla, **máximo 200 caracteres**.
3. Agrégala a la tabla «Skills de la comunidad» del README con tu usuario.

Reglas (las revisa una prueba automática en cada pull request):

- Escrita en español.
- Máximo 200 archivos y 1 MB por archivo (límites de claude.ai).
- Sin claves, contraseñas, datos personales ni enlaces acortados.
- Pasa el escáner de seguridad `skill-security`.
- Nada que borre archivos, toque `~/.claude` o descargue y ejecute código sin avisar.

## Revisión

Revisamos los pull requests en pocos días. Si la prueba automática falla, el mensaje
dice qué corregir.
