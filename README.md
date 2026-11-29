# Portafolio · Joaquín Martínez

Sitio estático (HTML, CSS y JavaScript sin dependencias) en español, inglés y portugués.

## Estructura

```
Portafolio/
├── index.html          página completa (el texto en español está acá)
├── css/styles.css      estilos (colores y tipografías arriba de todo, en :root)
├── js/i18n.js          textos en inglés y portugués + CV por idioma
├── js/main.js          cambio de idioma, visor de capturas
├── img/                capturas de los proyectos (datos de prueba)
├── cv/                 CV en PDF (ES y EN) que se descarga desde el sitio
├── cv-fuente/make_cv.py  script que genera los dos PDF del CV
├── favicon.svg
├── .nojekyll           para que GitHub Pages sirva todo tal cual
├── PRODUCT.md / DESIGN.md  contexto para el agente de diseño (impeccable)
└── .claude/skills/     impeccable y modern-web-guidance
```

## Verlo en tu PC (PowerShell)

```powershell
cd C:\dev\Portafolio
py -m http.server 8000
```

Abrí http://localhost:8000. Para probar un idioma directo: `?lang=en` o `?lang=pt`.

## Publicarlo gratis en GitHub Pages

1. En GitHub creá un repo público llamado exactamente **`JoaquinMart.github.io`** (sin README).
2. En PowerShell:
   ```powershell
   cd C:\dev\Portafolio
   git init
   git add .
   git commit -m "Portafolio inicial"
   git branch -M main
   git remote add origin https://github.com/JoaquinMart/JoaquinMart.github.io.git
   git push -u origin main
   ```
3. En el repo: **Settings › Pages › Source: Deploy from a branch › main / (root)**.
4. En un par de minutos queda en **https://joaquinmart.github.io**.

Para actualizarlo después: `git add .`, `git commit -m "..."`, `git push`.

## Cambiar textos

- Español: directamente en `index.html`.
- Inglés y portugués: en `js/i18n.js`, con la misma clave que el atributo `data-i18n` del elemento.

## Regenerar el CV

```powershell
cd C:\dev\Portafolio\cv-fuente
py -m pip install reportlab
py make_cv.py ..\cv
```

Editá los textos dentro de `make_cv.py` (diccionario `DATA`, uno por idioma). El CV está hecho para pasar filtros ATS:
una sola columna, texto real (nada de imágenes ni texto oculto), títulos de sección estándar y las tecnologías escritas a la vista.
