---
license: cc-by-4.0
language: [en, zh, ja, fr, es]
tags: [traditional-chinese-medicine, computational-tcm, knowledge-graph, bibliometrics, mcp]
pretty_name: TCM Index Hub
---

[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# TCM Index Hub · 中医药产业主题索引与结构化数据平台

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Website: tcmindex.top](https://img.shields.io/badge/Website-tcmindex.top-2ea44f.svg)](https://www.tcmindex.top)
<!-- DOI_BADGE:HUB -->
[![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_HUB_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_HUB_DOI)
<!-- DOI_BADGE:FORMULA -->
[![Formulas DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_FORMULA_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_FORMULA_DOI)
<!-- DOI_BADGE:DISEASE -->
[![Diseases DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_DISEASE_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_DISEASE_DOI)
<!-- DOI_BADGE:SYNDROME -->
[![Syndromes DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_SYNDROME_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_SYNDROME_DOI)
<!-- DOI_BADGE:HERB -->
[![Herbs DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_HERB_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_HERB_DOI)

> Índice multilingüe y de ciencia abierta de cuatro corpus de revisiones temáticas de medicina china computacional — creado para la difusión global, los agentes de IA y la obtención de DOI.

## Portales multilingües e índice de categorías (Multilingual Portals & Category Index)

Enrutamiento unificado: `https://www.tcmindex.top/www/{lang}/{function}/{target}.html`. Idiomas admitidos: `en`, `zh-CN`, `zh-TW`, `ja`, `fr`, `es`.

### Matriz de 6 idiomas × portales

Cada fila es un idioma; cada celda es un enlace directo a la entrada funcional de ese idioma.

| Idioma | Inicio | Temas | Revisiones | Búsqueda | API para desarrolladores | Precios |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| English (`en`) | [Home](https://www.tcmindex.top/www/en/home/index.html) | [Themes](https://www.tcmindex.top/www/en/themes/index.html) | [Papers](https://www.tcmindex.top/www/en/papers/index.html) | [Search](https://www.tcmindex.top/www/en/search/index.html) | [API](https://www.tcmindex.top/www/en/developers/index.html) | [Pricing](https://www.tcmindex.top/www/en/pricing/index.html) |
| 简体中文 (`zh-CN`) | [Home](https://www.tcmindex.top/www/zh-CN/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-CN/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) | [API](https://www.tcmindex.top/www/zh-CN/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-CN/pricing/index.html) |
| 繁體中文 (`zh-TW`) | [Home](https://www.tcmindex.top/www/zh-TW/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) | [API](https://www.tcmindex.top/www/zh-TW/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-TW/pricing/index.html) |
| 日本語 (`ja`) | [Home](https://www.tcmindex.top/www/ja/home/index.html) | [Themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) | [Search](https://www.tcmindex.top/www/ja/search/index.html) | [API](https://www.tcmindex.top/www/ja/developers/index.html) | [Pricing](https://www.tcmindex.top/www/ja/pricing/index.html) |
| Français (`fr`) | [Home](https://www.tcmindex.top/www/fr/home/index.html) | [Themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) | [Search](https://www.tcmindex.top/www/fr/search/index.html) | [API](https://www.tcmindex.top/www/fr/developers/index.html) | [Pricing](https://www.tcmindex.top/www/fr/pricing/index.html) |
| Español (`es`) | [Home](https://www.tcmindex.top/www/es/home/index.html) | [Themes](https://www.tcmindex.top/www/es/themes/index.html) | [Papers](https://www.tcmindex.top/www/es/papers/index.html) | [Search](https://www.tcmindex.top/www/es/search/index.html) | [API](https://www.tcmindex.top/www/es/developers/index.html) | [Pricing](https://www.tcmindex.top/www/es/pricing/index.html) |

### Acceso directo a los cuatro dominios

Los enlaces de dominio de este README apuntan por defecto a `es` (`/www/es/...`); cambie de idioma con la matriz superior.

| Dominio | Slug del repositorio | API `domain_id` | Portal de temas | Lista de revisiones |
| :--- | :--- | :---: | :--- | :--- |
| Formula | [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | `1` | [Formula themes](https://www.tcmindex.top/www/es/themes/index.html) | [Formula reviews](https://www.tcmindex.top/www/es/papers/formula/index.html) |
| Disease | [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | `4` | [Disease themes](https://www.tcmindex.top/www/es/themes/index.html) | [Disease reviews](https://www.tcmindex.top/www/es/papers/disease/index.html) |
| Syndrome | [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | `3` | [Syndrome themes](https://www.tcmindex.top/www/es/themes/index.html) | [Syndrome reviews](https://www.tcmindex.top/www/es/papers/syndrome/index.html) |
| Herb | [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | `2` | [Herb themes](https://www.tcmindex.top/www/es/themes/index.html) | [Herb reviews](https://www.tcmindex.top/www/es/papers/herb/index.html) |

## De un vistazo

Las cifras siguientes proceden de un escaneo completo en disco de `Paper_Workspaces_4Domains` (2026-12-25, UTC+8); no son estimaciones ni extrapolaciones.

| Dominio | Directorio | Slug del repositorio | Temas | N acumulado | Archivos | Tamaño (GB) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| formulas | `01_Formula_Workspaces` | [`tcm-index-formulas`](https://www.tcmindex.top/www/es/papers/formula/index.html) | 3,928 | 175,958 | 35,495 | 0.725 |
| diseases | `02_Disease_Workspaces` | [`tcm-index-diseases`](https://www.tcmindex.top/www/es/papers/disease/index.html) | 1,861 | 44,915 | 16,744 | 0.322 |
| syndromes | `03_Syndrome_Workspaces` | [`tcm-index-syndromes`](https://www.tcmindex.top/www/es/papers/syndrome/index.html) | 16,647 | 767,172 | 149,746 | 2.964 |
| herbs | `04_Herb_Workspaces` | [`tcm-index-herbs`](https://www.tcmindex.top/www/es/papers/herb/index.html) | 7,888 | 428,604 | 70,957 | 1.281 |
| **TOTAL** | — | [`tcm-index-hub`](https://github.com/tcm-index/tcm-index-hub) | **30,324** | **1,416,649** | **272,942** | **5.293** |

Cada tema es un clúster estratificado con su propio tamaño de muestra N. El N acumulado suma los N de todos los temas del índice (los clústeres pueden solaparse por diseño; es un recuento analítico, no de entidades únicas).

## Mapa de repositorios

La columna `domain_id` coincide con el contrato de la API REST en producción (`1=formula, 2=herb, 3=syndrome, 4=disease`).

| Slug del repositorio | Dominio | API domain_id | Alcance |
| :--- | :--- | :---: | :--- |
| [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | formulas | `1` | Revisiones de ciencia formulística computacional y metrología de dosis |
| [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | diseases | `4` | Revisiones integrativas de reglas síndrome-tratamiento por enfermedad |
| [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | syndromes | `3` | Redes de evolución de síndromes y diferenciación cuantitativa |
| [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | herbs | `2` | Farmacología sistémica y alertas de seguridad CYP450/DDI |

## Anatomía de un tema

Cada carpeta completa incluye los nueve recursos siguientes (30.301 de 30.324 temas están completos; las 23 carpetas parciales se listan en `hub_stats.json`).

| Archivo | Contenido |
| :--- | :--- |
| `00_cluster_stats_report.json` | JSON de estadísticas agregadas anonimizadas (frecuencias, porcentajes, Top-N) |
| `01_cluster_stats_tables.md` | Tablas Markdown de tres líneas, listas para publicación |
| `03_review_paper_zh.md` | Cuerpo de revisión en chino simplificado |
| `04_review_paper_en.md` | Cuerpo de revisión en inglés |
| `05_review_paper_zhtw.md` | Cuerpo de revisión en chino tradicional |
| `06_review_paper_zh.tex` | Fuente LaTeX (chino simplificado) |
| `07_review_paper_en.tex` | Fuente LaTeX (inglés) |
| `08_seo_metadata_6lang.json` | Metadatos SEO / descubribilidad en 6 idiomas |
| `README.md` | README por tema con bloque de cita y navegación |

## Cobertura multilingüe

Cuerpos de revisión: 简体中文 / English / 繁體中文. Metadatos SEO y README del hub: `zh-CN`, `zh-TW`, `en`, `ja`, `fr`, `es`. El frontmatter de Hugging Face / ModelScope declara `language: [en, zh, ja, fr, es]` (chino simplificado y tradicional comparten el código `zh` en la plataforma).

## Anonimización y cumplimiento

- **Solo datos agregados.** Todos los archivos JSON / Markdown / LaTeX contienen estadísticas de frecuencia agregadas y anonimizadas y texto narrativo sintetizado por IA. Sin registros de pacientes, sin datos personales identificables, sin texto clínico protegido.
- **Sin originales protegidos.** No se reproducen íntegramente artículos, monografías, farmacopeas ni bases de datos propietarias con derechos de autor; los términos y entidades se normalizan a códigos y etiquetas estructurados.
- **No es consejo clínico.** Las alertas CYP450/DDI y los porcentajes de contraindicación en el embarazo son señales bibliométricas para investigación e indexación, no apoyo a la decisión clínica ni guía de prescripción.
- **Licencia abierta.** Publicado bajo CC BY 4.0. Se requiere atribución a TRANSCEND DATA LLC y enlace a `https://www.tcmindex.top`; cite el DOI una vez asignado.
- **Operador.** TRANSCEND DATA LLC (Wyoming, EE. UU.) · https://www.tcmindex.top

## Cómo citar

Se proporciona un `CITATION.cff` (CFF 1.2.0) legible por máquina en la raíz. Hasta que se asigne el DOI de Zenodo, use esta plantilla BibTeX: el campo `doi` es un marcador que `inject_doi.py` sustituye automáticamente.

```bibtex
@misc{tcm_index_hub_2026,
  title        = {TCM Index Hub: A Multilingual Open-Science Corpus of Computational
                  Traditional Chinese Medicine Reviews},
  author       = {{TRANSCEND DATA LLC}},
  year         = {2026},
  howpublished = {\url{https://www.tcmindex.top}},
  doi          = {PENDING_DOI},
  url          = {\url{https://doi.org/10.5281/zenodo.PENDING_HUB_DOI}},
  note         = {Version 1.0.0; CC BY 4.0; 30,324 topics across four domain corpora}
}
```

`CITATION.cff` también alimenta el botón «Cite this repository» de GitHub y el hook de GitHub Release de Zenodo.

## Estado de los DOI

El Concept DOI del hub y los cuatro DOI de subcorpus están pendientes. Complete `doi_registry.json` y ejecute `python inject_doi.py` para actualizar todos los README, `CITATION.cff`, `.zenodo.json` y generar el archivo de importación del sitio.

| Recurso | DOI (pendiente) | Resolución |
| :--- | :--- | :--- |
| Hub · Concept DOI | `10.5281/zenodo.PENDING_HUB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HUB_DOI |
| tcm-index-formulas | `10.5281/zenodo.PENDING_FORMULA_DOI` | https://doi.org/10.5281/zenodo.PENDING_FORMULA_DOI |
| tcm-index-diseases | `10.5281/zenodo.PENDING_DISEASE_DOI` | https://doi.org/10.5281/zenodo.PENDING_DISEASE_DOI |
| tcm-index-syndromes | `10.5281/zenodo.PENDING_SYNDROME_DOI` | https://doi.org/10.5281/zenodo.PENDING_SYNDROME_DOI |
| tcm-index-herbs | `10.5281/zenodo.PENDING_HERB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HERB_DOI |

## Para agentes de IA

Este repositorio está diseñado para ser legible por agentes. Empiece por `SKILL.md` y cargue después las skills específicas de `skills/`.

API REST en producción (contrato de la pasarela Cloudflare Workers, idéntico a `website/src/services/tcmApi.ts`):

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc|n_asc|title`, `lang`, `page`, `page_size`) | [Papers](https://www.tcmindex.top/www/es/papers/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Papers](https://www.tcmindex.top/www/es/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Papers](https://www.tcmindex.top/www/es/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Papers](https://www.tcmindex.top/www/es/papers/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Themes](https://www.tcmindex.top/www/es/themes/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [API docs](https://www.tcmindex.top/www/es/developers/index.html) |

Referencia completa de REST API / MCP: [Documentación de desarrolladores / API](https://www.tcmindex.top/www/es/developers/index.html).

Superficie de herramientas MCP (JSON-RPC 2.0, despliegue privado / empresarial): `/mcp/tools/clinical_cot_reasoning` (cadena CoT de los cuatro exámenes y topología de transmisión de síndromes) y el sandbox de verificación CYP450/DDI. El acceso público de lectura usa los endpoints REST anteriores; el despliegue de MCP Server forma parte de la licencia empresarial.

## Flujo de relleno de DOI

1. Asigne los DOI en Zenodo (Concept DOI del hub + 4 subcorpus) o Figshare.
2. Edite `doi_registry.json`: sustituya los cinco valores `10.5281/zenodo.PENDING_*_DOI`.
3. `python inject_doi.py --check` para validar y luego `python inject_doi.py` (o antes `--dry-run`).
4. Importe `doi_export_for_website.json` en la tabla D1 de índice de artículos de `www.tcmindex.top`.
5. Haga commit, cree una Release y deje que el hook de GitHub de Zenodo asigne el DOI de versión.

## Licencia y contacto

Bajo licencia **CC BY 4.0**. Operado por **TRANSCEND DATA LLC (Wyoming, EE. UU.)** · https://www.tcmindex.top · Títulos de dataset, slugs y tags por plataforma en `repo_naming_manifest.json`.

---

Estadísticas obtenidas de un escaneo completo de `Paper_Workspaces_4Domains`, reproducibles mediante `hub_stats.json`.
