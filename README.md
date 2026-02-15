# 📊 Multi-Currency Web Scraper & API Integration

Este é um projeto prático de automação criado para extrair dados estruturados de um e-commerce e enriquecê-los com informações em tempo real de uma API externa.

## 🚀 O que o script faz?
1. **Consumo de API (REST):** Conecta-se à *ExchangeRate-API* para capturar as taxas de câmbio do dia (GBP para USD, EUR e BRL) usando formato JSON.
2. **Web Scraping:** Acessa um site de livraria contornando bloqueios básicos (User-Agent) e extrai o Título e o Preço Original de múltiplos produtos.
3. **Tratamento de Dados:** Limpa os caracteres especiais (como símbolos de moeda) e converte os textos (strings) em valores numéricos (floats).
4. **Conversão Dinâmica:** Calcula automaticamente o valor de cada produto em Dólar, Euro e Real com base na cotação do momento.
5. **Exportação:** Gera uma planilha `.xlsx` (Excel) limpa e formatada, pronta para análises financeiras.

## 🛠️ Tecnologias e Bibliotecas
* **Python 3**
* **BeautifulSoup4** (Parseamento de HTML/Scraping)
* **Requests** (Requisições Web HTTP)
* **Pandas** (Estruturação de DataFrames e exportação para Excel)

## 📁 Arquivos do Projeto
* `book_scraper_multicurrency.py`: O código-fonte da automação.
* `livros_multimoedas.xlsx`: Exemplo real da planilha gerada pelo script.
