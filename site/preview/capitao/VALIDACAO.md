# Capitão Royal Scots — candidato estático

- Geometria modular reconstruída com o pacote de produção V9 (anatomia, casaca, cabelos e shako), sem mosquete, mochila ou segunda correia. Novas malhas para dragona direita, faixa, placa e espada embainhada. Nenhuma sobreposição 2D.
- Referência principal: ilustração do capitão enviada pelo usuário. A dragona única à direita e o talabarte de espada concordam com a documentação geral da infantaria britânica de 1815: https://www.britishempire.co.uk/forces/13thltinf1815.htm
- 19.980 vértices e 9.184 triângulos antes da quantização do visualizador. Renderização CPU com buffer de profundidade, sem CDN.
- Teste Chromium via set_content: quatro ângulos distintos, zoom funcional, nenhum erro JavaScript. Inspeção visual seguida de ajustes no talabarte, placa e colarinho e nova inspeção.
- HTML publicado em prévia isolada na main, conferido por comparação integral com a cópia local. SHA-256 local: 316b3b101fbecd9001fccac48378d5d222dca97817de94ed89c90ff5c13fdce1.
- Sem animações próprias, teste em Android físico ou análise geométrica exata de colisões. Rosto ainda simplificado. Aguardando aprovação artística, não é versão estável.
- V31 aprovada permanece intocada.

## R03 — revisão após feedback do usuário
- Removidas as duas malhas dos olhos, mantendo o rosto sem feições desenhadas da V31.
- Rotação anatômica da pose A e redução radial das mangas, com transformação ponderada junto ao tronco; casaca e cintura estreitadas. Calças voltaram à largura aproximada da base aprovada (98% da largura original, em vez de 84%).
- Espada com bainha de cerca de 0,94 m, suspensa no quadril esquerdo; punho deslocado à frente e ponta próxima ao tornozelo. Faixa carmesim ajustada.
- 19.896 vértices, 9.024 triângulos. Chromium: quatro ângulos distintos, zoom funcional, nenhum erro JavaScript; imagens inspecionadas. HTML idêntico nas branches development e main após upload. SHA-256 local: bb8a98d4dd6eed058a89f05ca74fbc92fd31295e841ed54929f105b35eeec7ec.
- V31 não modificada. Ainda é candidato estático, sem animações nem análise exata de colisões; publicação não significa aprovação artística.
