import os
import time
import requests
import pandas as pd


def extrair_dados_nasa_power(
    lat: float,
    lon: float,
    nome_local: str,
    regiao: str,
    start: str = "20000101",
    end: str = "20251231",
) -> None:
    """
    Extrai séries temporais diárias da API NASA POWER (modelos MERRA-2 e GPM)
    para o período de 2000 a 2025 e salva os dados brutos em data/raw/.
    """
    base_url = "https://power.larc.nasa.gov/api/temporal/daily/point"
    
    # Variáveis: Chuva corrigida, Temp. Média, Temp. Máxima e Umidade do Solo
    parametros = "PRECTOTCORR,T2M,T2M_MAX,GWETROOT"
    
    params = {
        "parameters": parametros,
        "community": "AG",  # Agroclimatologia (libera umidade do solo na raiz)
        "longitude": lon,
        "latitude": lat,
        "start": start,
        "end": end,
        "format": "JSON",
    }
    
    print(f"Conectando à API da NASA para: {nome_local} ({regiao})...")
    
    try:
        response = requests.get(base_url, params=params, timeout=45)
        
        if response.status_code == 200:
            dados = response.json()
            parametros_dict = dados["properties"]["parameter"]
            
            df = pd.DataFrame(parametros_dict)
            df.index = pd.to_datetime(df.index, format="%Y%m%d")
            df.index.name = "Data"
            
            # Adiciona metadados de localização e região
            df["Cidade"] = nome_local.replace("_", " ")
            df["Regiao"] = regiao
            df["Latitude"] = lat
            df["Longitude"] = lon
            
            os.makedirs("data/raw", exist_ok=True)
            caminho_saida = f"data/raw/nasa_{nome_local.lower()}.csv"
            df.to_csv(caminho_saida)
            print(f"[OK] Salvo: {caminho_saida} ({len(df)} registros diários)\n")
        else:
            print(f"[ERRO] Falha ao baixar {nome_local}: Status {response.status_code}\n")
            
    except requests.RequestException as e:
        print(f"[ERRO DE CONEXÃO] {nome_local}: {e}\n")


if __name__ == "__main__":
    pontos_rs = [
        # Região Metropolitana e Delta do Jacuí
        {"nome": "Porto_Alegre_RS", "regiao": "Metropolitana", "lat": -30.0346, "lon": -51.2177},
        {"nome": "Novo_Hamburgo_Vale_Sinos_RS", "regiao": "Metropolitana", "lat": -29.6875, "lon": -51.1328},
        
        # Vale do Taquari e Serra Gaúcha
        {"nome": "Lajeado_Vale_Taquari_RS", "regiao": "Centro_Oriental", "lat": -29.4669, "lon": -51.9614},
        {"nome": "Caxias_do_Sul_Serra_RS", "regiao": "Nordeste", "lat": -29.1678, "lon": -51.1794},
        {"nome": "Vacaria_Campos_Cima_Serra_RS", "regiao": "Nordeste", "lat": -28.5122, "lon": -50.9339},
        
        # Centro Ocidental (Bacia do Jacuí)
        {"nome": "Santa_Maria_RS", "regiao": "Centro_Ocidental", "lat": -29.6842, "lon": -53.8069},
        
        # Noroeste e Norte (Bacia do Rio Uruguai e Planalto)
        {"nome": "Passo_Fundo_RS", "regiao": "Noroeste", "lat": -28.2628, "lon": -52.4067},
        {"nome": "Ijui_RS", "regiao": "Noroeste", "lat": -28.3878, "lon": -53.9147},
        {"nome": "Erechim_Alto_Uruguai_RS", "regiao": "Noroeste", "lat": -27.6342, "lon": -52.2739},
        {"nome": "Santa_Rosa_RS", "regiao": "Noroeste", "lat": -27.8708, "lon": -54.4814},
        
        # Sudoeste (Fronteira Oeste / Campanha)
        {"nome": "Uruguaiana_RS", "regiao": "Sudoeste", "lat": -29.7547, "lon": -57.0883},
        {"nome": "Bage_Campanha_RS", "regiao": "Sudoeste", "lat": -31.3314, "lon": -54.1069},
        {"nome": "Alegrete_RS", "regiao": "Sudoeste", "lat": -29.7831, "lon": -55.7919},
        
        # Sudeste e Litoral Sul (Lagoa dos Patos e Mirim)
        {"nome": "Pelotas_RS", "regiao": "Sudeste", "lat": -31.7654, "lon": -52.3376},
        {"nome": "Rio_Grande_RS", "regiao": "Sudeste", "lat": -32.0350, "lon": -52.0986},
    ]

    print(f"Iniciando coleta para {len(pontos_rs)} pontos estratégicos do RS (2000-2025)...\n")
    
    for ponto in pontos_rs:
        extrair_dados_nasa_power(
            lat=ponto["lat"],
            lon=ponto["lon"],
            nome_local=ponto["nome"],
            regiao=ponto["regiao"],
        )
        time.sleep(1.5)  # Pausa segura para não tomar bloqueio da API da NASA

    print("Coleta finalizada!")