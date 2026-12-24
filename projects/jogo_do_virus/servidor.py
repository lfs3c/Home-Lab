import json, os, secrets, time, threading, random, re
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

os.chdir(Path(__file__).parent)
QUEST = Path('perguntas.txt').read_text().splitlines()

lock = threading.Lock()
C,P,T = 'Cidadão','Policial','Terrorista'
def uid(): return secrets.token_urlsafe(24)
def check(ok, msg='Ação indisponível'):
    if not ok: raise ValueError(msg)

class Game:
    def __init__(self):
        self.players = {}
        self.chat = {}
        self.phase = 'Configuração'
        self.n = self.round = 0
        self.theme = 'Natal Contaminado'
        self.version = uid()
        self.win = self.cuff = ''
        self.kills = 0
        self.log = []
        self.left = 0
        self.questions = {}
        self.admin = ''
        self.tablet = ''
        self.code = ''
        self.recovery = ''
        self.failures = []
        self.events=[]
        self.seen={}
        self.match=uid()
        self.dealt=None

    def record(self,text):
        self.events.append([self.round,int(self.left),text])


    def transition(self, phase):
        self.phase = phase
        self.version = uid()

    def tick(self, now):
        if self.phase == 'Em jogo':
            self.left = max(0,self.end-now)
            if not self.left:
                self.transition('Apuração')
                self.resolve()
                for p in self.players.values():
                    if p['dead'] and not p['public']: self.record(p['name']+' • morte por '+p['dead'])
                if self.win: self.record('Vitória • '+self.win)


    def resolve(self):
        people = self.players.values()
        cop = next(p for p in people if p['role']==P)
        bad = next(p for p in people if p['role']==T)
        for q in self.questions.values():
            author = self.players[q['from']]
            author['history'].append([self.round,self.players[q['to']]['name'],QUEST[q['index']],q.get('answer','Me nego a responder')])
        if bad['aim']:
            victim = self.players[bad['aim']]
            self.record(victim['name']+(' • já infectado' if victim['virus'] else ' • infecção aplicada'))
            victim['virus'] = victim['virus'] or self.round
        for p in people:
            if p['virus'] and p['virus']+2 == self.round and not p['dead']:
                p['dead']='Vírus'
        def check_win():
            if cop['dead'] or self.kills > (self.n-2)/2 or not any(p['role']==C and not p['dead'] for p in people):
                self.win=T
            elif bad['dead']: self.win='Cidadãos e Policial'
        check_win()
        if self.win: return
        for p in people:
            if not p['dead'] and p['test']=='Pendente':
                p['test']=f"Rodada {self.round} • "+('Positivo' if p['virus'] else 'Negativo')
                self.record(p['name']+' • exame '+p['test'])
        if cop['aim']:
            target=self.players[cop['aim']]
            if not target['dead']:
                target['dead']='Tiro'
                self.kills += target['role']==C
        check_win()

    def action(self,d,now):
        self.tick(now)
        a=d['a']
        token=d.get('token','')
        admin=bool(self.admin and token==self.admin)
        me=next((p for p in self.players.values() if token==p['key']),None)
        if me:self.seen[me['id']]=now
        tablet=bool(self.tablet and token==self.tablet)
        if a=='claim':
            check(not self.admin,'Já existe um narrador nesta sala.')
            self.admin=uid()
            self.code=f'{secrets.randbelow(1000000):06d}'
            self.recovery=secrets.token_hex(8)
            return dict(token=self.admin)
        if a in ('pair','recover'):
            self.failures=[t for t in self.failures if now-t<30]
            check(len(self.failures)<6,'Aguarde 30 segundos antes de tentar novamente.')
            expected=self.code if a=='pair' else self.recovery
            supplied=str(d.get('code','')).strip().lower()
            if not expected or not supplied.isascii() or not secrets.compare_digest(expected,supplied):
                self.failures.append(now)
                raise ValueError('Código inválido ou já utilizado.')
            self.failures=[]
            if a=='pair':
                self.tablet=uid()
                self.code=''
                return dict(token=self.tablet)
            self.admin=uid()
            self.recovery=secrets.token_hex(8)
            return dict(token=self.admin)
        if a=='join':
            check(self.tablet,'Aguarde a conexão da mesa central.')
            check(self.phase=='Sala' and len(self.players)<self.n,'Sala fechada')
            name=d['name'].strip()
            check(0<len(name)<=18 and all(p['name'].casefold()!=name.casefold() for p in self.players.values()),'Escolha outro nome')
            photo=d.get('photo','')
            check(not photo or re.fullmatch('data:image/jpeg;base64,[a-zA-Z0-9+/=]{1,65000}',photo))
            i=uid()
            self.players[i]=dict(name=name,id=i,key=uid(),photo=photo,dead='',public='',virus=0,role='',aim='',test='',notes='',history=[],used=[],spent=False)
            self.seen[i]=now
            self.record(name+' entrou')
            return dict(token=self.players[i]['key'])
        if a=='state':
            if not (admin or tablet or me):
                return dict(phase=self.phase,theme=self.theme,match=self.match,version=self.version,
                            n=self.n,players=[],log=[],winner='',round=0,claimed=bool(self.admin),paired=bool(self.tablet))
            result=self.view(admin,me,now)
            if admin:result.update(code=self.code,recovery=self.recovery,paired=bool(self.tablet))
            if tablet:result['tablet']=True
            return result
        check(d.get('version')==self.version,'A fase mudou. Atualize a tela.')
        if admin:
            if a=='reset':
                self.__init__()
            elif a=='newcode':
                self.code=f'{secrets.randbelow(1000000):06d}'
            elif a=='rematch':
                check(self.phase=='Fim')
                roster,config=self.players,(self.n,self.duration,self.theme,self.admin,self.seen,self.tablet,self.code,self.recovery)
                old={i:p['role'] for i,p in roster.items()}
                self.__init__()
                self.n,self.duration,self.theme,self.admin,self.seen,self.tablet,self.code,self.recovery=config
                self.dealt=old
                for i,p in roster.items():
                    self.players[i]=dict(id=i,key=p['key'],name=p['name'],photo=p['photo'],dead='',public='',virus=0,role='',aim='',test='',notes='',history=[],used=[],spent=False)
                self.transition('Sala')
                self.record('Revanche preparada')
            elif a=='setup':
                check(self.phase=='Configuração')
                n,s=int(d['n']),int(d['seconds'])
                check(n in (5,6,7) and 10<=s<=3600)
                self.n,self.duration=n,s
                self.theme='Jogo do Vírus' if d.get('normal') else 'Natal Contaminado'
                self.transition('Sala')
            elif a=='start':
                check(self.phase in ('Sala','Intervalo') and len(self.players)==self.n)
                if not self.round:
                    roles=[P,T]+[C]*(self.n-2)
                    rng=random.SystemRandom()
                    rng.shuffle(roles)
                    seats=rng.sample(list(self.players.values()),self.n)
                    while self.dealt and all(self.dealt[p['id']]==r for p,r in zip(seats,roles)):
                        rng.shuffle(roles)
                    self.dealt=None
                    for j,p in enumerate(seats):
                        p.update(role=roles[j],number=j+1)
                self.round+=1
                self.cuff=''
                self.questions={}
                for p in self.players.values(): p['aim']=''
                if self.round==1:
                    for p in self.players.values():self.record(p['name']+' • '+p['role'])
                self.end=now+self.duration
                self.left=self.duration
                self.transition('Em jogo')
            elif a=='pause' and self.phase=='Em jogo': self.transition('Pausa')
            elif a=='resume' and self.phase=='Pausa':
                self.end=now+self.left
                self.transition('Em jogo')
            elif a=='publish' and self.phase=='Apuração':
                for p in self.players.values():
                    if p['dead'] and not p['public']:
                        p['public']=p['dead']
                        self.log.append([self.round,p['name']])
                self.transition('Fim' if self.win else 'Intervalo')
            elif a=='reply':
                q=self.chat[d['id']]
                check(not q['reply'])
                q['reply']=message(d)
            else: check(False)
            if a in ('start','pause','resume','publish','setup'):
                self.record(dict(start='Início',pause='Pausa',resume='Retomada',publish='Resultados publicados',setup='Sala aberta')[a])
            return {}
        check(me and not me['public'])
        i=me['id']
        if a=='chat':
            self.chat[uid()]=dict(author=i,text=message(d),reply='')
        elif a=='notes': me['notes']=str(d['text'])[:5000]
        else:
            check(self.phase=='Em jogo' and self.cuff!=i)
            target=d.get('target','')
            if target: check(target!=i and not self.players[target]['dead'])
            if a=='aim':
                check(me['role']==T or (me['role']==P and not self.cuff))
                me['aim']=target
                self.record(me['role']+(' → '+self.players[target]['name'] if target else ' • alvo cancelado'))
            elif a=='cuff':
                check(target and me['role']==P and not me['spent'] and not me['aim'] and self.left>60)
                self.cuff=target
                me['spent']=True
                self.record('Algemas → '+self.players[target]['name'])
            elif a=='test':
                check(not me['test'])
                me['test']='Pendente'
                self.record(me['name']+' • exame solicitado')
            elif a=='ask':
                idx=int(d['index'])
                check(target and 0<=idx<len(QUEST) and idx not in me['used'] and not any(q['from']==i for q in self.questions.values()))
                me['used'].append(idx)
                self.questions[uid()]={'from':i,'to':target,'index':idx}
            elif a=='answer':
                q=self.questions[d['id']]
                check(q['to']==i and d['answer'] in ('Sim','Não','Me nego a responder'))
                q['answer']=d['answer']
            else: check(False)
        return {}

    def view(self,admin,me,now=0):
        if me and me['public'] and self.phase!='Fim': return dict(eliminated=True)
        pending=self.phase=='Apuração'
        out=dict(match=self.match,version=self.version,phase=self.phase,theme=self.theme,n=self.n,round=self.round,log=self.log,
                 winner=self.win if admin or self.phase=='Fim' else '')
        if not me: out.update(left=self.left,audio=all(Path(x).is_file() for x in ('inicio.wav','clac.wav','bip.wav')))
        out['players']=[]
        for p in sorted(self.players.values(),key=lambda p:p.get('number',0)):
            row={k:p.get(k) for k in ('id','name','number','public')}
            if not me: row.update(photo=p['photo'],cuffed=self.cuff==p['id'] and self.phase in ('Em jogo','Pausa'))
            if self.phase=='Fim':row['role']=p['role']
            if admin:row['online']=now-self.seen.get(p['id'],-100)<9
            if admin: row.update({k:p[k] for k in ('role','virus','dead','aim','test')})
            out['players'].append(row)
        if me and me['public']:return out
        if admin or me:
            out['chat']=[dict(id=k,text=q['text'],reply=q['reply']) for k,q in self.chat.items() if admin or q['author']==me['id']]
        if admin: out.update(admin=True,kills=self.kills,events=self.events)
        if me:
            i=me['id']
            out.update(id=i,role=me['role'],notes=me['notes'],aim=me['aim'],blocked=i==self.cuff,
                canCuff=not me['spent'] and self.left>60 and not me['aim'],shotLocked=bool(self.cuff and me['role']==P),
                test='Pendente' if pending and me['test'].startswith(f'Rodada {self.round} •') else me['test'],
                history=[h for h in me['history'] if not pending or h[0]!=self.round],
                available={j:q for j,q in enumerate(QUEST) if j not in me['used']},
                asked=any(q['from']==i for q in self.questions.values()),
                inbox=[dict(id=k,text=QUEST[q['index']],answer=q.get('answer','')) for k,q in self.questions.items() if q['to']==i])
        return out

