# Padrão visual obrigatório – Instagram @espanhanamoral

**Vigente desde 07/12/2026, por ordem do dono da conta. Vale para TODA publicação (carrossel, post e Reel), em qualquer horário, sessão, dispositivo ou automação, até que o dono peça outra mudança. Tem prioridade sobre qualquer instrução visual anterior.**

## O padrão

- Design moderno, profissional, cinematográfico e editorial, com a identidade Espanha na Moral.
- **Fotografias reais**, de alta qualidade, diretamente ligadas ao assunto (o prato, a cidade, o prédio, o transporte, o documento). Capa sempre com foto real impactante do local ou do tema.
- Paleta: fundo escuro cinematográfico `#0B0F14`, branco, cinza claro `#CDD4DC` e o amarelo da marca `#FFCD00` como único destaque.
- Tipografia: **Anton** (títulos de capa e números grandes) + **Inter** (títulos de página, texto, rótulos). Texto curto, com hierarquia clara e sem poluição.
- **Carrossel = 8 páginas**: capa + 6 páginas de conteúdo + página final de interação. Todas com foto real, mesma identidade do início ao fim, contador "01 / 08" e barra de progresso amarela.
- Crédito da foto em toda página (exigência das licenças) e linha "📷 Fotos: Wikimedia Commons (créditos nas imagens)" na legenda.
- Reels: acabamento cinematográfico, fotos/vídeos reais do tema em tela cheia com movimento suave, a mesma paleta e tipografia, legendas na tela bem distribuídas.
- Legendas do post: gancho na 1ª linha, valor, chamada específica para comentar, "Salva e manda pra…", fontes e 5 a 10 hashtags relevantes.

## Proibido

- O antigo modelo de **fundo vermelho com textos** (inclusive faixas/rodapés vermelhos) e qualquer página só de texto sem foto.
- Layouts genéricos, amadores ou repetitivos.
- Imagens sem relação direta com o assunto.
- Fotos de pessoas reais identificáveis como foco (nem famosos, nem anônimos) sem autorização.
- Publicar qualquer coisa fora deste padrão.

## Ferramentas oficiais (neste repositório)

- `padrao/gerar_carrossel.py` – motor oficial do carrossel. Recusa gerar (código 2) se faltar foto, se não houver exatamente 6 páginas de conteúdo ou se algum texto não couber.
- `padrao/baixar_fotos.sh` – baixa as fotos de um pedido (o Wikimedia é bloqueado no ambiente de nuvem; as fotos vêm pelo GitHub Actions deste repositório: grave `pedidos/<lote>.json` no `main`, espere e baixe do branch `fotos`).

## Revisão visual obrigatória antes de publicar

Abrir TODAS as imagens geradas e conferir, uma por uma:
1. Foto real, nítida, bem enquadrada e que mostra claramente o assunto daquela página.
2. Nenhuma pessoa identificável como foco; sem marca d'água ou logo de marca em destaque.
3. Nada de vermelho de fundo; paleta e fontes do padrão.
4. Texto inteiro dentro da margem, legível sobre a foto, sem sobreposição nem corte.
5. 8 páginas, contador certo, crédito presente.
Se qualquer item falhar: trocar a foto ou encurtar o texto e gerar de novo.

## Se não der para cumprir o padrão

Sem fotos reais adequadas, sem o motor ou sem as ferramentas: **NÃO publicar uma versão inferior**. Registrar o problema e avisar o dono (SendUserMessage) dizendo o que faltou.
