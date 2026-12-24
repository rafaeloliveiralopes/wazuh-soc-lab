# Instalação e validação propostas

1. Crie uma VM Ubuntu Server dedicada em rede separada da Kali-Secure. Confira a distribuição e os recursos exigidos no [Quickstart oficial](https://documentation.wazuh.com/current/quickstart.html). Registre versão, recursos e data. Faça um snapshot antes da instalação.
2. Na VM, use a instalação nativa all-in-one do guia oficial para reunir manager, indexer e dashboard. Permita saída para obter pacotes somente durante a preparação. Não encaminhe portas públicas. Restrinja o painel à rede administrativa e guarde credenciais fora do Git.
3. Verifique os serviços e o relógio dentro da VM.

```bash
systemctl is-active wazuh-manager wazuh-indexer wazuh-dashboard
timedatectl status
sudo journalctl -u wazuh-manager -n 30 --no-pager
```

4. Para o exercício local, confirme que a versão instalada oferece syscheck no manager Linux. Na VM, como usuário comum, prepare o diretório com o comando abaixo.

```bash
sudo install -d -m 0750 -o "$(id -un)" /opt/soc-lab/fim
```

5. Faça uma cópia privada de /var/ossec/etc/ossec.conf. Insira o [fragmento](../configurations/fim.xml) dentro de syscheck, confirme que o módulo está ativo e reinicie o manager com `sudo systemctl restart wazuh-manager`. Se falhar, restaure a cópia e reinicie. Aguarde a conclusão da varredura inicial.
6. Execute `sh scripts/fim.sh` na raiz do clone dentro da VM. Confira cada mudança no painel antes de avançar. Se faltar um evento, confira o período UTC, o caminho, a coleta local e os logs do manager. Registre lacunas.
7. Para analisar uma exportação JSONL 4.x compatível, use `python3 scripts/triagem.py < private/amostra.jsonl`. Cada linha precisa de agent.id e rule.id como strings numéricas e rule.level inteiro. Outros esquemas exigem adaptação. O script não se conecta ao painel.

[Referência de FIM](https://documentation.wazuh.com/current/user-manual/capabilities/file-integrity/index.html)
