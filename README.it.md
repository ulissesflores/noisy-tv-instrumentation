<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="noisy-tv-instrumentation: con 32 dimensioni, il rumore di una similarità coseno (0,177) è maggiore dei segnali che ordina (0,108, 0,100)." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**Il rumore tra vettori non correlati scende come 1/sqrt(d). Con 32 dimensioni vale 0,177, più dei due segnali di ordinamento del punteggio di memoria di un agente; letto come errore di un sigma, fa pagare a un trigger di curiosità 0,58 del suo massimo.**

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
> **Risultato.** In una simulazione di vettori unitari casuali indipendenti (seme 0, 20.000 coppie per dimensione), la
> dispersione della similarità coseno è **0,177 con 32 dimensioni** e **0,051 con 384**, la legge `1/sqrt(d)`. Prendendo
> come dichiarati i due segnali di ordinamento del punteggio di memoria di un agente privato (**0,108** per un giorno di
> decadimento, **0,100** per un punto di importanza), il rumore a 32 dimensioni è maggiore di entrambi. Letto come errore
> di un sigma nella stima della copertura di un trigger di curiosità di tipo Goldilocks, produce un divario di 0,177 e
> **0,58 dell'intensità massima** per un agente che non ha più nulla da imparare. Quest'ultimo numero è uno scenario
> condizionale, non un'osservazione: leggi "Come leggere questi numeri" prima di citarlo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="0,177, rumore di fondo di una similarità coseno a 32 dimensioni; 0,108, il segnale più forte che deve superare; 0,58 su 1,0, curiosità fabbricata dal solo rumore nello scenario di un sigma; d=86, dimensione in cui la rumore di fondo scende al livello di quel segnale." src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Repository compagno, verificato per esecuzione, dell'articolo
[*Noisy-TV em agentes LLM*](https://ulissesflores.com/artigos/noisy-tv-agentes) (in portoghese; Ulisses Flores, 2026).
L'articolo scientifico nato da esso ha un proprio pacchetto di replicazione,
[`noisy-tv-measurement-channel`](https://github.com/ulissesflores/noisy-tv-measurement-channel), con l'ambiente di test
indipendente, la pre-registrazione, l'audit di otto sistemi di memoria di agenti in uso e lo strumento di calibrazione.
Questo repository conserva il primo calcolo: la rumore di fondo, la legge di scala e lo scenario di un sigma.

## Come leggere questi numeri

Quattro cose che le immagini non dicono da sole:

| Numero | Che cos'è | Che cosa non è |
|---|---|---|
| 0,177 e 0,051 | La deviazione standard del coseno tra vettori unitari casuali **indipendenti** (un modello nullo), calcolata qui da `code/noise_floor.py` | Errore di misura ripetuta. Un embedder deterministico restituisce lo stesso coseno ogni volta che codifica lo stesso testo; il repository non misura mai due volte la stessa coppia |
| 0,58 | Il trigger `4*g*(1-g)` applicato a un divario **posto uguale a un sigma** (`code/gap_intensity.py`: `gap = 1 - (1 - sigma)`) | Un'intensità osservata. Con un errore gaussiano a media zero e deviazione standard di 0,177, l'intensità **media** è circa 0,22, il trigger non paga nulla una volta su due e raggiunge 0,58 o più circa il 16% delle volte (forma chiusa, verificata in [`assets/brand/test_brand_numbers.py`](assets/brand/test_brand_numbers.py)) |
| 0,108 e 0,100 | Segnali di ordinamento di un sistema di memoria privato, **dichiarati** in [`data/measurements.json`](data/measurements.json) con data di verifica | Rieseguibili qui: il codice, la formula di punteggio e i campioni di calibrazione non sono pubblicati; che una dispersione del coseno di 0,177 sia sulla stessa scala di quei punteggi non è stabilito da questo repository |
| `1/sqrt(d)` | Esatto per vettori unitari isotropi indipendenti | Una legge per ogni embedder. Gli embedding reali di testo sono anisotropi e possono avere dispersione maggiore; se un dato embedder presenti una dispersione maggiore è una questione empirica a cui questo repository non risponde |

L'incrocio con il segnale più forte è d=86 (`1/sqrt(d) = 0,108`); con il secondo segnale è d=100. Le 384 dimensioni
della seconda esecuzione sono una configurazione provata, non una soglia.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Rumore di fondo contro i segnali che ordina: 0,177 a 32 dimensioni, 0,108 e 0,100 per i due segnali, 0,051 a 384 dimensioni." src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Che cosa apporta

1. **Un modello nullo calcolabile** della rumore di fondo della similarità coseno (la scala `1/sqrt(d)`) e di come un
   trigger Goldilocks risponde a un divario di un sigma, riderivato da zero a ogni esecuzione e fissato da test.
2. **Una calibrazione dichiarata** di un sistema reale di ordinamento della memoria, con il numero, il metodo, la fonte
   e la data di verifica ([`data/measurements.json`](data/measurements.json)). È evidenza per dichiarazione, non per
   riesecuzione.
3. **Una bibliografia ponte** tra due letterature che, in una ricerca datata (2026-08-01, non riproducibile bit a bit),
   non si citavano: il noisy-TV classico (apprendimento per rinforzo) e la strumentazione della motivazione intrinseca
   degli agenti LLM ([`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md)). L'audit di otto sistemi in uso appartiene a
   `noisy-tv-measurement-channel`.

## In sintesi

| Domanda | Risposta |
|---|---|
| Numeri principali | `0,177` (d=32) · `0,051` (d=384) · incrocio d=86 e d=100 · scenario di un sigma `0,58`, media sotto errore gaussiano circa `0,22` |
| Riproducibilità | deterministica alla precisione pubblicata (seme 0, tre decimali); un unico punto d'ingresso, `run_all.py` |
| Test | 12 in `tests/` (valori riprodotti, legge di scala, determinismo, verifica del codice contro i dati) e 5 in `assets/brand/` (i numeri disegnati qui) |
| Integrità | un `chain_hash` su 10 file ([`output/hash-chain.md`](output/hash-chain.md)); vedi "Integrità" per ciò che lascia fuori |
| Pre-registrazione | previsioni e criterio di decisione in bozza, [`data/PREREGISTRATION.md`](data/PREREGISTRATION.md); la bozza stessa dice che non è ancora vincolante |
| Stato | v1.0.0, archiviata su Zenodo, DOI di concetto [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607) |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/noisy-tv-instrumentation.git && cd noisy-tv-instrumentation
pip install -r code/requirements.txt pytest
python make_provenance.py --verify   # controlla prima il sigillo versionato
python run_all.py                    # ricalcola, testa, risigilla, verifica
```

![Registrazione del terminale: il sigillo viene verificato, poi run_all.py ricalcola i numeri, esegue i test e verifica di nuovo.](assets/demo/verify-light.gif)

Output atteso del secondo comando:

```text
[1/3] results.json written: {'d32': 0.177, 'd384': 0.051} / {'sigma_input': 0.177, 'gap': 0.177, 'intensity': 0.58}
[2/3] test suite green
[3/3] provenance chain built and verified
```

`run_all.py` **rifà** il sigillo prima di verificarlo; per questo esegui prima `--verify`: un sigillo rifatto concorda
sempre con se stesso.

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
| La legge di scala richiede isotropia | Un embedder i cui vettori vivono in un sottospazio di poche dimensioni ha dispersione maggiore di `1/sqrt(d)` |
| I test di `tests/` fissano i valori riprodotti, l'ordine dei due segnali e il determinismo | Non verificano i valori dichiarati. I test di `assets/brand/` legano 0,108 e 0,100 alle immagini, ma il valore ONNX privato 0,050 e la temperatura 0,8 non sono verificati da nessuna parte: cambiarli lascia la suite verde |
| La pre-registrazione è una bozza | Il suo stesso testo dice che le previsioni diventano vincolanti quando sigillate nella prima versione etichettata e il registro degli emendamenti dice ancora "non ancora vincolante"; dimensioni del campione e tolleranze non sono specificate |
| Ambiente | Registrato con Python 3.14.6 e numpy 2.4.6 ([`requirements.lock`](requirements.lock)); la garanzia è ripetibilità a tre decimali, non uguaglianza bit a bit tra piattaforme |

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
tests/                12 test: numeri pubblicati, legge di scala, determinismo, verifica del codice contro i dati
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
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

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

Il DOI qui sopra è il **DOI di concetto**: punta sempre alla versione più recente. Per fissare il contenuto esatto che
hai letto, cita il DOI della versione corrispondente, elencato nel record di Zenodo. Metadati leggibili da macchina:
[`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

## Riferimenti fondamentali

Burda et al. 2018 (arXiv:1808.04355, l'esperimento noisy-TV) · Mavor-Parker et al., ICML 2022 (arXiv:2102.04399) ·
Oudeyer & Kaplan 2007 (doi:10.3389/neuro.12.006.2007) · Schmidhuber 2008 (arXiv:0709.0674). Mappa completa:
[`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md).

## Nota di correzione

**2026-12-22.** Sono state corrette frasi della 1.0.0 pubblicata che dicevano più di quanto il codice sostiene ("scenario più benigno", "rumore di misura", "ogni numero è un'asserzione di test"). Nessun numero cambia. Vedi [`ERRATA.md`](ERRATA.md).
