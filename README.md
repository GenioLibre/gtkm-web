# GTKM — Getting to Know Me Project

Prototipo visual de la nueva web de **Getting to Know Me Project**, hecho en HTML/CSS/JS simple a partir del brief de diseño, el manual de marca y el mockup de referencia.

Sirve como **guía para la diseñadora/el diseñador** que hará la versión final en **Wix** (manteniendo Wix Stores, PayPal, checkout, inventario y correos).

## Ver la web

Abrir `index.html` en el navegador. No necesita instalar nada.

Para publicarla gratis: en GitHub → **Settings → Pages → Deploy from branch → `main` / root**.

## Páginas

| Archivo | Sección |
|---|---|
| `index.html` | Home: hero, 6 áreas, palabra del mes, artículos, recurso gratis, comunidad, tienda, historia, newsletter, footer |
| `discover.html` | 01 · Discover Yourself |
| `grow.html` | 02 · Grow With Intention |
| `community.html` | 03 · Our Community |
| `learn.html` | 04 · Learn & Explore |
| `shop.html` | 05 · Tools for Your Journey \| Shop |
| `resources.html` | 06 · Free Resources |

## Marca

- **Colores:** Burgundy `#641F31` · Ivory `#F4ECE4` · Taupe `#C8B6A8` · Rosa empolvado `#D4A5A5` · Charcoal `#252326`
- **Tipografías:** Cormorant Garamond (títulos) · Montserrat (navegación, botones, textos)
- Variables en `css/styles.css` (`:root`).

## Notas para Wix

- Los bloques de color con etiqueta (ej. "Hero — editorial, natural light") son **espacios para fotos editoriales**. Reemplazar por fotografía real.
- El carrito y los formularios son **demo**. En Wix usar Wix Stores, Wix Forms y la lista de suscriptores nativa.
- Blog: usar Wix Blog con categorías por área (un artículo puede estar en varias áreas, sin duplicar).
- Recursos gratis: PDFs con registro por email (Wix Forms / Members) según el recurso.
- Comunidad: empezar con comentarios del blog; luego Wix Forum si crece.
- Diseño pensado primero para móvil.

## Editar páginas

Cabecera, menú y pie están en `tools/build.py`. Cambiar ahí y correr:

```
python tools/build.py .
```

Eso vuelve a crear los 7 archivos `.html`.
