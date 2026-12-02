# libras-alfabeto

O alfabeto manual da **Libras** (Língua Brasileira de Sinais), em forma de dataset aberto e de uma pequena
biblioteca Python sem dependências. Cada dado cita a sua fonte.

*English summary below.*

## Por que existe

Esta biblioteca vem do **Mãozinha**, um app Android que ensina o alfabeto manual da Libras, disponível na
[Google Play](https://play.google.com/store/apps/details?id=br.com.neweraproduction.maozinha). Este repositório
separa do app a parte que serve para qualquer pessoa: os dados do alfabeto, conferidos em fontes, com testes. Assim,
outros apps, sites e materiais de aula podem usar a mesma base, e correções da comunidade surda e de intérpretes
chegam a todos.

Este repositório **não** contém o código do app.

## O que tem

- `src/libras_alfabeto/data/alfabeto.json`: as 27 letras manuais, quais têm movimento e os pares de letras com
  diferença mínima de forma de mão, com as fontes.
- `libras_alfabeto`: funções para consultar esses dados e para dividir uma palavra nas letras que se soletram.
- `tests/`: testes que travam os dados nas fontes (por exemplo, exatamente 27 letras e exatamente sete com movimento).

## Uso

```python
import libras_alfabeto as la

len(la.LETTERS)                                  # 27
[l.letter for l in la.letters_with_movement()]   # ['Ç', 'H', 'J', 'K', 'X', 'Y', 'Z']
la.get_letter("ç").has_movement                  # True

for par in la.minimal_pairs_for("V"):            # pares que confundem quem está aprendendo
    print(par.letters, par.description_pt)
# ('V', 'W') quantidade de dedos
# ('U', 'V') adução vs. abdução dos dedos

la.spell("Mãozinha", strict=False)               # letras a soletrar: M A O Z I N H A
```

Com `strict=True` (o padrão), `spell` recusa o que não for uma das 27 letras. Com `strict=False`, a vogal acentuada
vira a letra sem acento (o acento não é representado) e o resto é ignorado.

## Instalar e testar

Requer Python 3.10 ou mais novo. Não tem dependências.

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## Fontes

| Dado | Fonte |
| --- | --- |
| Referência oficial da língua | [Dicionário da Língua Brasileira de Sinais, versão 3](https://dicionario.ines.gov.br/), do **INES** (Instituto Nacional de Educação de Surdos), linkado como "Dicionário de Libras" no [portal do INES](https://www.gov.br/ines/pt-br/) |
| Reconhecimento legal da Libras | [Lei nº 10.436, de 24 de abril de 2002](https://www.planalto.gov.br/ccivil_03/leis/2002/l10436.htm) |
| 27 letras, as sete com movimento e os pares de diferença mínima | Batista-Souza, C.; Silva, C. C.; Xavier, A. N. [Processos fonológicos na soletração manual em libras](https://doi.org/10.47627/gradus.v9i1.190). *Gradus*, v. 9, n. 1, 2024 |

O dicionário do INES é a referência para ver cada sinal. Ele não tem uma página própria do alfabeto manual, por isso
os números do alfabeto vêm do artigo revisado por pares acima. A ordem das letras (Ç logo depois de C) é uma convenção
deste dataset, não das fontes.

O dataset **não** traz imagens nem descrições da forma da mão: elas exigem revisão de pessoas surdas e intérpretes, e
não serão adicionadas sem fonte. Variações regionais existem e não estão representadas.

## Contribuir

Correções são bem-vindas, principalmente de pessoas surdas, intérpretes e professores de Libras. Toda mudança nos dados
precisa citar uma fonte e manter os testes passando.

## Licença

[MIT](LICENSE) para o código e os dados deste repositório. As fontes citadas pertencem aos seus autores.

---

## English summary

`libras-alfabeto` is a small, dependency-free dataset and Python library for the manual alphabet of **Libras**
(Brazilian Sign Language). It records the 27 manual letters, the seven letters that involve movement
(Ç, H, J, K, X, Y, Z) and the letter pairs whose handshapes differ in a single feature. Every fact is tied to a
source: the official dictionary published by **INES** (Brazil's National Institute for Deaf Education) as the
reference for the language, and a 2024 peer-reviewed article for the alphabet data.

It comes from **Mãozinha**, an Android app that teaches the Libras alphabet, available on
[Google Play](https://play.google.com/store/apps/details?id=br.com.neweraproduction.maozinha). It was split out so other apps,
websites and teachers can reuse a checked, tested base. The app's own code is not included. MIT licensed.
