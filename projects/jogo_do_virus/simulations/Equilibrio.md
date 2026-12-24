# Natal Contaminado • Relatório de equilíbrio

O motor da v1.3 resolveu 10.000 partidas sem antídoto. Outras 15 partidas com interrogatórios aparecem em Partidas.md. O relatório mede as estratégias programadas. Pessoas podem observar a mesa, mentir e aprender a jogar de maneiras que o modelo não prevê.

## Resultados

| Grupo | Partidas | Terrorista | Cidade | Rodadas médias | Fim na primeira | Mortes por tiro por partida | Mortes por vírus por partida | Infecções impedidas por uso de algemas | Exames positivos / concluídos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Total | 10000 | 45.5% | 54.5% | 2.79 | 11.8% | 1.88 | 0.60 | 13.1% | 7880 / 35386 |
| 5 | 3334 | 49.0% | 51.0% | 2.41 | 12.5% | 1.59 | 0.36 | 16.4% | 2366 / 9294 |
| 6 | 3333 | 42.2% | 57.8% | 2.92 | 11.5% | 1.96 | 0.65 | 11.8% | 2669 / 11855 |
| 7 | 3333 | 45.2% | 54.8% | 3.03 | 11.5% | 2.08 | 0.78 | 11.0% | 2845 / 14237 |
| Algema cedo | 2000 | 49.6% | 50.4% | 3.27 | 0.0% | 1.86 | 0.77 | 21.3% | 1665 / 7753 |
| Algema tarde | 2000 | 50.8% | 49.2% | 3.25 | 0.0% | 1.82 | 0.87 | 4.9% | 1785 / 7522 |
| Cautela | 2000 | 51.4% | 48.6% | 3.26 | 0.0% | 1.82 | 0.86 | — | 1836 / 7942 |
| Pistas parciais | 2000 | 28.2% | 71.8% | 1.90 | 37.0% | 1.79 | 0.18 | — | 1229 / 5899 |
| Tiro imediato | 2000 | 47.2% | 52.8% | 2.25 | 22.1% | 2.10 | 0.29 | — | 1365 / 6270 |

## Como interpretar

Em cinco minutos de rodada, a algema aos 10 segundos impediu cerca de uma infecção em cinco usos. Aos 230 segundos, impediu aproximadamente uma em vinte. O policial precisa acertar o terrorista antes da marcação. Acertar o alvo tarde conserva a infecção marcada. Os dois grupos não usaram as mesmas sequências de alvos.

A vantagem da cidade mudou bastante quando os dois adversários tiveram pistas. Eu manteria as regras até observar algumas partidas presenciais. Em particular, vale anotar quantas partidas terminam na primeira rodada e se os participantes querem mais tempo para interrogar.

## Hipóteses

- Os tamanhos de sala alternam entre 5, 6 e 7. Cada uma das cinco estratégias aparece 2.000 vezes. A partida termina na vitória de uma das equipes. Uma falha aos 25 turnos interromperia o teste.
- O terrorista marca um vivo diferente de si entre 5 e 290 segundos após o início, com igual chance por segundo. Pode repetir um alvo já infectado. Não há transmissão automática.
- Tiro imediato significa atirar desde a primeira rodada, aos 260 segundos. Cautela significa aguardar a segunda rodada. Os dois perfis de algema trocam o primeiro tiro por algemas e atiram nas rodadas seguintes.
- Os alvos são aleatórios entre os demais vivos. Em Pistas parciais, ambos os adversários têm 20% de chance de identificar o rival em cada escolha, além da chance de acertar ao acaso. Essa hipótese artificial mede sensibilidade à informação.
- Cada participante habilitado tem 35% de chance por rodada de pedir o exame que ainda não usou. Os resultados não orientam os alvos. A taxa de positividade não mede benefício causal do exame.
- Nas 15 partidas detalhadas cada jogador habilitado tem 66% de chance de perguntar. O alvo habilitado tem 80% de chance de responder entre as três opções equiprováveis. Silêncio conta como recusa. As 10 mil partidas omitem o diálogo.
- O CSV traz uma linha por partida. Para reproduzir, execute python3 -m simulations.simular e depois python3 -m simulations.resumo no diretório do jogo. As sementes começam em 74000 para os exemplos e 83000 para a série estatística. Não há conexão com o servidor real.

