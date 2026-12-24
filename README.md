# Wazuh SOC Lab

Como decidir se uma alteração de arquivo exige investigação? Este laboratório combina triagem em Python, monitoramento de integridade (FIM) e registro da decisão do analista.

**Status** — A triagem funciona offline com dados sintéticos. A implantação do Wazuh e a coleta de evidências reais estão pendentes.

## Experimente em um minuto

Na raiz do projeto, com Python 3.10+ e sem dependências externas, execute

```bash
python3 -m unittest discover -s tests
python3 scripts/triagem.py < tests/sinteticos.jsonl
```

O exemplo contém três registros fictícios no formato de alertas JSONL do Wazuh 4.x. O resumo mostra primeiro um evento de nível 7 e depois dois de nível 5. Os IDs são ilustrativos. A ordenação ajuda a priorizar a leitura. A contagem considera todo o arquivo, sem janela temporal ou deduplicação. Não conclua que ocorreu um ataque pela frequência isolada.

## Arquitetura proposta

```mermaid
flowchart LR
  subgraph VM["Ubuntu Server · VM dedicada"]
    A[Logs locais e FIM] --> B[Wazuh Manager]
    B --> C[Indexer] --> D[Dashboard]
  end
  D --> E[Triagem manual]
  B -->|JSONL compatível| F[Resumo Python]
  F --> E
  E --> G[Relatório sanitizado]
```

O Omarchy hospeda a VM via KVM/libvirt. A Kali-Secure fica fora do laboratório. A primeira etapa usa coleta local no próprio servidor, sem agente remoto.

1. [Preparar a VM e validar a coleta](docs/installation.md)
2. [Investigar autenticação, integridade e incidentes](playbooks/triagem.md)
3. [Registrar a decisão](incident-reports/modelo.md)
4. [Revisar dados antes da publicação](SECURITY.md)

## English summary

A defensive SOC lab for Linux event triage and file integrity monitoring. The offline Python exercise groups synthetic alerts by severity, agent and rule. Live Wazuh validation is pending.
