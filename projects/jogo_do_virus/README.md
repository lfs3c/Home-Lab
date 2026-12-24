# Natal Contaminado · Jogo do Vírus

Jogo presencial de dedução social para 5 a 7 jogadores e um narrador. Cada jogador usa o navegador do celular. A mesa central exibe fotos, cronômetro e resultados públicos.

**Versão 1.4 em teste local.** O pacote inclui uma configuração de Docker Compose para o LF1. A implantação ainda não foi realizada.

## Teste no LaptopU

Nesta pasta, com Python 3.10 ou superior, execute

```bash
bash iniciar.sh
```

## Na festa

1. Abra o endereço do jogo no celular antes dos convidados e escolha **Painel do narrador**. O primeiro navegador que abrir o painel assume uma sala livre. Guarde a chave em **Recuperar acesso ao painel** caso precise mudar de aparelho.
2. Escolha tema, quantidade de jogadores e segundos por rodada. Toque em **Abrir sala**.
3. No tablet, abra o mesmo endereço, escolha **Abrir mesa central**, informe o código de seis dígitos exibido no celular e toque em **Vincular tablet**. O código é de uso único e só conecta a mesa.
4. Ative o som e a tela cheia. Os jogadores escaneiam o QR, escolhem nome e selfie. O QR contém apenas o endereço de entrada.
5. Com a sala cheia, toque em **Iniciar partida** no celular. A mesa substitui o QR pelo cronômetro e mantém as fotos e os nomes em círculo.

Para trocar o tablet, use **Conectar outro tablet** no narrador. O vínculo anterior expira quando o novo tablet entra. Reabra o painel no mesmo navegador, endereço e porta para retomar a sessão. A recuperação com chave privada invalida a sessão antiga. Ao encerrar e limpar a sala, os vínculos são apagados.

No LaptopU, as [prévias](http://127.0.0.1:8764/#teste) permitem testar a interface sem Docker.

## Docker Compose

A imagem remove as prévias e guarda a partida em um volume Docker. Prepare um arquivo local de configuração com o comando abaixo na primeira instalação.

```bash
cp -n .env.example .env
```

O exemplo usa apenas a interface local. Para jogar pela rede, ajuste `NATAL_IP` no arquivo `.env` para o IPv4 da interface LAN do servidor. Em seguida, execute nesta pasta

```bash
docker compose config -q
docker compose up -d --build
```

Acesse a porta 8764 pelo endereço configurado.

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
