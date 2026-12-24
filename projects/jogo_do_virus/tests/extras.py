import tempfile,unittest,wave
import servidor as sv
from tests import teste
from servidor import *

class More(unittest.TestCase):
    setUp,do,end=teste.Test.setUp,teste.Test.do,teste.Test.end

    def test_accounts(self):
        with self.assertRaises(ValueError):self.do('pair','',code='no')
    def test_expired(self):
        with self.assertRaises(ValueError):self.do('pause',self.b)
    def test_spectator(self):
        with self.assertRaises(ValueError):self.do('test','')
    def test_setup(self):
        with self.assertRaises(ValueError):self.do('setup',n=7,seconds=120)
    def test_duplicate(self):
        with self.assertRaises(ValueError):self.do('start')
    def test_deadline(self):
        self.t=120
        with self.assertRaises(ValueError):self.do('aim',self.p,target=self.b['id'])
    def test_last_second(self):
        self.t=119.99
        self.do('aim',self.p,target=self.b['id']);self.end()
        self.assertEqual(self.g.win,'Cidadãos e Policial')
    def test_publication(self):
        self.do('aim',self.p,target=self.b['id']);self.t=120
        self.assertFalse(self.do('state','')['winner'])
        self.assertTrue(self.do('state')['winner'])
    def test_reveal(self):
        self.do('aim',self.p,target=self.b['id']);self.end()
        for u in [self.tablet,self.b,self.p]:
            self.assertTrue(all(p['role'] for p in self.do('state',u)['players']))
    def test_revenge(self):
        self.do('notes',self.p,text='privado')
        self.do('chat',self.p,text='a')
        self.do('aim',self.p,target=self.b['id']);self.end()
        self.do('rematch')
        state=self.do('state',self.p)
        self.assertFalse(state['notes'] or state['chat'] or state['role'])
        self.do('start')
        self.assertFalse(self.do('state',self.p)['role']==P and self.do('state',self.b)['role']==T)
    def test_no_midgame_rematch(self):
        with self.assertRaises(ValueError):self.do('rematch')
    def test_own_shot(self):
        with self.assertRaises(ValueError):self.do('aim',self.p,target=self.p['id'])
    def test_own_infection(self):
        with self.assertRaises(ValueError):self.do('aim',self.b,target=self.b['id'])
    def test_citizen(self):
        with self.assertRaises(ValueError):self.do('aim',self.c[0],target=self.b['id'])
    def test_handcuffs(self):
        with self.assertRaises(ValueError):self.do('cuff',self.b,target=self.p['id'])
    def test_change_shot(self):
        self.do('aim',self.p,target=self.c[0]['id']);self.do('aim',self.p,target=self.b['id']);self.end()
        self.assertFalse(self.c[0]['dead'])
    def test_repeat_virus(self):
        for _ in range(3):self.do('aim',self.b,target=self.c[0]['id']);self.end()
        self.assertEqual(self.c[0]['dead'],'Vírus')
    def test_death_second_round(self):
        self.do('aim',self.b,target=self.c[0]['id']);self.end();self.end()
        self.assertFalse(self.c[0]['dead'])
    def test_double_death(self):
        self.do('aim',self.b,target=self.c[0]['id']);self.end();self.end()
        self.do('aim',self.p,target=self.c[0]['id']);self.end()
        self.assertEqual(self.g.kills,0)
    def test_cancel(self):
        self.do('aim',self.p,target=self.b['id']);self.do('aim',self.p);self.end()
        self.assertFalse(self.g.win)
    def test_cuffed_visibility(self):
        self.do('cuff',self.p,target=self.b['id'])
        self.assertEqual([p['id'] for p in self.do('state',self.tablet)['players'] if p['cuffed']],[self.b['id']])
    def test_negative(self):
        self.do('test',self.b);self.end()
        self.assertIn('Negativo',self.do('state',self.b)['test'])
    def test_duplicate_exam(self):
        self.do('test',self.c[0])
        with self.assertRaises(ValueError):self.do('test',self.c[0])
    def test_anon(self):
        self.do('ask',self.p,target=self.b['id'],index=19)
        self.assertEqual(set(self.do('state',self.b)['inbox'][0]),{'id','text','answer'})
    def test_own_ask(self):
        with self.assertRaises(ValueError):self.do('ask',self.p,target=self.p['id'],index=0)
    def test_bad_index(self):
        with self.assertRaises(ValueError):self.do('ask',self.p,target=self.b['id'],index=-1)
    def test_ask_twice(self):
        self.do('ask',self.p,target=self.b['id'],index=0)
        with self.assertRaises(ValueError):self.do('ask',self.p,target=self.b['id'],index=1)
    def test_steal_answer(self):
        self.do('ask',self.p,target=self.b['id'],index=0)
        with self.assertRaises(ValueError):self.do('answer',self.c[0],id=next(iter(self.g.questions)),answer='Sim')
    def test_edit_answer(self):
        self.do('ask',self.p,target=self.b['id'],index=0)
        for v in ('Sim','Não'):self.do('answer',self.b,id=next(iter(self.g.questions)),answer=v)
        self.end()
        self.assertEqual(self.p['history'][0][-1],'Não')
    def test_chat_pause(self):
        self.do('pause');self.do('chat',self.p,text='teste')
        self.assertEqual(self.do('state')['chat'][0]['text'],'teste')
    def test_empty_chat(self):
        with self.assertRaises(ValueError):self.do('chat',self.p,text=' ')
    def test_private_notes(self):
        self.do('notes',self.c[0],text='privado')
        self.assertNotIn('privado',str(self.do('state')))
    def test_hidden(self):
        for p in self.do('state',self.p)['players']:
            self.assertFalse(set(p)&{'role','virus','aim','test','key','notes','online'})
    def test_history(self):
        self.do('aim',self.b,target=self.p['id']);self.end()
        self.assertIn('infecção aplicada',str(self.do('state')['events']))
        self.assertNotIn('events',self.do('state',self.p))
    def test_stale(self):
        v=self.g.version;self.do('pause');self.do('resume')
        with self.assertRaises(ValueError):self.g.action(dict(a='test',version=v,token=self.p['key']),0)
    def test_disconnect(self):
        self.t=10
        self.assertFalse(any(p['online'] for p in self.do('state')['players']))
        self.do('state',self.p)
        self.assertEqual(sum(p['online'] for p in self.do('state')['players']),1)
    def test_restore(self):
        old=sv.DATA
        try:
            with tempfile.TemporaryDirectory() as d:
                sv.DATA=Path(d)
                self.t=30;self.do('aim',self.b,target=self.p['id'])
                save(self.g);self.g=restore()
                self.assertEqual((self.g.phase,self.g.left),('Pausa',90))
                self.assertEqual(self.do('state',self.b)['aim'],self.p['id'])
        finally:sv.DATA=old
    def test_full(self):
        with self.assertRaises(ValueError):self.do('join','',name='Extra')
    def test_zero(self):
        self.t=120;self.do('state');v=self.g.version;self.t=999;self.do('state')
        self.assertEqual(v,self.g.version)
    def test_audio(self):
        for f in ['clac','inicio','bip']:
            with wave.open(f+'.wav') as w:self.assertTrue(0<w.getnframes()<=w.getframerate())
    def test_six(self):
        self.setUp(6);self.assertEqual(len(self.c),4)
    def test_seven(self):
        self.setUp(7);self.assertEqual(len(self.c),5)