def message(d):
    s=d['text'].strip()
    check(0<len(s)<=500)
    return s

DATA=Path(os.environ.get('NATAL_DATA','dados'))
def save(g):
    DATA.mkdir(mode=0o700,parents=True,exist_ok=True)
    with (DATA/'estado.tmp').open('w') as f:
        os.chmod(f.fileno(),0o600)
        json.dump({k:v for k,v in vars(g).items() if k not in ('seen','failures','end')},f,ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())
    (DATA/'estado.tmp').replace(DATA/'estado.json')

def restore():
    g=Game()
    if (DATA/'estado.json').exists():
        g.__dict__.update(json.loads((DATA/'estado.json').read_text()))
        if g.phase=='Em jogo':
            g.transition('Pausa')
            g.record('Servidor reiniciado • pausa automática')
            save(g)
    return g

def checkpoint():
    while True:
        time.sleep(1)
        with lock:
            if game.phase=='Em jogo':
                game.tick(time.monotonic())
                save(game)
game=Game()
class Handler(BaseHTTPRequestHandler):
    def send(self,b,kind='application/json'):
        self.send_response(200)
        self.send_header('Content-Type',kind)
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(b)))
        self.end_headers()
        self.wfile.write(b)
    def do_GET(self):
        if self.path=='/': self.send(Path('index.html').read_bytes(),'text/html; charset=utf-8')
        elif self.path=='/qr.js':self.send(Path('qr.js').read_bytes(),'application/javascript')
        elif self.path in ('/clac.wav','/inicio.wav','/bip.wav') and Path(self.path[1:]).exists():
            self.send(Path(self.path[1:]).read_bytes(),'audio/wav')
        else: self.send_error(404)
    def do_POST(self):
        try:
            size=int(self.headers['Content-Length'])
            check(self.path=='/api' and self.headers['Content-Type']=='application/json' and 0<size<75000)
            data=json.loads(self.rfile.read(size))
            check(isinstance(data,dict))
            with lock:
                before=game.version
                result=None
                try: result=game.action(data,time.monotonic())
                finally:
                    if game.version!=before or (data.get('a')!='state' and result is not None):save(game)
                if data.get('a')=='state' and result.get('tablet'):
                    result['lan']=os.environ.get('NATAL_IP','')
                result=json.dumps(result).encode()
        except (ValueError,KeyError,TypeError,AttributeError,RecursionError) as e:
            result=json.dumps({'error':str(e) if type(e)==ValueError else 'Pedido inválido'}).encode()
        self.send(result)
    def log_message(self,*args): pass

if __name__=='__main__':
    game=restore()
    server=ThreadingHTTPServer(('0.0.0.0',int(os.getenv('NATAL_PORT','8764'))),Handler)
    threading.Thread(target=checkpoint,daemon=True).start()
    print('Natal v1.4 • Abra o painel do narrador no celular.',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:
        with lock:
            game.tick(time.monotonic())
            save(game)
