"""Baixa as séries do IBGE e os retratos usados no gráfico."""
import gzip, json, pathlib, time, urllib.request

RAIZ = pathlib.Path(__file__).parent
API = "https://servicodados.ibge.gov.br/api/v3/agregados"
BR = "localidades=N1%5Ball%5D"
SERIES = {
    "desemp": f"{API}/4099/periodos/all/variaveis/4099?{BR}",           # trimestres civis
    "renda": f"{API}/6472/periodos/all/variaveis/5929?{BR}",
    "m_desemp": f"{API}/6381/periodos/202611/variaveis/4099?{BR}",      # trimestre móvel set–nov/2026
    "m_renda": f"{API}/6390/periodos/202611/variaveis/5929?{BR}",
    "ipca": f"{API}/1737/periodos/201201-202611/variaveis/2266?{BR}",
}
WIKI = "https://thumb.wikimedia.org/wikipedia/commons/thumb"
FOTOS = {
    "dilma": "8/81/Dilma_Rousseff_-_foto_oficial_2011-01-09.jpg/500px-Dilma_Rousseff_-_foto_oficial_2011-01-09.jpg",
    "temer": "9/9b/Presidente_Michel_Temer_%28foto_oficial%29_-_cortada.jpg/500px-Presidente_Michel_Temer_%28foto_oficial%29_-_cortada.jpg",
    "bolsonaro": "3/37/Jair_Bolsonaro_2019_Portrait_%283x4_cropped_center%29.jpg/500px-Jair_Bolsonaro_2019_Portrait_%283x4_cropped_center%29.jpg",
    "lula": "f/f9/Foto_oficial_de_Luiz_In%C3%A1cio_Lula_da_Silva_%28ombros%29.jpg/500px-Foto_oficial_de_Luiz_In%C3%A1cio_Lula_da_Silva_%28ombros%29.jpg",
}

def baixar(url, destino):
    pedido = urllib.request.Request(url, headers={"User-Agent": "generic-research-client/1.0"})
    with urllib.request.urlopen(pedido, timeout=90) as resposta:
        corpo = resposta.read()
    if corpo[:2] == b"\x1f\x8b":
        corpo = gzip.decompress(corpo)
    destino.parent.mkdir(exist_ok=True)
    destino.write_bytes(corpo)
    print("ok", destino.relative_to(RAIZ))

for nome, url in SERIES.items():
    baixar(url, RAIZ / "data" / f"{nome}.json")
for nome, caminho in FOTOS.items():
    baixar(f"{WIKI}/{caminho}", RAIZ / "fotos" / f"{nome}.jpg")
    time.sleep(2)
