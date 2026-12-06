# GhostMapa

Mapa web interactivo de [Un Fantasma en el Sistema](https://www.unfantasmaenelsistema.com): una sala de servidores isométrica donde cada rack es un área (academia, cursos, apps, juegos, tienda, blog, YouTube, GitHub).

En vivo (cuando se publique): https://ghostacademy.unfantasmaenelsistema.com/mapa/

## Qué incluye
- Vista **Mapa** (SVG isométrico) y vista **Lista**, buscador y asistente «¿Por dónde empiezo?».
- Enlaces directos a un rack: `#cursos`, `#apps`, `#lista`…
- Teclado: `/` busca, ← → cambian de rack, `Esc` cierra.
- Terminal escondida (tecla `` ` `` o F2), sonido opcional, marca «Nuevo».
- Responsive y con `prefers-reduced-motion`.

## Estructura
- `index.html`: toda la aplicación (sin dependencias ni build).
- `_build/build.py`: regenera los datos (`RACKS`) entre `/*DATA-START*/` y `/*DATA-END*/`.
- Imágenes: `ghost.png`, `fondo.webp`, `fondo-m.webp`, `og.jpg`, favicons.

## Probar en local
```
python -m http.server 8765
```
y abre http://localhost:8765/ (no funciona abriendo el fichero con `file://`).

## Actualizar datos
```
gh repo list unfantasmaenelsistema --limit 300 --no-archived --json name,homepageUrl,description,isPrivate,isFork > _build/repos.json
python _build/build.py
```

Licencia MIT.
