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
<!-- DOI_BADGE:HF -->
[![Hugging Face DOI](https://img.shields.io/badge/DOI%20(HF)-10.57967%2Fhf%2F12804-FFD21E.svg)](https://doi.org/10.57967/hf/12804)
<!-- DOI_BADGE:KAGGLE -->
[![Kaggle DOI](https://img.shields.io/badge/DOI%20(Kaggle)-10.34740%2FKAGGLE%2FDSV%2F25032714-20BEFF.svg)](https://doi.org/10.34740/KAGGLE/DSV/25032714)
<!-- DOI_BADGE:ZENODO_DYNAMIC -->
[![DOI](https://zenodo.org/badge/github/1511380235.svg)](https://zenodo.org/badge/latestdoi/1511380235)
<!-- DOI_BADGE:HUB -->
<!-- Zenodo concept DOI - PENDING (optional) -->
<!-- DOI_BADGE:FORMULA -->
<!-- Zenodo formulas DOI - PENDING (optional) -->
<!-- DOI_BADGE:DISEASE -->
<!-- Zenodo diseases DOI - PENDING (optional) -->
<!-- DOI_BADGE:SYNDROME -->
<!-- Zenodo syndromes DOI - PENDING (optional) -->
<!-- DOI_BADGE:HERB -->
<!-- Zenodo herbs DOI - PENDING (optional) -->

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

## Portales de categorías detalladas (Deep Category Portals)

Todos los enlaces siguientes se construyen para el idioma `es` de este README. Cada URL de categoría procede de la lista blanca del sitemap publicado (`website/public/sitemap_core.xml`) y los slugs elegidos son las categorías reales más frecuentes de `theme_label_stats`; no hay slugs inventados. Los accesos de búsqueda usan el parámetro real `search/index.html?q=...`.

### Listas de revisiones de los cuatro corpus

| Corpus | Lista de revisiones |
| :--- | :--- |
| Formula | [Reviews](https://www.tcmindex.top/www/es/papers/formula/index.html) |
| Disease | [Reviews](https://www.tcmindex.top/www/es/papers/disease/index.html) |
| Syndrome | [Reviews](https://www.tcmindex.top/www/es/papers/syndrome/index.html) |
| Herb | [Reviews](https://www.tcmindex.top/www/es/papers/herb/index.html) |

### Páginas de categorías temáticas más frecuentes

Las páginas de categoría siguen la ruta real `/www/{lang}/themes/{domain}/{slug}.html`; `Entities` es el número de entidades indexadas de cada categoría.

| Dominio | Slug de categoría (real) | Entidades | Página de categoría |
| :--- | :--- | ---: | :--- |
| `formula` | `F1__清热剂` | 11,236 | [Category page](https://www.tcmindex.top/www/es/themes/formula/F1__%E6%B8%85%E7%83%AD%E5%89%82.html) |
| `formula` | `F1__温里剂` | 9,558 | [Category page](https://www.tcmindex.top/www/es/themes/formula/F1__%E6%B8%A9%E9%87%8C%E5%89%82.html) |
| `formula` | `F1__补益剂` | 9,018 | [Category page](https://www.tcmindex.top/www/es/themes/formula/F1__%E8%A1%A5%E7%9B%8A%E5%89%82.html) |
| `formula` | `F1__清热解毒剂` | 4,322 | [Category page](https://www.tcmindex.top/www/es/themes/formula/F1__%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92%E5%89%82.html) |
| `formula` | `F1__解表剂` | 2,986 | [Category page](https://www.tcmindex.top/www/es/themes/formula/F1__%E8%A7%A3%E8%A1%A8%E5%89%82.html) |
| `formula` | `F5__清热主导型` | 35,815 | [Category page](https://www.tcmindex.top/www/es/themes/formula/F5__%E6%B8%85%E7%83%AD%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F5__补益主导型` | 17,864 | [Category page](https://www.tcmindex.top/www/es/themes/formula/F5__%E8%A1%A5%E7%9B%8A%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F4__归肝经` | 48,962 | [Category page](https://www.tcmindex.top/www/es/themes/formula/F4__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `disease` | `Dis1__皮肤科` | 2,142 | [Category page](https://www.tcmindex.top/www/es/themes/disease/Dis1__%E7%9A%AE%E8%82%A4%E7%A7%91.html) |
| `disease` | `Dis1__中医内科` | 1,824 | [Category page](https://www.tcmindex.top/www/es/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__消化内科` | 1,531 | [Category page](https://www.tcmindex.top/www/es/themes/disease/Dis1__%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__急诊科` | 1,829 | [Category page](https://www.tcmindex.top/www/es/themes/disease/Dis1__%E6%80%A5%E8%AF%8A%E7%A7%91.html) |
| `disease` | `Dis1__中医外科` | 1,681 | [Category page](https://www.tcmindex.top/www/es/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%A4%96%E7%A7%91.html) |
| `disease` | `Dis2__ICD_R_类` | 1,633 | [Category page](https://www.tcmindex.top/www/es/themes/disease/Dis2__ICD_R_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_L_类` | 1,602 | [Category page](https://www.tcmindex.top/www/es/themes/disease/Dis2__ICD_L_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_K_类` | 1,156 | [Category page](https://www.tcmindex.top/www/es/themes/disease/Dis2__ICD_K_%E7%B1%BB.html) |
| `syndrome` | `Syn1__脾系病证` | 31,836 | [Category page](https://www.tcmindex.top/www/es/themes/syndrome/Syn1__%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肝系病证` | 28,266 | [Category page](https://www.tcmindex.top/www/es/themes/syndrome/Syn1__%E8%82%9D%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__心系病证` | 22,433 | [Category page](https://www.tcmindex.top/www/es/themes/syndrome/Syn1__%E5%BF%83%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肺系病证` | 19,106 | [Category page](https://www.tcmindex.top/www/es/themes/syndrome/Syn1__%E8%82%BA%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肾系病证` | 17,295 | [Category page](https://www.tcmindex.top/www/es/themes/syndrome/Syn1__%E8%82%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__大肠系病证` | 7,319 | [Category page](https://www.tcmindex.top/www/es/themes/syndrome/Syn2__%E5%A4%A7%E8%82%A0%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__经络系病证` | 6,841 | [Category page](https://www.tcmindex.top/www/es/themes/syndrome/Syn2__%E7%BB%8F%E7%BB%9C%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `label__累及脾` | 31,836 | [Category page](https://www.tcmindex.top/www/es/themes/syndrome/label__%E7%B4%AF%E5%8F%8A%E8%84%BE.html) |
| `herb` | `Herb1__归肝经` | 12,286 | [Category page](https://www.tcmindex.top/www/es/themes/herb/Herb1__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `herb` | `Herb1__归肺经` | 9,230 | [Category page](https://www.tcmindex.top/www/es/themes/herb/Herb1__%E5%BD%92%E8%82%BA%E7%BB%8F.html) |
| `herb` | `Herb1__归胃经` | 9,129 | [Category page](https://www.tcmindex.top/www/es/themes/herb/Herb1__%E5%BD%92%E8%83%83%E7%BB%8F.html) |
| `herb` | `Herb1__归脾经` | 8,384 | [Category page](https://www.tcmindex.top/www/es/themes/herb/Herb1__%E5%BD%92%E8%84%BE%E7%BB%8F.html) |
| `herb` | `Herb3__影响CYP_A` | 22,444 | [Category page](https://www.tcmindex.top/www/es/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_A.html) |
| `herb` | `Herb3__影响CYP_C` | 21,924 | [Category page](https://www.tcmindex.top/www/es/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_C.html) |
| `herb` | `Herb3__影响P-gp` | 21,920 | [Category page](https://www.tcmindex.top/www/es/themes/herb/Herb3__%E5%BD%B1%E5%93%8DP-gp.html) |
| `herb` | `label__归肝经__平` | 4,034 | [Category page](https://www.tcmindex.top/www/es/themes/herb/label__%E5%BD%92%E8%82%9D%E7%BB%8F__%E5%B9%B3.html) |

### Accesos directos de búsqueda global

| Consulta | Enlace directo |
| :--- | :--- |
| `清热解毒` | [Search](https://www.tcmindex.top/www/es/search/index.html?q=%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92) |
| `归肝经` | [Search](https://www.tcmindex.top/www/es/search/index.html?q=%E5%BD%92%E8%82%9D%E7%BB%8F) |
| `CYP450` | [Search](https://www.tcmindex.top/www/es/search/index.html?q=CYP450) |
| `脾系病证` | [Search](https://www.tcmindex.top/www/es/search/index.html?q=%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81) |
| `消化内科` | [Search](https://www.tcmindex.top/www/es/search/index.html?q=%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91) |
| `解表剂` | [Search](https://www.tcmindex.top/www/es/search/index.html?q=%E8%A7%A3%E8%A1%A8%E5%89%82) |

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

Se proporciona un `CITATION.cff` (CFF 1.2.0) legible por máquina en la raíz. **Las citas principales** son los dos DOI permanentes ya asignados (Hugging Face y Kaggle); el Concept DOI de Zenodo es una reserva opcional y sigue `PENDING`.

**Hugging Face (cita principal)**

```bibtex
@misc{transcend_data_llc_2026_tcm_index_hub_hf,
  title     = {TCM Index Hub: A Multilingual Open-Science Corpus of Computational
               Traditional Chinese Medicine Reviews},
  author    = {TRANSCEND DATA LLC},
  year      = {2026},
  doi       = {10.57967/hf/12804},
  url       = {https://doi.org/10.57967/hf/12804},
  publisher = {Hugging Face},
  note      = {Dataset revision af92edc; CC BY 4.0; 30,324 topics across four domain corpora}
}
```

**Kaggle (cita principal)**

```bibtex
@misc{transcend_data_llc_2026,
  title     = {Tcm-Index-Hub},
  url       = {https://www.kaggle.com/dsv/25032714},
  DOI       = {10.34740/KAGGLE/DSV/25032714},
  publisher = {Kaggle},
  author    = {TRANSCEND DATA LLC},
  year      = {2026}
}
```

`CITATION.cff` declara ambos DOI en `identifiers` y alimenta el botón «Cite this repository» de GitHub. Los campos de Zenodo siguen siendo opcionales: cuando se asigne el DOI, complete `zenodo_hub_doi` en `doi_registry.json` y ejecute `python inject_doi.py`.

Zenodo se archiva automáticamente mediante el hook de GitHub Release; el último DOI dinámico se obtiene en [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235).

## Estado de los DOI

Los dos **DOI principales ya asignados** aparecen primero y son las citas canónicas. Las cinco entradas de Zenodo son **reservas opcionales** (`PENDING`): no muestran insignia ni bloquean la publicación. Cuando Zenodo se sincronice, complete `doi_registry.json` y ejecute `python inject_doi.py` para actualizar todos los README, `CITATION.cff`, `.zenodo.json` y el archivo de importación del sitio.

El archivado en Zenodo está **activo** mediante el hook de GitHub Release; el último DOI dinámico se resuelve en [latestdoi](https://zenodo.org/badge/latestdoi/1511380235).

| Recurso | Plataforma | DOI | Estado | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| **Hub · Hugging Face Dataset** | Hugging Face | `10.57967/hf/12804` | **Active / Minted** | [https://doi.org/10.57967/hf/12804](https://doi.org/10.57967/hf/12804) |
| **Hub · Kaggle Dataset** | Kaggle | `10.34740/KAGGLE/DSV/25032714` | **Active / Minted** | [https://doi.org/10.34740/KAGGLE/DSV/25032714](https://doi.org/10.34740/KAGGLE/DSV/25032714) |
| Hub · Zenodo Concept DOI (GitHub-linked) | Zenodo | `10.5281/zenodo.PENDING_HUB_DOI` (concept reserve) | **Active (GitHub-linked)** | [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235) |
| tcm-index-formulas (optional) | Zenodo | `10.5281/zenodo.PENDING_FORMULA_DOI` | Optional / PENDING | — |
| tcm-index-diseases (optional) | Zenodo | `10.5281/zenodo.PENDING_DISEASE_DOI` | Optional / PENDING | — |
| tcm-index-syndromes (optional) | Zenodo | `10.5281/zenodo.PENDING_SYNDROME_DOI` | Optional / PENDING | — |
| tcm-index-herbs (optional) | Zenodo | `10.5281/zenodo.PENDING_HERB_DOI` | Optional / PENDING | — |

## Para agentes de IA

Este repositorio está diseñado para ser legible por agentes. Empiece por `SKILL.md` y cargue después las skills específicas de `skills/`.

API REST en producción (contrato de la pasarela Cloudflare Workers, idéntico a `website/src/services/tcmApi.ts`):

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc\|n_asc\|title`, `lang`, `page`, `page_size`) | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Search](https://www.tcmindex.top/www/es/search/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [Search](https://www.tcmindex.top/www/es/search/index.html) |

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
