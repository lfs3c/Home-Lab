"""Gera a interface sem demonstrações para a imagem Docker."""
from pathlib import Path
import sys
html=Path('index.html').read_text()
def remove(a,b):
    global html
    left=html.index(a)
    html=html[:left]+html[html.index(b,left):]
remove('let preview=', 'onhashchange=')
remove(" if(mode==='teste'){","if(!mode){")
remove(' if(preview>=0){',' last=hash}')
remove('const questions=', 'const roles=')
remove('let offline=', 'function session(')
html=html.replace("offline?choose(location.hash.slice(1)):location.reload()","location.reload()")
html=html.replace(" if(preview>=0)return simulate(a,data)","").replace(" if(offline&&preview<0){standalone();return}","").replace("if(!offline)setTimeout","setTimeout")
html=html.replace('''+btn('Teste individual',"location.hash='teste'",true)''','')
html=html.replace("onhashchange=()=>location.reload()", """if(!['','mesa','narrador','jogar'].includes(mode))location.replace('/')
onhashchange=()=>location.reload()""")
assert all(x not in html for x in ('preview','simulate(','Teste individual','demoMenu','offline'))
Path(sys.argv[1]).write_text(html)
