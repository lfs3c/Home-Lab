# Natal Contaminado · Jogo do Vírus

Jogo presencial de dedução social para 5 a 7 jogadores e um narrador. Cada jogador usa o navegador do celular. A mesa central exibe fotos, cronômetro e resultados públicos.

**Versão 1.3 em teste local.** O pacote inclui uma configuração de Docker Compose para o LF1. A implantação ainda não foi realizada.

## Teste no LaptopU

Nesta pasta, com Python 3.10 ou superior, execute

```bash
bash iniciar.sh
```

Abra o [painel do narrador](http://127.0.0.1:8764/#narrador) e digite o código do terminal. Para explorar as telas sozinho, abra as [prévias](http://127.0.0.1:8764/#teste). No tablet, use o endereço Wi-Fi indicado no terminal, escolha **Mesa central** e toque em **Ativar som**. Os jogadores entram pelo QR Code.

## Docker Compose

A imagem remove as prévias e guarda a partida em um volume Docker. Prepare um arquivo local de configuração com o comando abaixo na primeira instalação.

```bash
cp -n .env.example .env
```

O exemplo usa apenas a interface local. Para jogar pela rede, ajuste `NATAL_IP` no arquivo `.env` para o IPv4 da interface LAN do servidor. Em seguida, execute nesta pasta

```bash
docker compose config -q
docker compose up -d --build
docker compose logs --tail 10 natal
```

O código do narrador aparece no log e muda quando o servidor reinicia. Guarde o código em privado. Acesse a porta 8764 pelo endereço configurado.

## Dados e privacidade

Use uma rede privada de confiança. O tráfego usa HTTP. A partida contém fotos, notas e sessões. O script local grava em `dados/` e o container usa o volume `partida`. Para apagar a sala, escolha **Encerrar e limpar sala** no painel. Evite compartilhar o arquivo de estado, logs e configurações locais.

## Documentação

- [Guia da versão atual](docs/guia.txt)
- [Especificação inicial e decisões de regras](docs/regras-v1.md)
- [Análise de equilíbrio](simulations/Equilibrio.md)
- [15 partidas detalhadas](simulations/Partidas.md) e [10.000 resultados simulados](simulations/Simulacoes.csv)
- [Licença do gerador QR](LICENCA-QR.txt)

## Verificação e reprodução

Execute na raiz deste projeto. As simulações usam jogadores fictícios e substituem os relatórios em `simulations/`.

```bash
python3 -B -m unittest tests.teste tests.extras
python3 -B -m simulations.simular
python3 -B -m simulations.resumo
```
