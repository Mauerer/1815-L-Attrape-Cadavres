# Diretriz de qualidade — 1815: L’Attrape-Cadavres

Priorizar excelência sobre velocidade. Pesquisar referências históricas, anatômicas e técnicas antes de implementar. Não usar sobreposições 2D como substituto de geometria 3D. Preservar integralmente o conteúdo aprovado.

- Desenvolver novos modelos na branch `development`.
- Manter `site/estavel/index.html` intacto enquanto não houver aprovação expressa de uma substituição.
- Renderizar frente, perfil, costas e três quartos; revisar proporções, acessórios, colisões, contatos e continuidade.
- Testar funcionalmente no navegador, incluindo controles e animações; registrar resultados e limitações.
- Corrigir defeitos antes da entrega. Sintaxe válida não equivale a qualidade artística.
- Publicar na branch principal apenas conteúdo validado. Não apresentar versões experimentais como concluídas.
- V31: referência aprovada. V32/V33: rejeitadas, não reutilizar.

## Autonomia e continuidade
- Tratar cada pedido de implementação como um ciclo completo: pesquisar, implementar, testar, inspecionar, corrigir, repetir os testes e publicar somente quando apropriado, no mesmo turno sempre que possível.
- Resolver falhas intermediárias autonomamente; não pedir uma nova mensagem do usuário para cada etapa ou correção interna.
- Agrupar decisões reversíveis de implementação e testes. Interromper para solicitar intervenção apenas quando uma permissão, decisão artística essencial ou impedimento real exigir participação do usuário.
- Registrar estado, decisões, versão estável e limitações no repositório para permitir continuidade entre chats. Entregar um resumo consolidado e honesto, sem prometer trabalho em segundo plano.
