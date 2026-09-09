# Bandeja de novedades

Arrastra aquí PDFs, links o notas breves. **No necesitas escribir el contenido del sitio.**

## Cómo actualizar el sitio

1. Deja tus archivos en esta carpeta (`incoming/`) **o** adjúntalos en el chat de Cursor.
2. En Cursor, escribe por ejemplo:
   - `Actualiza el sitio con las novedades`
   - `Nueva publicación` (y adjunta el PDF)
   - `Agrega esta nota de prensa: [link]`
3. Revisa en `http://localhost:4000` (con `bundle exec jekyll serve`).
4. Cuando esté bien, pide: `Haz commit y push`.

## Qué puedes dejar aquí

| Material | Ejemplo |
|----------|---------|
| PDF de artículo publicado | paper con DOI |
| PDF de preprint / working paper | manuscrito en revisión |
| PDF de slides o charla | presentación en conferencia |
| Link de nota de prensa | diario, CISS, Instagram, etc. |
| Carta / resumen de proyecto o fondo | FONDECYT, fondos internos |
| CV actualizado | PDF en inglés |
| Nota sobre docencia o supervisión | curso nuevo, tesis de estudiante |

Puedes agregar un `.txt` con contexto opcional (tu rol: PI, co-PI, ponente, etc.).

Tras integrar cada novedad, el agente también actualiza `_pages/cv.md` (secciones *Selected*) y, si entregas un PDF de CV nuevo, reemplaza el archivo en `files/`.
