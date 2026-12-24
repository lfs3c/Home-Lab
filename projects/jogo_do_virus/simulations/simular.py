"""Simulação isolada. Não acessa a sala, fotos ou dados salvos."""
import random, csv
from collections import defaultdict
from unittest.mock import patch
from servidor import Game, P, T, C

plans=['Tiro imediato','Algema cedo','Algema tarde','Cautela','Pistas parciais']
def run(seed,n,plan,detail=False):
    r=random.Random(seed)
    g=Game()
    now=0
    def do(user,a,**d):
        return g.action(dict(token=user['key'],a=a,version=g.version,**d),now)
    admin={'key':g.action(dict(a='claim'),0)['token']}
    g.action(dict(a='pair',code=g.code),0)
    do(admin,'setup',n=n,seconds=300)
    for name in ['Ana','Beto','Caio','Dani','Eva','Fábio','Gabi'][:n]:
        do({'key':''},'join',name=name)
    people=list(g.players.values())
    lines=[]
    stats=dict(algema=0,bloqueio=0,exames=0,positivos=0)
    while g.round<25 and not g.win:
        with patch('servidor.random.SystemRandom',return_value=r):do(admin,'start')
        cop=next(p for p in people if p['role']==P)
        bad=next(p for p in people if p['role']==T)
        alive=[p for p in people if not p['dead']]
        def others(p):return [v for v in alive if p!=v]
        if detail:
            lines.append(f'\n### Rodada {g.round}\n')
            if g.round==1:lines.append(' • '.join(p['name']+' ('+p['role']+')' for p in people)+'\n')
        def pick(p):
            pool=others(p)
            if plan==4 and r.random()<.2:return bad if p==cop else cop
            return r.choice(pool)
        t0=now
        attack=r.randint(5,290)
        cuff=g.round==1 and plan in (1,2)
        police=10 if plan==1 and cuff else 230 if cuff else 260
        moves=[(attack,bad),(police,cop)]
        for delay,u in sorted(moves,key=lambda m:m[0]):
            now=t0+delay
            if u['id']==g.cuff:
                stats['bloqueio']+=1
                if detail:lines.append('- Infecção impedida pelas algemas.')
                continue
            if u==cop and plan==3 and g.round==1:
                if detail:lines.append('- Policial aguardou uma rodada.')
                continue
            target=pick(u)
            a='cuff' if u==cop and cuff else 'aim'
            do(u,a,target=target['id'])
            stats['algema']+=int(a=='cuff')
        for p in alive:
            if p['id']==g.cuff:continue
            if not p['test'] and r.random()<.35:
                do(p,'test')
            if detail and r.random()<.66 and len(p['used'])<20:
                v=r.choice(others(p));idx=r.choice([i for i in range(20) if i not in p['used']])
                do(p,'ask',target=v['id'],index=idx)
                if v['id']!=g.cuff and r.random()<.8:
                    do(v,'answer',id=next(reversed(g.questions)),answer=r.choice(['Sim','Não','Me nego a responder']))
        now=g.end
        g.tick(now)
        do(admin,'publish')
        if detail:
            for j,t,msg in g.events:
                if j==g.round and ' • '+C!=msg[-len(C)-3:] and msg not in ['Início','Resultados publicados'] and not msg.endswith((' • '+P,' • '+T)):
                    lines.append(f'- {t//60}:{t%60:02d} restantes — {msg}')
            for p in people:
                for j,name,q,a in p['history']:
                    if j==g.round:lines.append(f"- {p['name']} perguntou a {name} “{q}” → {a}")
    assert g.win
    stats.update(exames=sum(p['test'].startswith('Rodada') for p in people),positivos=sum('Positivo' in p['test'] for p in people))
    return dict(jogadores=n,estrategia=plans[plan],rodadas=g.round,terrorista=int(g.win==T),tiros=sum(p['dead']=='Tiro' for p in people),virus=sum(p['dead']=='Vírus' for p in people),**stats),lines

if __name__=='__main__':
    with open('simulations/Partidas.md','w') as f:
        print('# Quinze partidas de teste\n\nOs nomes são fictícios. O horário indica tempo restante. Perguntas e respostas são simuladas e não orientam a escolha dos alvos. A recusa inclui silêncio.\n',file=f)
        for j in range(15):
            row,lines=run(74000+j,5+j//5,j%5,True)
            print(f"## Partida {j+1} • {row['jogadores']} pessoas • {row['estrategia']}\n",*lines,sep='\n',file=f)
    with open('simulations/Simulacoes.csv','w') as f:
        for j in range(10000):
            row,_=run(83000+j,5+j%3,j%5)
            if j==0:
                w=csv.DictWriter(f,fieldnames=row.keys());w.writeheader()
            w.writerow(row)
