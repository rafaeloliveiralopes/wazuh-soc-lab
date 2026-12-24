#!/bin/sh
set -eu
cd /opt/soc-lab/fim
file=$(mktemp ./exercicio.XXXXXXXX)
printf 'Criado %s. Confira o painel e pressione Enter para modificar.\n' "$file"
read -r resposta
printf 'mudanca controlada\n' >> "$file"
printf 'Confira a alteração e pressione Enter para excluir o arquivo de teste.\n'
read -r resposta
rm -- "$file"
