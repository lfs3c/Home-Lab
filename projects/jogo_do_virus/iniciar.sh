#!/bin/bash
set -e
cd "$(dirname "$0")"
python3 -B -m unittest tests.teste tests.extras
echo "Natal v1.4 • Fundo e 4 emblemas verificados"
echo 'No LaptopU abra http://127.0.0.1:8764/#teste'
echo 'Para os celulares e tablet, escolha o IP do Wi-Fi:'
for ip in $(hostname -I); do
 case "$ip" in *.*) echo "http://$ip:8764/" ;; esac
done
echo 'Para encerrar e salvar a partida, pressione Ctrl+C.'
export NATAL_IP="${NATAL_IP:-$(hostname -I | tr " " "\n" | grep -E "^192\.168\." | head -1)}"
exec python3 -B servidor.py
