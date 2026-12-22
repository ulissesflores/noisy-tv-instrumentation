# Metodologia

## O que é medido

Duas grandezas, ambas adimensionais:

1. **Piso de ruído do cosseno** — desvio-padrão da similaridade de cosseno entre pares de
   vetores unitários aleatórios independentes em dimensão `d` (um modelo nulo: a dispersão
   entre vetores sem relação, não o erro de repetir uma observação). Teoria: exatamente
   `1/sqrt(d)` para vetores isotrópicos. Calculado por `code/noise_floor.py` com 20.000 pares e seed fixa: `0,177` em `d=32` e `0,051` em
   `d=384`.
2. **Lacuna-fantasma** — um cenário de sensibilidade de um sigma para um gatilho de
   curiosidade Goldilocks (`4·g·(1-g)`): cobertura real igual a 1,0 (nada a aprender) lida
   com um erro de 1 sigma do piso de ruído de `d=32`, de modo que `g = sigma` por construção.
   Resultado: `g = 0,177` -> intensidade `0,58` de um máximo de 1,0 (`code/gap_intensity.py`).
   É a resposta a um erro escolhido, não um comportamento observado: com erro gaussiano de
   média zero de 0,177 a intensidade média é cerca de 0,22 e o gatilho não paga nada em
   metade das vezes.

## Proveniência dos números do sistema real

Os valores `0,177`/`0,050` (embedder hash em `d=32` e modelo ONNX em `d=384`), os sinais de
ranking `0,108` (um dia de decaimento) e `0,100` (um ponto de importância) e a temperatura
de amostragem `0,8` vêm da calibração do **daimon**, projeto privado do autor. O código
original não é publicado; este repositório contém apenas reescritas mínimas que preservam a
lógica e reproduzem os números, mais os dados medidos com data de verificação
(`data/measurements.json`).

## Limites declarados

- A demo numpy usa vetores gaussianos aleatórios — o caso ideal da teoria. Embeddings de
  texto reais têm anisotropia; o piso medido no daimon (0,177 em d=32) coincide com a
  teoria por construção do embedder hash, não por acaso universal.
- O cenário da lacuna-fantasma é um exemplo de um sigma, não o caso mais benigno nem um caso
  típico. Sob erro gaussiano de média zero, um erro para baixo de um sigma ou mais ocorre em
  cerca de 16% das vezes; este repositório não modela a distribuição real do erro de cobertura.
- O cosseno de vetores unitários independentes é limitado e só aproximadamente gaussiano (a
  densidade é proporcional a `(1 - x^2)^((d-3)/2)`); a leitura gaussiana é uma aproximação
  para o nulo isotrópico.
- A comparação entre a dispersão de 0,177 e os dois sinais de ordenação supõe que estejam na
  mesma escala; a fórmula de pontuação privada não é publicada, então isso é declarado, não
  mostrado aqui.
