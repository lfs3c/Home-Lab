import csv
from statistics import mean
with open('simulations/Simulacoes.csv') as f: data=list(csv.DictReader(f))
assert len(data)==10000
with open('simulations/Equilibrio.md','w') as f:
 def line(s=''):print(s,file=f)
 line('''# Natal Contaminado • Relatório de equilíbrio

O motor da v1.3 resolveu 10.000 partidas sem antídoto. Outras 15 partidas com interrogatórios aparecem em Partidas.md. O relatório mede as estratégias programadas. Pessoas podem observar a mesa, mentir e aprender a jogar de maneiras que o modelo não prevê.

## Resultados

| Grupo | Partidas | Terrorista | Cidade | Rodadas médias | Fim na primeira | Mortes por tiro por partida | Mortes por vírus por partida | Infecções impedidas por uso de algemas | Exames positivos / concluídos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|''')
 def report(v,z):
    def total(k):return sum(int(a[k]) for a in z)
    n=len(z);t=total('terrorista')/n
    blocked=f"{total('bloqueio')/total('algema'):.1%}" if total('algema') else '—'
    line(f"| {v} | {n} | {t:.1%} | {1-t:.1%} | {total('rodadas')/n:.2f} | {mean(a['rodadas']=='1' for a in z):.1%} | {total('tiros')/n:.2f} | {total('virus')/n:.2f} | {blocked} | {total('positivos')} / {total('exames')} |")
 report('Total',data)
 for group in ('jogadores','estrategia'):
    for v in sorted({a[group] for a in data}):
        report(v,[a for a in data if a[group]==v])
 line('''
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
''')
