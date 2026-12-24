# Roteiros de investigação

## 01 · Falha de autenticação

Use um evento de teste já registrado na VM ou uma amostra sintética identificada. Busque a mensagem de falha no journal e compare horário UTC, serviço e origem com o painel. Examine os cinco minutos anteriores e posteriores. Houve sucesso posterior para a mesma conta? A origem é esperada? Se não houver coleta, registre a lacuna. Escalone um sucesso inexplicado após falhas para validar a sessão com o responsável.

## 02 · Alteração de arquivo

Filtre pelo caminho gerado pelo exercício FIM. Compare criação, alteração e exclusão com o horário de cada ação. Confira o hash anterior e o novo quando disponíveis. Uma mudança prevista corretamente detectada é um evento legítimo. Se houver alteração fora da janela ou em outro caminho, preserve os registros e investigue a autoria antes de intervir.

## 03 · Decisão e resposta

Escolha um evento observado. Organize uma linha do tempo em UTC e separe fatos de hipóteses. Avalie impacto e confiança independentemente do nível da regra. Para uma alteração desconhecida, proponha isolamento da VM e recuperação de uma cópia conhecida, condicionados à confirmação do incidente. Registre quem autorizou cada ação, valide a recuperação e proponha uma melhoria de detecção.

Use o [modelo](../incident-reports/modelo.md). Referência para gestão da resposta a incidentes — [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
