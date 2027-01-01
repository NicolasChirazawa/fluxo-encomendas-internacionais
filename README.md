<h1 align="center">Fluxo encomendas internacionais</h1>

<p align="center">
  <img src="https://img.shields.io/static/v1?label=%20&labelColor=9cccf4&message=Python&color=grey&style=for-the-badge&logo=python&logoColor=black"/>
  <img src="https://img.shields.io/static/v1?label=%20&labelColor=fcbe96&message=Jupyter&color=grey&style=for-the-badge&logo=jupyter&logoColor=black"/>
</p>

<p align="center">
  <a href="#motivacao">Motivação</a> •
  <a href="#inicio-rapido">Início Rápido</a> •
  <a href="#configuracao">Configuração</a> •
  <a href="#funcionalidades">Funcionalidades</a> •
</p>

<p align="center">
Projeto para simplificar o acompanhamento de status de encomendas internacionais entre diferentes etapas: 'compra', 'importação', 'taxação' e 'entrega' sobre uma única interface.
</p>

---

<h2 id="motivacao">Motivação</h2>

Este projeto nasceu para facilitar meu monitoramento de encomendas em diferentes 'proxies' e lojas internacionais sem que eu precise, ativamente, recordar-me do que obtive em cada lugar e qual o status do(s) mesmo(s).

---

<h2 id="inicio-rapido">Início Rápido</h2>

### 1️⃣ Pré-requisitos

