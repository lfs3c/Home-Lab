from servidor import *
import unittest
class Test(unittest.TestCase):
    def setUp(self,n=5):
        self.g=g=Game()
        self.t=0
        self.admin=g.action(dict(a='claim'),0)['token']
        self.tablet={'key':g.action(dict(a='pair',code=g.code),0)['token']}
        self.do('setup',n=n,seconds=120)
        for i in range(n): self.do('join','',name=f'Pessoa{i}')
        self.do('start')
        self.c,self.p,self.b=([p for p in g.players.values() if p['role']==role] for role in (C,P,T))
        self.p,self.b=self.p[0],self.b[0]
    def do(self,a,user=None,**kw):
        token=self.admin if user is None else user and user['key']
        return self.g.action(dict(a=a,token=token,version=self.g.version,**kw),self.t)
    def end(self):
        self.t=self.g.end
        self.do('state')
        self.do('publish')
        if not self.g.win:self.do('start')
    def test_cuffs(self):
        self.do('aim',self.b,target=self.p['id'])
        self.do('aim',self.p,target=self.b['id'])
        with self.assertRaises(ValueError):self.do('cuff',self.p,target=self.b['id'])
        self.do('aim',self.p)
        self.t=59.999
        self.do('cuff',self.p,target=self.b['id'])
        for u in (self.b,self.p):
            with self.assertRaises(ValueError):self.do('aim',u,target=self.c[0]['id'])
        self.end()
        self.assertEqual(self.p['virus'],1)
        with self.assertRaises(ValueError):self.do('cuff',self.p,target=self.b['id'])
    def test_cuff_first(self):
        self.do('cuff',self.p,target=self.b['id'])
        with self.assertRaises(ValueError): self.do('aim',self.b,target=self.p['id'])
        self.end()
        self.assertFalse(self.p['virus'])

    def test_last_target_locked(self):
        u,v=self.c[:2]
        self.do('aim',self.b,target=u['id'])
        self.do('aim',self.b,target=v['id'])
        self.do('cuff',self.p,target=self.b['id'])
        with self.assertRaises(ValueError): self.do('aim',self.b)
        self.assertFalse(v['virus'])
        self.end()
        self.assertEqual((u['virus'],v['virus']),(0,1))

    def test_cancel_before_cuff(self):
        self.do('aim',self.b,target=self.p['id'])
        self.do('aim',self.b)
        self.do('cuff',self.p,target=self.b['id'])
        self.end()
        self.assertFalse(self.p['virus'])

    def test_pause(self):
        self.t=60
        self.do('pause')
        self.t=900
        self.do('resume')
        with self.assertRaises(ValueError):self.do('cuff',self.p,target=self.b['id'])
        self.t+=60
        with self.assertRaises(ValueError):self.do('test',self.p)
    def test_priority(self):
        self.do('aim',self.b,target=self.p['id'])
        self.do('test',self.p)
        self.t=120
        self.assertEqual(self.do('state',self.p)['test'],'Pendente')
        self.end()
        self.assertIn('Positivo',self.do('state',self.p)['test'])
        with self.assertRaises(ValueError): self.do('test',self.p)
        self.end()
        self.do('aim',self.p,target=self.b['id'])
        self.end()
        self.assertEqual(self.g.win,T)
        self.assertFalse(self.b['dead'])
    def test_threshold(self):
        for n in (5,6,7):
            self.setUp(n)
            for i in range((n-2)//2+1):
                self.assertFalse(self.g.win)
                self.do('aim',self.p,target=self.c[i]['id'])
                self.end()
            self.assertEqual(self.g.win,T)
    def test_all(self):
        for u in self.c:
            self.do('aim',self.b,target=u['id'])
            self.end()
        self.end()
        self.end()
        self.assertEqual(self.g.win,T)
        self.assertEqual(self.g.kills,0)
    def test_good(self):
        self.do('aim',self.p,target=self.b['id'])
        self.end()
        self.assertEqual(self.g.win,'Cidadãos e Policial')
    def test_secret(self):
        u,v,w=self.c
        self.do('notes',u,text='abc')
        self.do('chat',u,text='duvida')
        q=self.do('state')['chat'][0]
        self.assertEqual(set(q),{'text','reply','id'})
        self.do('reply',id=q['id'],text='ok')
        self.assertFalse(self.do('state',w)['chat'])
        self.assertEqual(self.do('state',u)['chat'][0]['reply'],'ok')
        for x in (u,w):self.do('ask',x,target=v['id'],index=1)
        inbox=self.do('state',v)['inbox']
        self.assertEqual(len(inbox),2)
        self.assertNotIn('from',inbox[0])
        self.do('answer',v,id=inbox[0]['id'],answer='Sim')
        self.do('aim',self.p,target=v['id'])
        self.t=120
        self.assertFalse(self.do('state',u)['history'])
        self.assertFalse(self.do('state','')['log'])
        self.assertNotIn('left',self.do('state',u))
        self.end()
        self.assertEqual(self.do('state',v),dict(eliminated=True))
        self.assertEqual(self.do('state',u)['history'][0][-1],'Sim')
        self.assertEqual(self.do('state',w)['history'][0][-1],'Me nego a responder')
        with self.assertRaises(ValueError):self.do('ask',u,target=w['id'],index=1)
        self.do('reset')
        self.assertNotIn('role',self.do('state',u))
class Interface(unittest.TestCase):
    def test_arte_natal(self):
        import base64
        html=Path("index.html").read_text()
        self.assertIn("Natal v1.5",html)
        self.assertIn("Jogo criado por: Leandro Freitas",html)
        self.assertIn("Como jogar • ações e privacidade",html)
        self.assertEqual(html.count("data:image/png;base64,"),5)
        art=html.split("body:not(.normal)::after,body:not(.normal) main::before{")[1]
        png=base64.b64decode(art.split("base64,")[1].split('"')[0],validate=True)
        self.assertTrue(png.startswith(b"\x89PNG") and png.endswith(b"IEND\xaeB`\x82"))
        self.assertGreater(len(png),2000000)

if __name__=='__main__':unittest.main()
