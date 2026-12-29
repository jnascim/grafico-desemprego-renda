# Desemprego e renda no Brasil, 2012–2026

Gráfico animado com a taxa de desocupação (linha) e o rendimento médio real do
trabalho (barras), com o presidente de cada período.

![Desemprego e renda do trabalho no Brasil, 2012–2026](ilustracao.png)

[Vídeo vertical 9:16, para story do Instagram](desemprego_renda_brasil_story.mp4)

## Como gerar

Requer Python 3 (sem bibliotecas extras) e, para o vídeo, Google Chrome.

```bash
python3 buscar_dados.py
python3 gerar.py
python3 gravar_video.py
python3 gravar_video.py story   # versão vertical 9:16 (Instagram)
python3 gerar_imagem.py
```

Os arquivos saem em `saida/`.

## Fontes e critérios

- IBGE/SIDRA: tabelas 4099 e 6381 (desocupação), 6472 e 6390 (rendimento
  nominal habitual de todos os trabalhos) e 1737 (IPCA).
- Renda em reais de novembro de 2026: nominal × IPCA nov/2026 ÷ IPCA médio do trimestre.
- Série até o 3º trimestre de 2026, mais o trimestre móvel set–nov/2026.
- Presidente: quem ocupou o cargo na maior parte do trimestre.
- Pandemia (rachurado): 2º tri 2020 ao 2º tri 2022.

## Fotos

Não estão no repositório; `buscar_dados.py` as baixa do Wikimedia Commons.
Créditos: Roberto Stuckert Filho/PR (atribuição); Beto Barata/PR, Isac
Nóbrega/PR e Palácio do Planalto (CC BY 2.0). Mantenha os créditos ao publicar.
