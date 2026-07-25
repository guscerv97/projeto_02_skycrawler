# SkyCrawler

Projeto em Python para coletar dados meteorológicos usando a API Open-Meteo.

O programa busca a temperatura atual e a velocidade do vento de uma localização e salva os dados em um arquivo CSV.

A cada nova execução, uma linha é adicionada ao arquivo sem apagar os registros anteriores.

## Objetivo

Este projeto foi criado para praticar:

* requisições HTTP com `requests`;
* consumo de API;
* leitura de JSON;
* tratamento de erros;
* uso de funções;
* manipulação de caminhos com `pathlib`;
* escrita de arquivos CSV;
* uso do modo append.

## Estrutura do projeto

```text
SkyCrawler/
├── src/
│   └── sky_crawler.py
├── data/
│   └── raw/
│       └── clima_sao_paulo.csv
├── requirements.txt
└── README.md
```

## Como funciona

O programa segue este fluxo:

```text
main()
→ cria uma sessão HTTP
→ chama a função de coleta
→ recebe os dados do clima
→ chama a função de salvamento
→ adiciona os dados no CSV
```

A função `get_weather_data()` faz a requisição para a API e retorna um dicionário com os dados necessários.

A função `save_weather_data()` salva esse dicionário em um arquivo CSV.

## Dados coletados

O arquivo CSV possui as seguintes colunas:

```text
Latitude
Longitude
Temperatura
Velocidade_Vento
Hora_Coleta
```

Exemplo:

```csv
Latitude,Longitude,Temperatura,Velocidade_Vento,Hora_Coleta
-23.55,-46.63,22.4,10.8,2026-07-25T10:30:00-03:00
```

## Tratamento de erros

O programa trata erros de:

* tempo limite da requisição;
* erro HTTP;

Se a coleta falhar, os dados não são salvos no CSV.



## API utilizada

Open-Meteo:

```text
https://api.open-meteo.com/v1/forecast
```

## Possíveis melhorias

* permitir escolher outra localização;
* coletar dados de várias cidades;
* adicionar mais informações meteorológicas;
* salvar os dados em banco de dados;
* fazer análises com Pandas.
