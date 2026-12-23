<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="noisy-tv-instrumentation: con 32 dimensioni, la dispersione del coseno di vettori casuali (0,177) supera due segnali di ordinamento dichiarati (0,108, 0,100)." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**Per vettori unitari casuali isotropi e indipendenti, la dispersione della similarità coseno è 1/sqrt(d): 0,177 con 32 dimensioni, più dei due segnali di ordinamento dichiarati per il punteggio di memoria di un agente.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21764607-0f766e)](https://doi.org/10.5281/zenodo.21764607)
[![CI](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml)
![codice: Apache-2.0](https://img.shields.io/badge/codice-Apache--2.0-0f766e)
![dati e docs: CC BY 4.0](https://img.shields.io/badge/dati%20e%20docs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![catena SHA-256 sigillata](https://img.shields.io/badge/sigillo-catena_SHA--256-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18545/badge)](https://www.bestpractices.dev/projects/18545)

</div>

> [!IMPORTANT]
> **Risultato.** In una simulazione di vettori unitari casuali isotropi e indipendenti, la dispersione della similarità coseno con 32
> dimensioni è **0,177**. Il segnale di ordinamento più forte dichiarato per il punteggio di memoria di un agente privato è
> **0,108**, che è minore; che i due siano sulla stessa scala non è mostrato qui. Se un trigger di curiosità leggesse un
> errore di un sigma a 32 dimensioni come divario nella copertura, pagherebbe **0,58** del suo massimo senza più nulla da
> imparare. È uno scenario condizionale, non un'osservazione: vedi "Come leggere questi numeri".

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="0,177, rumore di fondo di una similarità coseno a 32 dimensioni; 0,108, il segnale dichiarato più forte; 0,58 su 1,0, intensità del trigger per un divario posto a un sigma; d≈86, dimensione in cui il rumore di fondo scende al livello di quel segnale." src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Repository compagno, verificato per esecuzione, dell'articolo
[*Noisy-TV negli agenti LLM*](https://ulissesflores.com/it/artigos/noisy-tv-agentes) (Ulisses Flores, 2026).
L'articolo scientifico nato da esso ha un proprio pacchetto di replicazione,
[`noisy-tv-measurement-channel`](https://github.com/ulissesflores/noisy-tv-measurement-channel), con l'ambiente di test
indipendente, la pre-registrazione, l'audit di otto sistemi di memoria di agenti in uso e lo strumento di calibrazione.
Questo repository conserva il primo calcolo: la rumore di fondo, la legge di scala e lo scenario di un sigma.

## Come leggere questi numeri

Quattro cose che le immagini non dicono da sole:

| Numero | Che cos'è | Che cosa non è |
|---|---|---|
| 0,177 e 0,051 | La deviazione standard del coseno tra vettori unitari casuali **indipendenti** (un modello nullo), calcolata qui da `code/noise_floor.py` | Errore di misura ripetuta. Un embedder deterministico restituisce lo stesso coseno ogni volta che codifica lo stesso testo; qui nessun embedder è misurato ripetutamente |
| 0,58 | Il trigger `4*g*(1-g)` applicato a un divario **posto uguale a un sigma** (`code/gap_intensity.py`: `gap = 1 - (1 - sigma)`) | Un'intensità osservata. Con un errore gaussiano a media zero e deviazione standard di 0,177, l'intensità **media** è circa 0,22, il trigger non paga nulla una volta su due e raggiunge 0,58 o più circa il 16% delle volte (forma chiusa in [`code/gap_intensity.py`](code/gap_intensity.py), verificata in [`tests/test_gap_intensity.py`](tests/test_gap_intensity.py)) |
| 0,108 e 0,100 | Segnali di ordinamento di un sistema di memoria privato, **dichiarati** in [`data/measurements.json`](data/measurements.json) con data di verifica | Rieseguibili qui: il codice, la formula di punteggio e i campioni di calibrazione non sono pubblicati; che una dispersione del coseno di 0,177 sia sulla stessa scala di quei punteggi non è stabilito da questo repository |
| `1/sqrt(d)` | Esatto per vettori unitari isotropi indipendenti | Una legge per ogni embedder. Gli embedding reali di testo sono anisotropi e possono avere dispersione maggiore; se un dato embedder presenti una dispersione maggiore è una questione empirica a cui questo repository non risponde |

L'incrocio con il segnale più forte è d≈86 (`1/sqrt(86)` si arrotonda a 0,108); con il secondo segnale è d=100. Le 384 dimensioni
della seconda esecuzione sono una configurazione provata, non una soglia.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Rumore di fondo e due segnali di ordinamento dichiarati: 0,177 a 32 dimensioni, 0,108 e 0,100 per i due segnali, 0,051 a 384 dimensioni." src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Che cosa apporta

1. **Un modello nullo calcolabile** del rumore di fondo della similarità coseno (la scala `1/sqrt(d)`) e di come un
   trigger Goldilocks risponde a un divario di un sigma, riderivato da zero a ogni esecuzione e fissato da test.
2. **Una calibrazione dichiarata** di un sistema reale di ordinamento della memoria, con i valori, le unità, la fonte e la data di verifica; la formula di punteggio non è pubblicata ([`data/measurements.json`](data/measurements.json)). È evidenza per dichiarazione, non per
   riesecuzione.
3. **Una bibliografia ponte** tra due letterature, da una ricerca datata (2026-08-01, non riproducibile bit a bit): il noisy-TV classico (apprendimento per rinforzo) e la strumentazione della motivazione intrinseca
   degli agenti LLM ([`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md)). L'audit di otto sistemi in uso appartiene a
   `noisy-tv-measurement-channel`.

## In sintesi

| Domanda | Risposta |
|---|---|
| Numeri principali | `0,177` (d=32) · `0,051` (d=384) · incrocio d≈86 e d=100 · scenario di un sigma `0,58`, media sotto errore gaussiano circa `0,22` |
| Riproducibilità | deterministica alla precisione pubblicata (seme 0, tre decimali); un unico punto d'ingresso, `run_all.py` |
| Test | 16 in `tests/` (valori riprodotti, legge di scala, determinismo, verifica del codice contro i dati) e 6 in `assets/brand/` (i numeri disegnati qui) |
| Integrità | un `chain_hash` su 10 file ([`output/hash-chain.md`](output/hash-chain.md)); vedi "Integrità" per ciò che lascia fuori |
| Pre-registrazione | previsioni e criterio di decisione, [`data/PREREGISTRATION.md`](data/PREREGISTRATION.md); inclusa nel sigillo attuale, ancora contrassegnata come bozza (DRAFT) |
| Stato | ultima versione archiviata v1.0.0, DOI di concetto [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607); questo albero contiene anche correzioni successive ([`ERRATA.md`](ERRATA.md)), quindi cita il commit per i file esatti |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/noisy-tv-instrumentation.git && cd noisy-tv-instrumentation
pip install -r code/requirements.txt pytest
python make_provenance.py --verify   # controlla prima il sigillo versionato
python run_all.py                    # ricalcola, testa, risigilla, verifica
```

![Registrazione del terminale: il sigillo viene verificato, poi run_all.py ricalcola i numeri, esegue i test e verifica di nuovo.](assets/demo/verify-light.gif)

Righe da cercare nell'output di `run_all.py`:

```text
[1/3] results.json written: {'d32': 0.177, 'd384': 0.051} / {'sigma_input': 0.177, 'gap': 0.177, 'intensity': 0.58}
[2/3] test suite green
[3/3] provenance chain built and verified
```

`run_all.py` controlla prima il sigillo salvato e si ferma se un file sigillato o un risultato è cambiato; solo allora
esegue i test, rifà il sigillo e verifica di nuovo. Dopo una modifica voluta, eseguilo con `--reseal`.

## Risultati (seme 0, 20.000 coppie per dimensione)

| Grandezza | Valore | Da dove viene |
|---|---|---|
| Rumore di fondo del coseno, d=32 | **0,177** | `code/noise_floor.py` (simulazione); l'embedder di hash privato è stato dichiarato allo stesso valore |
| Rumore di fondo del coseno, d=384 | **0,051** | simulazione; il modello ONNX privato è stato dichiarato a 0,050 |
| Segnale di ordinamento: un giorno di decadimento della memoria | 0,108 | calibrazione dichiarata (evidenza congelata) |
| Segnale di ordinamento: un punto di importanza | 0,100 | calibrazione dichiarata (evidenza congelata) |
| Divario fantasma a copertura piena, un sigma, d=32 | **0,177 -> intensità 0,58** | `code/gap_intensity.py`, per costruzione |
| Incrocio: rumore di fondo = segnale | d = 86 (0,108), d = 100 (0,100) | `1/sqrt(d)` |

![Rumore di fondo contro la dimensione](output/figures/fig1-noise-floor.png)

*Figura 1. Etichette in inglese. Rigenerata da [`scripts/make_figures.py`](scripts/make_figures.py), un'affermazione per figura.*

## Che cosa si afferma e che cosa no

- **Si afferma:** la dispersione `~1/sqrt(d)` del coseno tra vettori unitari isotropi indipendenti, riprodotta qui; che
  a d=32 supera i due segnali di ordinamento dichiarati; che un trigger Goldilocks alimentato con un divario di un sigma
  paga 0,58 del suo massimo. L'aritmetica è riderivata qui.
- **Non si afferma:** che gli embedding reali di testo si comportino come vettori gaussiani isotropi; che la dispersione
  tra testi non correlati sia l'errore da un'esecuzione all'altra di un qualsiasi embedder; che 0,58 sia un'intensità
  tipica o attesa; che un framework di agenti pubblicato sia rotto. La ricerca di letteratura evidenzia una pratica ricorrente adottata
  senza trattamento del rumore nella ricerca che ha coperto, che è il divario affrontato dall'articolo.
- **Congelati, non rieseguibili:** le misure in situ del sistema privato, la ricerca di letteratura e la temperatura di
  campionamento (0,8). Vedi il contratto dei due sigilli in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Limiti noti

| Limite | Effetto per chi legge |
|---|---|
| La dispersione calcolata è tra vettori indipendenti, non tra osservazioni ripetute di una stessa grandezza | Lo 0,177 è una dispersione di modello nullo; diventa errore di misura solo se l'embedder stesso è rumoroso, cosa che uno deterministico non è |
| Il divario fantasma è fissato a un sigma per costruzione | 0,58 è un esempio di sensibilità, non un comportamento misurato; la media è circa 0,22 |
| I due segnali di ordinamento e lo 0,177 e 0,050 del sistema privato sono dichiarati | L'ordine "rumore sopra il segnale" dipende dal fatto che entrambi siano sulla stessa scala, cosa che qui non è mostrata |
| La legge di scala presuppone isotropia | I vettori isotropi in un sottospazio di k dimensioni hanno dispersione `1/sqrt(k)`, maggiore di `1/sqrt(d)`; per altri vettori anisotropi la dispersione può essere maggiore o minore |
| I test fissano i valori dichiarati | Rilevano una modifica accidentale di 0,108, 0,100, 0,050 o della temperatura 0,8; non riproducono la calibrazione privata che c'è dietro. I test di `assets/brand/` confrontano le immagini con il codice che le genera |
| La pre-registrazione è ancora contrassegnata come bozza (DRAFT) | Il suo testo rende vincolanti le previsioni quando sono sigillate nella prima versione etichettata, ma l'etichetta del file non è mai cambiata; dimensioni del campione e tolleranze non sono specificate |
| Ambiente | Il sigillo attuale è stato generato con Python 3.13.9 ([`output/hash-chain.md`](output/hash-chain.md)); [`requirements.lock`](requirements.lock) è il registro di agosto (numpy 2.4.6). La garanzia è ripetibilità a tre decimali, non uguaglianza bit a bit tra piattaforme |

## Integrità

Un `chain_hash` sigilla **10 file**: `code/*.py` (2), `code/requirements.txt`, `tests/*.py` (4),
`data/measurements.json`, `data/PREREGISTRATION.md` e `output/results.json`. **Non** copre `run_all.py`,
`make_provenance.py`, `scripts/make_figures.py`, `pyproject.toml`, questo README, la documentazione, i workflow di CI,
le figure, le immagini di questa pagina né il `requirements.lock`. Il sigillo prova che quei 10 file non sono cambiati
dalla sigillatura; non prova la loro data storica (non c'è marca temporale esterna).

```bash
python make_provenance.py --verify   # OK: chain_hash verified
```

La CI ([`ci.yml`](.github/workflows/ci.yml)) verifica la catena versionata, ripete la replicazione su Python 3.11 e
3.12 ed esegue i linter in un job separato.

## Struttura del repository

```text
run_all.py            replicazione a ingresso unico: risultati -> test -> provenienza
make_provenance.py    costruisce e verifica la catena SHA-256 (output/hash-chain.md)
code/                 noise_floor.py, gap_intensity.py, requirements.txt
data/                 measurements.json (numeri dichiarati), PREREGISTRATION.md (bozza)
tests/                16 test: numeri pubblicati, legge di scala, determinismo, verifica del codice contro i dati
scripts/              make_figures.py (figure come codice, un'affermazione ciascuna)
assets/               banner, schede e grafico del README (assets/brand) e registrazioni (assets/demo), fatti da codice
output/               results.json, hash-chain.md, provenance.json, figures/
docs/                 metodologia e riproducibilità in en e pt-BR, decisioni (adr/), testi di comunità
REPRODUCIBILITY.md    contratto dei due sigilli e le due vie di replicazione
BIBLIOGRAPHY.md       le due letterature e la ricerca di letteratura
```

## Contribuire, sicurezza, licenza

[CONTRIBUTING.md](CONTRIBUTING.md) ([it](docs/community/CONTRIBUTING.it.md)) ·
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ([it](docs/community/CODE_OF_CONDUCT.it.md)) ·
[SECURITY.md](SECURITY.md) (segnala le vulnerabilità in privato) · codice sotto [Apache-2.0](LICENSE), dati, figure e
documentazione sotto [CC BY 4.0](LICENSES/CC-BY-4.0.txt); dettagli di attribuzione in [`NOTICE`](NOTICE).

## Autore

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Pagina di questo repository](https://ulissesflores.com/it/repositorios/noisy-tv-instrumentation)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

```bibtex
@software{flores_noisy_tv_instrumentation_2026,
  author    = {Flores, Carlos Ulisses},
  title     = {{noisy-tv-instrumentation: measurement-noise capture
               in the intrinsic-motivation instrumentation of LLM agents}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.21764607},
  version   = {1.0.0},
  url       = {https://github.com/ulissesflores/noisy-tv-instrumentation},
  orcid     = {0000-0002-6034-7765}
}
```

Il DOI qui sopra è il **DOI di concetto**: punta sempre alla versione più recente. Per fissare il contenuto esatto che
hai letto, cita il DOI della versione corrispondente, elencato nel record di Zenodo. Metadati leggibili da macchina:
[`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

## Riferimenti fondamentali

Burda et al. 2018 (arXiv:1808.04355, l'esperimento noisy-TV) · Mavor-Parker et al., ICML 2022 (arXiv:2102.04399) ·
Oudeyer & Kaplan 2007 (doi:10.3389/neuro.12.006.2007) · Schmidhuber 2008 (arXiv:0709.0674). Mappa completa:
[`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md).

## Nota di correzione

**2026-12-22.** Sono state corrette frasi della 1.0.0 pubblicata che dicevano più di quanto il codice sostiene ("scenario più benigno", "rumore di misura", "ogni numero è un'asserzione di test"). Nessun numero cambia. Vedi [`ERRATA.md`](ERRATA.md).
