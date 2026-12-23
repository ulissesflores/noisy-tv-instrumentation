<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="noisy-tv-instrumentation: com 32 dimensões, a dispersão do cosseno de vetores aleatórios (0,177) supera dois sinais de ordenação declarados (0,108, 0,100)." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**Para vetores unitários aleatórios isotrópicos e independentes, a dispersão da similaridade de cosseno é 1/sqrt(d): 0,177 com 32 dimensões, mais que os dois sinais de ordenação declarados para a pontuação de memória de um agente.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21764607-0f766e)](https://doi.org/10.5281/zenodo.21764607)
[![CI](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/noisy-tv-instrumentation/actions/workflows/ci.yml)
![código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-0f766e)
![dados e docs: CC BY 4.0](https://img.shields.io/badge/dados%20e%20docs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![cadeia SHA-256 selada](https://img.shields.io/badge/selo-cadeia_SHA--256-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18545/badge)](https://www.bestpractices.dev/projects/18545)

</div>

> [!IMPORTANT]
> **Resultado.** Numa simulação de vetores unitários aleatórios isotrópicos e independentes, a dispersão da similaridade de cosseno com
> 32 dimensões é **0,177**. O sinal de ordenação mais forte declarado para a pontuação de memória de um agente privado é
> **0,108**, que é menor; que os dois estejam na mesma escala não é mostrado aqui. Se um gatilho de curiosidade lesse um
> erro de um sigma com 32 dimensões como lacuna na cobertura, pagaria **0,58** do seu máximo sem nada mais a aprender. É um
> cenário condicional, não uma observação: veja "Como ler estes números".

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="0,177, piso de ruído de uma similaridade de cosseno com 32 dimensões; 0,108, o sinal declarado mais forte; 0,58 de 1,0, intensidade do gatilho para uma lacuna posta em um sigma; d≈86, dimensão em que o piso de ruído cai ao nível desse sinal." src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

Repositório-companheiro, verificado por execução, do artigo
[*Noisy-TV em agentes LLM*](https://ulissesflores.com/artigos/noisy-tv-agentes) (Ulisses Flores, 2026). O artigo
científico que nasceu dele tem pacote de replicação próprio,
[`noisy-tv-measurement-channel`](https://github.com/ulissesflores/noisy-tv-measurement-channel), com o ambiente de teste
independente, o pré-registro, a auditoria de oito sistemas de memória de agentes em uso e a ferramenta de calibração. Este
repositório guarda o primeiro cálculo: o piso de ruído, a lei de escala e o cenário de um sigma.

## Como ler estes números

Quatro coisas que as imagens não dizem sozinhas:

| Número | O que é | O que não é |
|---|---|---|
| 0,177 e 0,051 | O desvio-padrão do cosseno entre vetores unitários aleatórios **independentes** (um modelo nulo), calculado aqui por `code/noise_floor.py` | Erro de medição repetida. Um embedder determinístico devolve o mesmo cosseno toda vez que codifica o mesmo texto; nenhum embedder é medido repetidamente aqui |
| 0,58 | O gatilho `4*g*(1-g)` aplicado a uma lacuna **igualada a um sigma** (`code/gap_intensity.py`: `gap = 1 - (1 - sigma)`) | Uma intensidade observada. Com erro gaussiano de média zero e desvio-padrão de 0,177, a intensidade **média** é cerca de 0,22, o gatilho não paga nada em metade das vezes e chega a 0,58 ou mais em cerca de 16% delas (forma fechada em [`code/gap_intensity.py`](code/gap_intensity.py), conferida em [`tests/test_gap_intensity.py`](tests/test_gap_intensity.py)) |
| 0,108 e 0,100 | Sinais de ordenação de um sistema de memória privado, **declarados** em [`data/measurements.json`](data/measurements.json) com data de verificação | Reexecutáveis aqui: o código, a fórmula de pontuação e as amostras de calibração não são publicados; que uma dispersão de cosseno de 0,177 esteja na mesma escala dessas pontuações não é estabelecido por este repositório |
| `1/sqrt(d)` | Exato para vetores unitários isotrópicos independentes | Lei para todo embedder. Embeddings reais de texto são anisotrópicos e podem ter dispersão maior; saber se um embedder específico tem essa dispersão maior é uma questão empírica que este repositório não responde |

O cruzamento com o sinal mais forte é d≈86 (`1/sqrt(86)` arredondado dá 0,108); com o segundo sinal, d=100. As 384 dimensões da
segunda execução são uma configuração testada, não um limiar.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Piso de ruído e dois sinais de ordenação declarados: 0,177 com 32 dimensões, 0,108 e 0,100 para os dois sinais, 0,051 com 384 dimensões." src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

## Qual é a contribuição

1. **Um modelo nulo computável** do piso de ruído da similaridade de cosseno (a escala `1/sqrt(d)`) e de como um gatilho
   Goldilocks responde a uma lacuna de um sigma, rederivado do zero a cada execução e travado por testes.
2. **Uma calibração declarada** de um sistema real de ordenação de memória, com os valores, as unidades, a fonte e a data de verificação; a fórmula de pontuação não é publicada ([`data/measurements.json`](data/measurements.json)). É evidência por declaração, não por reexecução.
3. **Uma bibliografia-ponte** entre duas literaturas, feita numa busca datada (2026-08-01, não reproduzível bit a bit): o noisy-TV clássico (aprendizado por reforço) e a instrumentação da motivação intrínseca de agentes
   LLM ([`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md)). A auditoria de oito sistemas em uso pertence ao
   `noisy-tv-measurement-channel`.

## Em resumo

| Pergunta | Resposta |
|---|---|
| Números-manchete | `0,177` (d=32) · `0,051` (d=384) · cruzamento d≈86 e d=100 · cenário de um sigma `0,58`, média sob erro gaussiano cerca de `0,22` |
| Reprodutibilidade | determinística na precisão publicada (semente 0, três casas); um ponto de entrada, `run_all.py` |
| Testes | 16 em `tests/` (valores reproduzidos, lei de escala, determinismo, verificação do código contra os dados) e 6 em `assets/brand/` (os números desenhados aqui) |
| Integridade | um `chain_hash` sobre 10 arquivos ([`output/hash-chain.md`](output/hash-chain.md)); veja "Integridade" para o que ele deixa de fora |
| Pré-registro | previsões e critério de decisão, [`data/PREREGISTRATION.md`](data/PREREGISTRATION.md); incluído no selo atual, ainda marcado como rascunho (DRAFT) |
| Estado | última versão arquivada v1.0.0, DOI de conceito [10.5281/zenodo.21764607](https://doi.org/10.5281/zenodo.21764607); esta árvore traz também correções posteriores ([`ERRATA.md`](ERRATA.md)), então cite o commit para os arquivos exatos |

## Início rápido

```bash
git clone https://github.com/ulissesflores/noisy-tv-instrumentation.git && cd noisy-tv-instrumentation
pip install -r code/requirements.txt pytest
python make_provenance.py --verify   # confira primeiro o selo versionado
python run_all.py                    # recalcula, testa, refaz o selo, verifica
```

![Gravação de terminal: o selo é verificado, depois run_all.py recalcula os números, roda os testes e verifica de novo.](assets/demo/verify-light.gif)

Linhas a procurar na saída do `run_all.py`:

```text
[1/3] results.json written: {'d32': 0.177, 'd384': 0.051} / {'sigma_input': 0.177, 'gap': 0.177, 'intensity': 0.58}
[2/3] test suite green
[3/3] provenance chain built and verified
```

O `run_all.py` confere primeiro o selo guardado e para se um arquivo selado ou um resultado mudou; só então testa, refaz
o selo e verifica de novo. Depois de uma mudança intencional, rode com `--reseal`.

## Resultados (semente 0, 20.000 pares por dimensão)

| Grandeza | Valor | De onde vem |
|---|---|---|
| Piso de ruído do cosseno, d=32 | **0,177** | `code/noise_floor.py` (simulação); o embedder de hash privado foi declarado no mesmo valor |
| Piso de ruído do cosseno, d=384 | **0,051** | simulação; o modelo ONNX privado foi declarado em 0,050 |
| Sinal de ordenação: um dia de decaimento da memória | 0,108 | calibração declarada (evidência congelada) |
| Sinal de ordenação: um ponto de importância | 0,100 | calibração declarada (evidência congelada) |
| Lacuna-fantasma com cobertura total, um sigma, d=32 | **0,177 -> intensidade 0,58** | `code/gap_intensity.py`, por construção |
| Cruzamento: piso = sinal | d = 86 (0,108), d = 100 (0,100) | `1/sqrt(d)` |

![Piso de ruído contra a dimensão](output/figures/fig1-noise-floor.png)

*Figura 1. Rótulos em inglês. Regenerada por [`scripts/make_figures.py`](scripts/make_figures.py), uma afirmação por figura.*

## O que é e o que não é afirmado

- **Afirmado:** a dispersão `~1/sqrt(d)` do cosseno entre vetores unitários isotrópicos independentes, reproduzida aqui;
  que com d=32 ela supera os dois sinais de ordenação declarados; que um gatilho Goldilocks alimentado com uma lacuna de
  um sigma paga 0,58 do máximo. A aritmética é rederivada aqui.
- **Não afirmado:** que embeddings reais de texto se comportem como vetores gaussianos isotrópicos; que a dispersão
  entre textos sem relação seja o erro de uma execução para outra de qualquer embedder; que 0,58 seja uma intensidade
  típica ou esperada; que algum framework de agentes publicado esteja quebrado. A varredura de literatura mostra um
  padrão usado sem tratamento de ruído na busca que cobriu, que é a lacuna que o artigo aborda.
- **Congelados, não reexecutáveis:** as medições in situ do sistema privado, a varredura de literatura e a temperatura de
  amostragem (0,8). Veja o contrato dos dois selos em [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Limites conhecidos

| Limite | Efeito para quem lê |
|---|---|
| A dispersão calculada é entre vetores independentes, não entre observações repetidas de uma mesma grandeza | O 0,177 é uma dispersão de modelo nulo; só vira erro de medição se o próprio embedder for ruidoso, o que um determinístico não é |
| A lacuna-fantasma é fixada em um sigma por construção | 0,58 é um exemplo de sensibilidade, não um comportamento medido; a média é cerca de 0,22 |
| Os dois sinais de ordenação e o 0,177 e 0,050 do sistema privado são declarados | A ordem "ruído acima do sinal" depende de os dois estarem na mesma escala, o que não é mostrado aqui |
| A lei de escala supõe isotropia | Vetores isotrópicos dentro de um subespaço de k dimensões têm dispersão `1/sqrt(k)`, maior que `1/sqrt(d)`; em outros vetores anisotrópicos a dispersão pode ser maior ou menor |
| Os testes travam os valores declarados | Eles pegam uma mudança acidental de 0,108, 0,100, 0,050 ou da temperatura 0,8; não reproduzem a calibração privada que está por trás. Os testes de `assets/brand/` comparam as imagens com o código que as gera |
| O pré-registro ainda está marcado como rascunho (DRAFT) | O texto dele torna as previsões vinculantes quando seladas na primeira versão marcada, mas o arquivo nunca teve o rótulo trocado; tamanhos de amostra e tolerâncias não são especificados |
| Ambiente | O selo atual foi gerado com Python 3.13.9 ([`output/hash-chain.md`](output/hash-chain.md)); o [`requirements.lock`](requirements.lock) é o registro de agosto (numpy 2.4.6). A garantia é repetibilidade em três casas, não igualdade bit a bit entre plataformas |

## Integridade

Um `chain_hash` sela **10 arquivos**: `code/*.py` (2), `code/requirements.txt`, `tests/*.py` (4),
`data/measurements.json`, `data/PREREGISTRATION.md` e `output/results.json`. Ele **não** cobre `run_all.py`,
`make_provenance.py`, `scripts/make_figures.py`, `pyproject.toml`, este README, a documentação, os fluxos de CI, as
figuras, as imagens desta página nem o `requirements.lock`. O selo prova que esses 10 arquivos não mudaram desde o
selamento; não prova a data histórica (não há carimbo de tempo externo).

```bash
python make_provenance.py --verify   # OK: chain_hash verified
```

O CI ([`ci.yml`](.github/workflows/ci.yml)) verifica a cadeia versionada, repete a replicação em Python 3.11 e 3.12 e
roda os linters num job separado.

## Estrutura do repositório

```text
run_all.py            replicação de entrada única: resultados -> testes -> proveniência
make_provenance.py    constrói e verifica a cadeia SHA-256 (output/hash-chain.md)
code/                 noise_floor.py, gap_intensity.py, requirements.txt
data/                 measurements.json (números declarados), PREREGISTRATION.md (rascunho)
tests/                16 testes: números publicados, lei de escala, determinismo, verificação do código contra os dados
scripts/              make_figures.py (figuras como código, uma afirmação cada)
assets/               banner, cartões e gráfico do README (assets/brand) e gravações (assets/demo), feitos por código
output/               results.json, hash-chain.md, provenance.json, figures/
docs/                 metodologia e reprodutibilidade em en e pt-BR, decisões (adr/), textos de comunidade
REPRODUCIBILITY.md    contrato dos dois selos e as duas trilhas de replicação
BIBLIOGRAPHY.md       as duas literaturas e a varredura de literatura
```

## Contribuir, segurança, licença

[CONTRIBUTING.md](CONTRIBUTING.md) ([pt-BR](docs/community/CONTRIBUTING.pt-BR.md)) ·
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ([pt-BR](docs/community/CODE_OF_CONDUCT.pt-BR.md)) ·
[SECURITY.md](SECURITY.md) (relate vulnerabilidades em privado) · código sob [Apache-2.0](LICENSE), dados, figuras e
documentação sob [CC BY 4.0](LICENSES/CC-BY-4.0.txt); detalhes de atribuição em [`NOTICE`](NOTICE).

## Autor

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Página deste repositório](https://ulissesflores.com/repositorios/noisy-tv-instrumentation)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Como citar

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

O DOI acima é o **DOI de conceito**: ele sempre aponta para a versão mais recente. Para fixar o conteúdo exato que você
leu, cite o DOI da versão correspondente, listado no registro do Zenodo. Metadados legíveis por máquina:
[`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

## Referências-âncora

Burda et al. 2018 (arXiv:1808.04355, o experimento noisy-TV) · Mavor-Parker et al., ICML 2022 (arXiv:2102.04399) ·
Oudeyer & Kaplan 2007 (doi:10.3389/neuro.12.006.2007) · Schmidhuber 2008 (arXiv:0709.0674). Mapa completo:
[`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md).

## Nota de correção

**2026-12-22.** Foram corrigidas frases da 1.0.0 publicada que diziam mais do que o código sustenta ("cenário mais benigno", "ruído de medição", "todo número é asserção de teste"). Nenhum número muda. Veja [`ERRATA.md`](ERRATA.md).
