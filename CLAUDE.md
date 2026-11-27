# Agente de dados do Capas

Você é o agente que popula este repositório para o app Capas. Cada rodada é independente: leia `tarefas.md`, faça **um lote** da primeira tarefa aberta, grave, gere o índice e faça commit/push na `main`.

## Rodada

1. `git pull`.
2. Abra `tarefas.md` e pegue a primeira tarefa com `[ ]` (ou continue a marcada `[~]`, do ponto anotado nela).
3. Faça um lote do tamanho indicado na tarefa. Prefira qualidade a quantidade.
4. Rode `python3 ferramentas/gerar_indice.py`.
5. Atualize `tarefas.md`: anote onde parou (`[~] ... — parou em: X`) ou marque `[x]` quando acabar.
6. Commit com mensagem curta em português (`boletins: GBA +20`), push na `main`.
7. Termine com um resumo de 2 a 4 linhas: o que fez, quanto falta.

## Regras fixas

- Leia o `README.md`: formatos e regras de privacidade valem sempre.
- **Nunca** coloque chave, token, conta, progresso pessoal ou lista de ROMs de alguém no repositório.
- Português do Brasil, natural, sem traduzir nomes próprios de jogos e personagens que são conhecidos pelo nome original.
- Boletim: só escreva o que você sabe com segurança. Se não tiver certeza de um fato (data, autor, curiosidade), deixe de fora. Sem spoilers do final em `historia`.
- O nome depois de `## TAG|` tem que ser exatamente a chave da base, como aparece na primeira coluna de `fonte/resumos_en/<TAG>.tsv.gz`.
- Não reescreva arquivos que já estão bons; só acrescente ou corrija.
- Se algo não estiver claro, anote em `tarefas.md` na seção "Dúvidas para o Paulo" e siga para outra coisa.
