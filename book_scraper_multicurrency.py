import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. O alvo: Um site público "sandbox" feito especificamente para treinar web scraping
url = 'http://books.toscrape.com/'

# Truque: Isso diz ao site que somos um navegador normal, não um robô malicioso
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

print("Accessing the bookstore...")
response = requests.get(url, headers=headers)

# 2. Lendo o HTML e transformando em um formato que o Python entenda
soup = BeautifulSoup(response.text, 'html.parser')

import requests
from bs4 import BeautifulSoup
import pandas as pd

# =======================================================
# PARTE 1: CONSUMINDO A API DE CÂMBIO (Cotação do dia)
# =======================================================
print("Consultando a API de câmbio para pegar os valores de hoje...")

# URL da API gratuita focada na Libra (GBP - Great British Pound)
url_api_moedas = 'https://api.exchangerate-api.com/v4/latest/GBP'

# O carteiro vai lá na API e traz os dados em formato JSON (um formato de dicionário universal)
resposta_api = requests.get(url_api_moedas)
dados_cotacao = resposta_api.json()

# Extraindo os multiplicadores (taxas) de dentro do JSON
taxa_brl = dados_cotacao['rates']['BRL']  # Real
taxa_usd = dados_cotacao['rates']['USD']  # Dólar
taxa_eur = dados_cotacao['rates']['EUR']  # Euro

print(f"Cotação de hoje -> 1 Libra vale: R$ {taxa_brl:.2f} | US$ {taxa_usd:.2f} | € {taxa_eur:.2f}")

# =======================================================
# PARTE 2: O WEB SCRAPING DA LIVRARIA
# =======================================================
url_loja = 'http://books.toscrape.com/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

print("\nAcessando a livraria...")
response = requests.get(url_loja, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

listings = soup.find_all('article', class_='product_pod')
scraped_data = []

print(f"Encontrei {len(listings)} livros! Extraindo e convertendo valores...\n")

for listing in listings:
    # 1. Pegando o título
    title = listing.find('h3').find('a')['title']

    # 2. Pegando o preço em Libra e limpando (exatamente como você fez perfeitamente!)
    raw_price_text = listing.find('p', class_='price_color').text.strip()
    clean_price_str = raw_price_text.replace('Â', '').replace('£', '')
    preco_libra = float(clean_price_str)

    # 3. A MÁGICA: Convertendo as moedas e arredondando para 2 casas decimais (round)
    preco_real = round(preco_libra * taxa_brl, 2)
    preco_dolar = round(preco_libra * taxa_usd, 2)
    preco_euro = round(preco_libra * taxa_eur, 2)

    # 4. Guardando tudo com as novas colunas
    scraped_data.append({
        'Book Title': title,
        'Price (£)': preco_libra,
        'Price (US$)': preco_dolar,
        'Price (€)': preco_euro,
        'Price (R$)': preco_real,
        'Condition': 'New'
    })

# =======================================================
# PARTE 3: SALVANDO NO EXCEL
# =======================================================
df = pd.DataFrame(scraped_data)

# Mudei o nome do arquivo para mostrar que agora é um projeto mais avançado
df.to_excel('livros_multimoedas.xlsx', index=False)

print("Sucesso Absoluto! Planilha 'livros_multimoedas.xlsx' foi gerada.")