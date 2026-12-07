# GTKM — Getting to Know Me Project

Maqueta en **HTML + CSS** (sin JavaScript) de la nueva web de Getting to Know Me Project. Se pasará a **WordPress**.

## Etapa 1 · Home (en revisión)

`index.html` + `css/home.css`. Abrir `index.html` en el navegador.

| Sección | Qué es |
|---|---|
| Header | Logo centrado, menú de las 6 áreas debajo, buscador y "Subscribe". En móvil, menú con `<details>` (sin JS) |
| Hero | "Your journey starts with you." + texto del brief + foto en arco |
| Six paths | Mosaico de las 6 áreas con foto y tarjeta |
| Word of the Month | Banda burdeos con la palabra del mes |
| Featured story | Banda rosa con foto circular cortada por el borde |
| New in the journal | Últimos 3 artículos |
| Free downloads | Foto en arco, texto curvo "free downloads", suscripción por email + enlace a recursos |
| Instagram | 4 fotos recientes |
| Footer | Logo marfil, 3 listas de enlaces, legales |

La tienda no aparece en el Home: solo en el menú ("Tools for Your Journey").

**Todo el contenido es de prueba** (textos, fechas, @gtkmproject, fotos). Las fotos están en `assets/img/*.webp` con nombres por sección (`hero.webp`, `area-discover.webp`…): se reemplazan una por una con las fotos reales.

## Marca (Manual de Marca GTKM)

- Burdeos `#641F31` · Rosa `#D3A5A4` · Marfil `#F5ECE3`
- Cormorant (títulos) · Montserrat (textos)
- Variables en `css/tokens.css`. Base en `css/base.css`.

## Paso a WordPress

- `css/tokens.css` → `theme.json` (colores, fuentes, espaciados) o el inicio de `style.css`.
- Bloques marcados en el HTML: `header.php`, `footer.php`; cada sección del Home puede ser un patrón de bloques.
- Menú: `wp_nav_menu()` en el header (escritorio y móvil) y en el footer.
- Buscador: ya usa `action="/"` y `name="s"`, como WordPress.
- Artículos y Word of the Month: entradas del blog (categoría por área).
- Formulario de email: conectar al plugin de email marketing.
- Tienda: WooCommerce + PayPal (Etapa 3).

## Páginas internas (Etapa 2)

`discover.html`, `grow.html`, `community.html`, `learn.html`, `shop.html`, `resources.html` siguen con el diseño anterior (`css/styles.css`, `js/main.js`, `tools/build.py`). Se rehacen en la Etapa 2 con el sistema del Home.

Diseño revisado con la skill Hallmark (`sloplint`: 0 FAIL).
