# Suma tu skill en modo automático

¿No quieres hacer los pasos a mano? Copia el prompt de abajo y pégalo en Claude
(claude.ai o la app de escritorio) con la extensión **Claude in Chrome** activa en tu
navegador. Claude abre GitHub en tu navegador y hace el fork, la skill y el pull
request por ti.

**Antes de empezar**

1. Ten una cuenta de GitHub con la sesión **ya iniciada** en tu navegador. Claude no
   escribe contraseñas: si te pide iniciar sesión, hazlo tú.
2. Instala en tu navegador (Google Chrome o Edge) la extensión Claude in Chrome y
   conéctala a tu cuenta de Claude.
3. Piensa en qué quieres que haga tu skill (por ejemplo: «escribir correos de
   seguimiento para clientes»).

---

```text
Quiero sumar una skill al repositorio comunitario
https://github.com/Brayan2103/awesome-claude-skills-es usando mi navegador
(con la extensión Claude in Chrome). Hazlo tú desde la web de GitHub, sin instalar nada en mi
computadora, y sigue estos pasos:

1. Pregúntame en una sola vez:
   a) Qué quiero que haga mi skill y para quién es.
   b) Un ejemplo de cómo lo pediría y qué resultado espero.
   Con eso propónme un nombre corto en minúsculas con guiones (por ejemplo
   correos-de-seguimiento) y espera mi visto bueno.

2. Abre el repo en mi navegador y lee CONTRIBUTING.md y plantilla/SKILL.md para seguir
   el formato exacto. Comprueba que en GitHub tengo la sesión iniciada; si no, pídeme
   que la inicie yo (nunca escribas mi contraseña).

3. Haz un fork del repo en mi cuenta (si ya existe, usa el que tengo).

4. En MI fork, crea el archivo skills/<nombre>/SKILL.md con el editor web
   («Add file» → «Create new file»), siguiendo la plantilla:
   - name: igual al nombre de la carpeta.
   - description: qué hace y cuándo usarla, en español, máximo 200 caracteres.
   - Instrucciones claras en español, con al menos un ejemplo.
   - Sin claves, contraseñas, datos personales, enlaces acortados ni órdenes de
     borrar archivos, tocar ~/.claude o descargar y ejecutar código.
   Muéstrame el texto completo antes de guardarlo y espera mi visto bueno.

5. En el mismo fork, edita README.md y agrega una fila a la tabla
   «Skills de la comunidad» con el enlace a la carpeta, una frase en español y
   mi usuario de GitHub.

6. Guarda los cambios en una rama nueva llamada agregar-<nombre> y prepara un
   pull request hacia Brayan2103/awesome-claude-skills-es (rama main), con un
   título como «Agregar skill <nombre>» y una descripción corta en español.
   Antes de pulsar «Create pull request», muéstrame el resumen y espera mi sí.

7. Al terminar, dame el enlace del pull request y dime si la prueba automática
   (Actions) pasó. Si falla, lee el mensaje, corrige en la misma rama y avísame.

Reglas: no cambies nada fuera de mi fork y de este pull request, no aceptes
permisos ni términos nuevos sin preguntarme, y si algo no sale como esperas,
detente y pregúntame.
```

---

¿Prefieres que te lo enviemos? Escríbenos un mensaje y te lo mandamos.
