# Eletro Shop.moto, demo de site (Próxima IA)

Demo de prospecção. Não é o site oficial. Publicada em https://proximaia-30.github.io/eletroshop-demo/ (noindex).

## Proposta
Site de uma página para a Eletro Shop.moto (Pinhais/PR): abertura animada, galeria horizontal fixada na rolagem, catálogo com giro 360 arrastável e botões de WhatsApp por modelo. Preços "Sob consulta". Rodapé: "Demo criada pela Próxima IA".

## Direção visual (diferença)
Editorial escuro azul-marinho com laranja, moto em perfil, galeria que desliza na rolagem e seletor de modelos 360. Layout próprio, não copia o site da loja.

## Referências 21st.dev (inspiração, nenhum código copiado)
- Scroll media expansion hero: https://21st.dev/@arunachalam/components/scroll-expansion-hero
- Video Scroll Hero: https://21st.dev/@isaiahbjork/components/video-scroll-hero
- 3D gallery: https://21st.dev/@avanishverma4/components/3d-gallery
- Dynamic Gallery Hero: https://21st.dev/@muhammad-binsalman/components/dynamic-gallery-hero
Licenças: a página de cada componente não mostra licença de forma verificável. Como nenhum código foi incorporado, não há obrigação de licença, mas a verificação formal continua PENDENTE.
Princípios de movimento: https://github.com/kylezantos/design-principles (consultado como referência, não aplicado item a item).

## Fontes dos ativos
- Instagram https://www.instagram.com/eletroshop.moto/ (fotos reais da loja e do sorteio de Natal)
- CNPJ https://cnpjaberto.com.br/cnpj/57257944000166
- Marketplace https://eletrycos.com/anunciante/eletromotoshop/
- Imagens IA (rotuladas "imagem IA"): geradas no Google Flow a partir das fotos reais. O 360 da X15 usa a foto real como base. A scooter do sorteio é IA, modelo a confirmar.

## Desenvolver, testar, publicar
Site estático (index.html, products.js, img/). Teste: `python3 tests/smoke.py URL` (Playwright). Publicar: push na branch main (GitHub Pages).

## Checklist (estado em 03/12/2026)
- Aprovado: WebP, lazy loading, CLS (0,09 mobile), meta/canonical/noindex, Open Graph (og.jpg 1200x630), schema Store no código, pixels desativados, responsivo 390/820/1280, acabamento, URL publicada.
- Lighthouse mobile 94/100/100/66 (SEO 66 por causa do noindex), desktop 100/100/100/66.
- Pendente: validação no validator.schema.org e Rich Results, PageSpeed Insights oficial, ferramenta de SEO gratuita da Próxima IA, teste do cartão OG novo no WhatsApp, giro 360 do 3º e 4º modelo, fotos reais de clientes, build/lint (não se aplica: site estático sem build), issues/PR (registrados a partir deste commit).