- [Python](https://www.python.org/downloads/) 3.10 ou superior
- Suporte a Jupyter Notebook no seu editor (ex: extensão [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter) do [Visual Studio Code](https://code.visualstudio.com/))

### 2️⃣ Clonar o Projeto

Clone o repositório:

```bash
git clone https://github.com/NicolasChirazawa/fluxo-encomendas-internacionais.git
```

Ou baixe o arquivo `.zip` diretamente pelo GitHub.

### 3️⃣ Instalação de dependências

O projeto possui um arquivo `requirements.txt` na raiz contendo as dependências necessárias.

Execute:

```bash
pip install -r requirements.txt
```

---

<h2 id="configuracao">Configuração</h2>

Existem dois arquivos que são configuráveis no projeto.

- `src/application/configuration/configuration.json`
- `src/application/database/database.json`

<h3>configuration.json</h3>

```json
{
    "LOCALE": {   
        "LANGUAGE": "pt_br",        /* Language used in the generated spreadsheet. Allowed values: see src/infra/enum/language.py */
        "DATE": {
            "FORMAT": "dd/mm/yyyy", /* Date components may be in any order, but must use the same separator defined in SEPARATOR below */
            "SEPARATOR": "/"        /* Must match the separator used in FORMAT above */
        }
    },
    "OUTPUT": {
        "SPREADSHEET": {
            "GENERATE": true, /* 'xlsx' archive returned on the output folder */
            "MODE": "FULL"    /* Tabs generated in the spreadsheet. Allowed values: see src/infra/enum/compilation.py */
        },
        "OBSIDIAN": {
            "GENERATE": true  /* '.md'/'.canvas' archive returned on the output folder */
        }
    },
    "DATABASE": "local" /* OPTIONAL. Cache used by the system. Allowed values: see src/infra/enum/exchange_rate_method.py */
}
```

- **COUNTRY**: País de origem. Valores disponíveis: `src/infra/enum/country_currency.py`;
- **LANGUAGE**: A língua utilizada no Excel. Valores disponíveis em: `src/infra/enum/language.py`;
- **FORMAT**: Formato que as datas do projeto devem respeitar. O separador definido em `separator` deve ser o mesmo usado aqui;
- **SEPARATOR**: Separador utilizado para dar `split()` nas datas;
- **COMPILATION**: Abas geradas no Excel — `simple` (abas individuais por etapa), `complete` (aba com dados de todas as etapas), `full` (ambas anteriores combinadas);
- SPREADSHEET & OBSIDIAN: Arquivo de 'output' retornado no processamento dos dados; 
- **DATABASE**: (Opcional) Cache usado pelo sistema. Valores disponíveis em: `src/infra/enum/exchange_rate_method.py`;

<h3>database.json</h3>

```json
{
    "BOXS": {
        "box_code": { /* Insert the box code here */
            "PRODUCTS": ["CODE001"],
            "SHIP": {
                "shipmment_country":  "Country",
                "shipmment_date":     "DD/MM/YYYY",
                "limit_payment_date": "DD/MM/YYYY",
                "purchase_currency":  "Currency",   /* You can find the allowed currencys on the file: 'src.infra.enum.country_currency.py' */
                "origin_currency":    "Currency",   /* You can find the allowed currencys on the file: 'src.infra.enum.country_currency.py' */
                "PAYMENT": {
                    "payment_method": "Payment Method",
                    "price":          "Price",
                    "tax":            "Tax"
                }
            },
            "TAX": {
                "currency":           "Currency", /* You can find the allowed currencys on the file: 'src.infra.enum.country_currency.py' */
                "limit_payment_date": "DD/MM/YYYY",
                "tax_date":           "DD/MM/YYYY",
                "tax_payment":        "Tax"
            }
        }
    },
    "PRODUCTS": {   
        "CODE001": {
            "name":  "Name",
            "link":  "Link",
            "brand": "Brand",
            "line":  "Line",
            "scale": "Scale",

            "PURCHASE": {
                "purchase_country":  "Country",
                "purchase_place":    "Purchase place",
                "purchase_currency": "Currency", /* You can find the allowed currencys on the file: 'src.infra.enum.country_currency.py' */
                "origin_currency":   "Currency", /* You can find the allowed currencys on the file: 'src.infra.enum.country_currency.py' */
                "PAYMENT": {
                    "payment_method": "Payment Method",
                    "price":          "Price",
                    "tax":            "Tax",
                    "local_ship":     "1"
                },
                "payment_date": "Payment date"
            },
            "INVOICE": {
                "price": "Price"
            }
        }
    }
}
```

---

<h2 id="funcionalidades">Funcionalidades</h2>

<details>
<summary><b>Controle completo e simplificado de encomendas</b>: acompanhamento centralizado entre as diferentes etapas</summary>
<br>

Cada encomenda recebe um status padronizado em cada etapa do sistema (compra, importação, taxação e entrega), construído sobre regras simples e transparentes.

</details>

<details>
<summary><b>Exportação de Excel</b>: geração de um arquivo <code>.xlsx</code> com os dados processados</summary>
<br>

![Exemplo da planilha gerada](read-me/excel.png)

</details>

<details>
<summary><b>Exportação de Obsidian</b>: geração de arquivos <code>.md</code> e <code>.canvas</code> que detalham os cálculos do sistema</summary>
<br>

![Exemplo do canvas gerado](read-me/obsidian.png)

</details>

<details>
<summary><b>Suporte a diferentes línguas e datas</b>: personalização pelo <code>configuration.json</code></summary>
<br>

```json
"LOCALE": {
    "LANGUAGE": "pt_br",
    "DATE": {
        "FORMAT": "dd/mm/yyyy",
        "SEPARATOR": "/"
    }
}
```

</details>

<details>
<summary><b>Suporte à conversão de moedas</b>: cotações obtidas automaticamente</summary>
<br>

A conversão usa os dados fornecidos pela [Frankfurter API](https://frankfurter.dev/).

</details>

## Contribuição

PRs e sugestões são bem-vindos, abra uma issue para discutir antes de mudanças maiores.

<h2>Dúvidas</h2>

Caso haja qualquer dúvida, pode abrir uma issue no projeto por [aqui](https://github.com/NicolasChirazawa/fluxo-encomendas-internacionais/issues/new).