class Pairing(unittest.TestCase):
    def setUp(self):
        self.g=Game()
        self.key=self.call('claim')['token']
        self.code=self.call('state',self.key)['code']

    def call(self,a,token='',**extra):
        return self.g.action(dict(a=a,token=token,version=self.g.version,**extra),0)

    def test_first_host(self):
        with self.assertRaises(ValueError):self.call('claim')
        self.assertTrue(re.fullmatch('[0-9]{6}',self.code))

    def test_table_only(self):
        tablet=self.call('pair',code=self.code)['token']
        state=self.call('state',tablet)
        self.assertTrue(state['tablet'])
        self.assertFalse({'admin','code','recovery','events'} & state.keys())
        with self.assertRaises(ValueError):self.call('setup',tablet,n=5,seconds=60)

    def test_single_use(self):
        self.call('pair',code=self.code)
        with self.assertRaises(ValueError):self.call('pair',code=self.code)

    def test_new_table(self):
        old=self.call('pair',code=self.code)['token']
        self.call('newcode',self.key)
        self.call('pair',code=self.g.code)
        self.assertNotIn('tablet',self.call('state',old))

    def test_wait_for_table(self):
        self.call('setup',self.key,n=5,seconds=60)
        with self.assertRaises(ValueError):self.call('join',name='Ana')

    def test_restore_host(self):
        backup=self.g.recovery
        new=self.call('recover',code=backup)['token']
        self.assertNotIn('admin',self.call('state',self.key))
        self.assertTrue(self.call('state',new)['admin'])
        with self.assertRaises(ValueError):self.call('recover',code=backup)

    def test_saved_table(self):
        old=sv.DATA
        try:
            with tempfile.TemporaryDirectory() as d:
                sv.DATA=Path(d)
                tablet=self.call('pair',code=self.code)['token']
                save(self.g);self.g=restore()
                self.assertTrue(self.call('state',tablet)['tablet'])
                self.assertTrue(self.call('state',self.key)['admin'])
        finally:sv.DATA=old
