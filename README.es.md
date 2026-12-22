<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="noisy-tv-instrumentation: con 32 dimensiones, el ruido de una similitud coseno (0,177) es mayor que las señales que ordena (0,108, 0,100)." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**El ruido entre vectores sin relación cae como 1/sqrt(d). Con 32 dimensiones vale 0,177, más que las dos señales de ordenación de la puntuación de memoria de un agente; leído como error de un sigma, hace que un disparador de curiosidad pague 0,58 de su máximo.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21764607-0f766e)](https://doi.org/10.5281/zenodo.21764607)
[![CI](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml)
![código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-0f766e)
![datos y docs: CC BY 4.0](https://img.shields.io/badge/datos%20y%20docs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![cadena SHA-256 sellada](https://img.shields.io/badge/sello-cadena_SHA--256-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18545/badge)](https://www.bestpractices.dev/projects/18545)

</div>

> [!NOTE]
> **Fe de erratas, 2026-12-22.** Las frases de la 1.0.0 publicada que decían más de lo que el código sostiene ("escenario más benigno", "ruido de medición", "cada número es una aserción de prueba") se corrigen aquí; ningún número cambia. Véase [`ERRATA.md`](ERRATA.md).

> [!IMPORTANT]
> **Resultado.** En una simulación de vectores unitarios aleatorios independientes (semilla 0, 20.000 pares por
> dimensión), la dispersión de la similitud coseno es **0,177 con 32 dimensiones** y **0,051 con 384**, la ley
> `1/sqrt(d)`. Tomando como declaradas las dos señales de ordenación de la puntuación de memoria de un agente privado (**0,108** por un
> día de decaimiento, **0,100** por un punto de importancia), el ruido de 32 dimensiones es mayor que las dos. Leído como
> error de un sigma en la estimación de cobertura de un disparador de curiosidad tipo Goldilocks, produce una brecha de
> 0,177 y **0,58 de la intensidad máxima** para un agente al que no le queda nada por aprender. Ese último número es un
> escenario condicional, no una observación: lea "Cómo leer estos números" antes de citarlo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="0,177, piso de ruido de una similitud coseno con 32 dimensiones; 0,108, la señal más fuerte que debe superar; 0,58 de 1,0, curiosidad fabricada solo por ruido en el escenario de un sigma; d=86, dimensión en la que el piso de ruido baja al nivel de esa señal." src="assets/brand/cards-es-light.svg" width="100%">
</picture>

Repositorio compañero, verificado por ejecución, del artículo
[*Noisy-TV em agentes LLM*](https://ulissesflores.com/artigos/noisy-tv-agentes) (en portugués; Ulisses Flores, 2026).
El artículo científico que surgió de él tiene su propio paquete de replicación,
[`noisy-tv-measurement-channel`](https://github.com/ulissesflores/noisy-tv-measurement-channel), con el entorno de pruebas
independiente, el prerregistro, la auditoría de ocho sistemas de memoria de agentes en uso y la herramienta de calibración. Este
repositorio conserva el primer cálculo: el piso de ruido, la ley de escala y el escenario de un sigma.

## Cómo leer estos números

Cuatro cosas que las imágenes no dicen por sí solas:

| Número | Qué es | Qué no es |
|---|---|---|
| 0,177 y 0,051 | La desviación típica del coseno entre vectores unitarios aleatorios **independientes** (un modelo nulo), calculada aquí por `code/noise_floor.py` | Error de medición repetida. Un embedder determinista devuelve el mismo coseno cada vez que codifica el mismo texto; el repositorio nunca mide el mismo par dos veces |
| 0,58 | El disparador `4*g*(1-g)` aplicado a una brecha **igualada a un sigma** (`code/gap_intensity.py`: `gap = 1 - (1 - sigma)`) | Una intensidad observada. Con un error gaussiano de media cero y desviación típica de 0,177, la intensidad **media** es de cerca de 0,22, el disparador no paga nada la mitad de las veces y llega a 0,58 o más en aproximadamente el 16 % de los casos (forma cerrada, comprobada en [`assets/brand/test_brand_numbers.py`](assets/brand/test_brand_numbers.py)) |
| 0,108 y 0,100 | Señales de ordenación de un sistema de memoria privado, **declaradas** en [`data/measurements.json`](data/measurements.json) con fecha de verificación | Reejecutables aquí: el código, la fórmula de puntuación y las muestras de calibración no se publican; que una dispersión de coseno de 0,177 esté en la misma escala que esas puntuaciones no lo establece este repositorio |
| `1/sqrt(d)` | Exacto para vectores unitarios isótropos independientes | Ley para todo embedder. Los embeddings reales de texto son anisótropos y pueden tener mayor dispersión; si un embedder concreto la tiene es una cuestión empírica que este repositorio no responde |

El cruce con la señal más fuerte es d=86 (`1/sqrt(d) = 0,108`); con la segunda señal, d=100. Las 384 dimensiones de la
segunda ejecución son una configuración probada, no un umbral.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Piso de ruido frente a las señales que ordena: 0,177 con 32 dimensiones, 0,108 y 0,100 para las dos señales, 0,051 con 384 dimensiones." src="assets/brand/chart-es-light.svg" width="100%">
</picture>

## Qué aporta

1. **Un modelo nulo computable** del piso de ruido de la similitud coseno (la escala `1/sqrt(d)`) y de cómo responde un
   disparador Goldilocks a una brecha de un sigma, rederivado desde cero en cada ejecución y fijado por pruebas.
2. **Una calibración declarada** de un sistema real de ordenación de memoria, con el número, el método, la fuente y la
   fecha de verificación ([`data/measurements.json`](data/measurements.json)). Es evidencia por declaración, no por
   reejecución.
3. **Una bibliografía puente** entre dos literaturas que, en una búsqueda fechada (2026-08-01, no reproducible bit a
   bit), no se citaban: el noisy-TV clásico (aprendizaje por refuerzo) y la instrumentación de la motivación intrínseca
   de agentes LLM ([`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md)). La auditoría de ocho sistemas en uso pertenece a
   `noisy-tv-measurement-channel`.

## De un vistazo

| Pregunta | Respuesta |
|---|---|
| Números principales | `0,177` (d=32) · `0,051` (d=384) · cruce d=86 y d=100 · escenario de un sigma `0,58`, media bajo error gaussiano cerca de `0,22` |
| Reproducibilidad | determinista en la precisión publicada (semilla 0, tres decimales); un punto de entrada, `run_all.py` |
| Pruebas | 12 en `tests/` (valores reproducidos, ley de escala, determinismo, comprobación del código frente a los datos) y 5 en `assets/brand/` (los números dibujados aquí) |
| Integridad | un `chain_hash` sobre 10 archivos ([`output/hash-chain.md`](output/hash-chain.md)); vea "Integridad" para lo que deja fuera |
| Prerregistro | predicciones y criterio de decisión en borrador, [`data/PREREGISTRATION.md`](data/PREREGISTRATION.md); el propio borrador dice que aún no es vinculante |
| Estado | v1.0.0, archivada en Zenodo, DOI de concepto [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607) |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/noisy-tv-instrumentation.git && cd noisy-tv-instrumentation
pip install -r code/requirements.txt pytest
python make_provenance.py --verify   # compruebe primero el sello versionado
python run_all.py                    # recalcula, prueba, vuelve a sellar y verifica
```

![Grabación de terminal: se verifica el sello y luego run_all.py recalcula los números, ejecuta las pruebas y verifica otra vez.](assets/demo/verify-light.gif)

Salida esperada del segundo comando:

```text
[1/3] results.json written: {'d32': 0.177, 'd384': 0.051} / {'sigma_input': 0.177, 'gap': 0.177, 'intensity': 0.58}
[2/3] test suite green
[3/3] provenance chain built and verified
```

`run_all.py` **rehace** el sello antes de verificarlo; por eso ejecute `--verify` antes: un sello rehecho siempre
concuerda consigo mismo.

## Resultados (semilla 0, 20.000 pares por dimensión)

| Magnitud | Valor | De dónde sale |
|---|---|---|
| Piso de ruido del coseno, d=32 | **0,177** | `code/noise_floor.py` (simulación); el embedder de hash privado se declaró con el mismo valor |
| Piso de ruido del coseno, d=384 | **0,051** | simulación; el modelo ONNX privado se declaró en 0,050 |
| Señal de ordenación: un día de decaimiento de la memoria | 0,108 | calibración declarada (evidencia congelada) |
| Señal de ordenación: un punto de importancia | 0,100 | calibración declarada (evidencia congelada) |
| Brecha fantasma con cobertura total, un sigma, d=32 | **0,177 -> intensidad 0,58** | `code/gap_intensity.py`, por construcción |
| Cruce: piso = señal | d = 86 (0,108), d = 100 (0,100) | `1/sqrt(d)` |

![Piso de ruido frente a la dimensión](output/figures/fig1-noise-floor.png)

*Figura 1. Etiquetas en inglés. Regenerada por [`scripts/make_figures.py`](scripts/make_figures.py), una afirmación por figura.*

## Qué se afirma y qué no

- **Se afirma:** la dispersión `~1/sqrt(d)` del coseno entre vectores unitarios isótropos independientes, reproducida
  aquí; que con d=32 supera las dos señales de ordenación declaradas; que un disparador Goldilocks alimentado con una
  brecha de un sigma paga 0,58 de su máximo. La aritmética se rederiva aquí.
- **No se afirma:** que los embeddings reales de texto se comporten como vectores gaussianos isótropos; que la
  dispersión entre textos sin relación sea el error de una ejecución a otra de cualquier embedder; que 0,58 sea una
  intensidad típica o esperada; que algún framework de agentes publicado esté roto. El barrido de literatura muestra un
  patrón usado sin tratamiento de ruido en la búsqueda que cubrió, que es la brecha que aborda el artículo.
- **Congelados, no reejecutables:** las mediciones in situ del sistema privado, el barrido de literatura y la temperatura
  de muestreo (0,8). Vea el contrato de los dos sellos en [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Límites conocidos

| Límite | Efecto para quien lee |
|---|---|
| La dispersión calculada es entre vectores independientes, no entre observaciones repetidas de una misma magnitud | El 0,177 es una dispersión de modelo nulo; solo se vuelve error de medición si el propio embedder es ruidoso, lo que uno determinista no es |
| La brecha fantasma se fija en un sigma por construcción | 0,58 es un ejemplo de sensibilidad, no un comportamiento medido; la media es de cerca de 0,22 |
| Las dos señales de ordenación y el 0,177 y 0,050 del sistema privado son declarados | El orden "ruido por encima de la señal" depende de que ambos estén en la misma escala, lo que aquí no se muestra |
| La ley de escala exige isotropía | Un embedder cuyos vectores viven en un subespacio de pocas dimensiones tiene mayor dispersión que `1/sqrt(d)` |
| Las pruebas de `tests/` fijan los valores reproducidos, el orden de las dos señales y el determinismo | No comprueban los valores declarados. Las pruebas de `assets/brand/` atan 0,108 y 0,100 a las imágenes, pero el valor ONNX privado 0,050 y la temperatura 0,8 no se comprueban en ningún sitio: cambiarlos deja la suite en verde |
| El prerregistro es un borrador | Su propio texto dice que las predicciones se vuelven vinculantes al sellarse en la primera versión etiquetada y el registro de enmiendas aún dice "aún no vinculante"; no se especifican tamaños de muestra ni tolerancias |
| Entorno | Registrado con Python 3.14.6 y numpy 2.4.6 ([`requirements.lock`](requirements.lock)); la garantía es repetibilidad a tres decimales, no igualdad bit a bit entre plataformas |

## Integridad

Un `chain_hash` sella **10 archivos**: `code/*.py` (2), `code/requirements.txt`, `tests/*.py` (4),
`data/measurements.json`, `data/PREREGISTRATION.md` y `output/results.json`. **No** cubre `run_all.py`,
`make_provenance.py`, `scripts/make_figures.py`, `pyproject.toml`, este README, la documentación, los flujos de CI, las
figuras, las imágenes de esta página ni el `requirements.lock`. El sello prueba que esos 10 archivos no han cambiado
desde el sellado; no prueba su fecha histórica (no hay sello de tiempo externo).

```bash
python make_provenance.py --verify   # OK: chain_hash verified
```

El CI ([`ci.yml`](.github/workflows/ci.yml)) verifica la cadena versionada, repite la replicación en Python 3.11 y 3.12
y ejecuta los linters en un trabajo aparte.

## Estructura del repositorio

```text
run_all.py            replicación de entrada única: resultados -> pruebas -> procedencia
make_provenance.py    construye y verifica la cadena SHA-256 (output/hash-chain.md)
code/                 noise_floor.py, gap_intensity.py, requirements.txt
data/                 measurements.json (números declarados), PREREGISTRATION.md (borrador)
tests/                12 pruebas: números publicados, ley de escala, determinismo, comprobación del código frente a los datos
scripts/              make_figures.py (figuras como código, una afirmación cada una)
assets/               banner, tarjetas y gráfico del README (assets/brand) y grabaciones (assets/demo), hechos por código
output/               results.json, hash-chain.md, provenance.json, figures/
docs/                 metodología y reproducibilidad en en y pt-BR, decisiones (adr/), textos de comunidad
REPRODUCIBILITY.md    contrato de los dos sellos y las dos vías de replicación
BIBLIOGRAPHY.md       las dos literaturas y el barrido de literatura
```

## Contribuir, seguridad, licencia

[CONTRIBUTING.md](CONTRIBUTING.md) ([es](docs/community/CONTRIBUTING.es.md)) ·
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ([es](docs/community/CODE_OF_CONDUCT.es.md)) ·
[SECURITY.md](SECURITY.md) (informe las vulnerabilidades en privado) · código bajo [Apache-2.0](LICENSE), datos,
figuras y documentación bajo [CC BY 4.0](LICENSES/CC-BY-4.0.txt); detalles de atribución en [`NOTICE`](NOTICE).

## Autor

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Cómo citar

```bibtex
@software{flores_noisy_tv_instrumentation_2026,
  author    = {Flores, Carlos Ulisses},
  title     = {{The Noisy TV in the Instrument: measurement-noise capture
               in the intrinsic-motivation instrumentation of LLM agents}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.21764607},
  version   = {1.0.0},
  url       = {https://github.com/ulissesflores/noisy-tv-instrumentation},
  orcid     = {0000-0002-6034-7765}
}
```

El DOI anterior es el **DOI de concepto**: siempre apunta a la versión más reciente. Para fijar el contenido exacto que
leyó, cite el DOI de la versión correspondiente, listado en el registro de Zenodo. Metadatos legibles por máquina:
[`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json).

## Referencias ancla

Burda et al. 2018 (arXiv:1808.04355, el experimento noisy-TV) · Mavor-Parker et al., ICML 2022 (arXiv:2102.04399) ·
Oudeyer & Kaplan 2007 (doi:10.3389/neuro.12.006.2007) · Schmidhuber 2008 (arXiv:0709.0674). Mapa completo:
[`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md).
