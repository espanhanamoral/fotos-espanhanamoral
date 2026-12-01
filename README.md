# fotos-espanhanamoral

Busca automática de fotografias de **licença livre** no [Wikimedia Commons](https://commons.wikimedia.org/) para os carrosséis do Instagram **@espanhanamoral**. Roda 100% no GitHub Actions.

## Como funciona

1. Um pedido é gravado em `pedidos/AAAA-MM-DD-nome.json` no branch `main`:
   ```json
   {"lote": "2026-12-01-alicante", "n": 8,
    "pedidos": {"capa": ["Alicante Explanada de España", "Alicante panorama"]}}
   ```
2. O workflow `buscar-fotos.yml` busca no Commons e baixa até `n` candidatas por pasta (limite de 10 pastas, 6 termos por pasta e 10 fotos por pasta).
3. O resultado vai para o branch `fotos`, na pasta `<lote>/`. Os créditos de cada foto (título, autor, licença e link) ficam em `<lote>/indice.json`.

## Licenças

Só entram fotos com licença **CC0, domínio público, CC BY ou CC BY-SA**. Fotos com licença NC (não comercial) ou ND (sem derivações) são recusadas. Toda foto publicada leva crédito ao autor, a licença e a fonte (Wikimedia Commons), como as licenças exigem.

## Manutenção automática

- O branch `fotos` é reescrito a cada execução com **um único commit**, então o histórico não cresce.
- Lotes com mais de **7 dias** são apagados a cada execução e também toda segunda-feira.
- Um pedido repetido (mesmo lote e mesmo conteúdo) é ignorado.
- Só uma execução roda por vez (fila).

Este repositório não guarda senhas, tokens nem dados pessoais. O workflow usa apenas o token temporário que o próprio GitHub Actions fornece.
