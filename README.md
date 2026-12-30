# Agregado de quatro antenas patch a 3,2 GHz

Uma antena sozinha espalha a energia. Várias em fila, alimentadas em conjunto, concentram-na numa direção. Este projeto calcula esse efeito em Python e aplica-o a um agregado de quatro antenas patch, desenhado e simulado no CST Studio Suite.

![Agregado de quatro antenas patch e a rede que as alimenta](imagens/agregado.png)

## Resultados da simulação

| | Valor |
|---|---:|
| Frequência de projeto | 3,2 GHz |
| Ganho realizado | 13,41 dBi |
| Diretividade | 13,66 dBi |
| Eficiência de radiação | 94,62 % |
| Reflexão mínima (S₁₁) | −41,28 dB, a 3,204 GHz |
| Largura de banda (S₁₁ abaixo de −10 dB) | 78 MHz, de 3,165 a 3,243 GHz |

São valores de simulação: a antena não foi fabricada nem medida.

![Coeficiente de reflexão](imagens/s11.png)

![Diagrama de radiação a três dimensões](imagens/radiacao-3d.png)

## Como foi desenhado

- **Substrato:** permissividade relativa de 2,2 e espessura de 2,1 mm.
- **Antenas:** quatro patches com 31,63 mm de comprimento, a 0,75 comprimentos de onda umas das outras.
- **Alimentação:** a linha entra 6,44 mm dentro de cada patch (*inset feed*) para se aproximar dos 50 Ω.
- **Rede:** linhas de 50, 70 e 100 Ω, com transformadores de um quarto de onda, para que as quatro antenas recebam o sinal em fase.

## A teoria, em Python

A primeira parte usa o diagrama de uma antena medida em câmara anecoica, a 1,9 GHz, e calcula o que acontece com 16 iguais em fila, separadas de 0,6 comprimentos de onda e com −30° de fase entre elas. O diagrama total é o da antena vezes o fator do agregado:

![Fator do elemento, fator do agregado e diagrama total](imagens/diagramas.png)

- O máximo do fator de agregado aponta para **81,9°**.
- Para o apontar a 75°, a fase entre antenas passa a ser **−55,9°**: roda-se o feixe sem mexer nas antenas.

## O que há aqui

| Pasta | Conteúdo |
|---|---|
| [`cst/`](cst) | Projeto do agregado, para abrir no CST Studio Suite |
| [`python/`](python) | Cálculo do fator de elemento, do fator de agregado e do diagrama total |
| [`relatorio/`](relatorio) | [Relatório](relatorio/relatorio.pdf) e [apresentação](relatorio/apresentacao.pdf) |
| [`docs/`](docs/enunciado.pdf) | Enunciado |

O programa `fator_de_agregado_grupo6.py` corre sozinho. Os outros dois precisam do ficheiro `DR6.csv`, com as medições da antena, que não está incluído. O projeto CST vem sem os resultados guardados: é preciso voltar a correr a simulação.

## Contexto

Trabalho prático de Antenas, da Licenciatura em Engenharia Eletrotécnica e das Telecomunicações da Escola Superior de Tecnologia de Castelo Branco, 2025/2026. O enunciado é do docente da unidade curricular e está aqui com a sua autorização.

Autores: Daizi Edwinka Asse e Echarme Kaya.
