from pathlib import Path
import csv
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

url = "https://api.open-meteo.com/v1/forecast"
HEADERS = {"User-Agent": "Projeto_Skycrawler"}
caminho_raiz = Path(__file__).resolve().parent.parent
caminho_csv = Path(caminho_raiz / "data" / "raw" / "clima_sao_paulo.csv")

def get_weather_data(sessao, lat, lon):
    """ Busca os dados da API
     sessao criada na main
       """

    params = {"latitude":lat,"longitude":lon,"current_weather":True}
    resposta = sessao.get(url, params=params, timeout = 5)
    resposta.raise_for_status()
    dados_api = resposta.json()
    weather = {"Latitude" : lat,
                 "Longitude" : lon,
                 "Temperatura" : dados_api["current_weather"]["temperature"],
                 "Velocidade_Vento" : dados_api["current_weather"]["windspeed"],
                 "Hora_Coleta" : datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat()}
    return weather

def save_weather_data(weather, caminho_csv):
     caminho_csv.parent.mkdir(parents=True, exist_ok=True) #validacao se a pasta atual e as anteriores existem
     arquivo_novo = (
         not caminho_csv.exists() #verifica se o arquivo ja existe
         or caminho_csv.stat().st_size == 0 #verifica se arquivo esta vazio
     )
     
     with open(caminho_csv, "a", encoding="utf-8", newline="") as arquivo:
          writer = csv.DictWriter(arquivo, fieldnames = ["Latitude", "Longitude", "Temperatura", "Velocidade_Vento", "Hora_Coleta"])
          if arquivo_novo:
            writer.writeheader()
          writer.writerow(weather)
          

def main():
    lat = -23.55
    lon = -46.63

    try:
         with (requests.Session()) as sessao:
              sessao.headers.update(HEADERS)
              dados_meteo = get_weather_data(sessao, lat, lon)
              save_weather_data(dados_meteo, caminho_csv)


    except requests.exceptions.Timeout:
        print("Tempo de execução excedido")

    except requests.exceptions.HTTPError as erro:
         print(f"Erro HTTP {erro} encontrado")

if __name__ == "__main__":
    main()