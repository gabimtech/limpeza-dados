# Limpeza e Análise de Dados — Vendas de Cafeteria

Projeto prático de **limpeza de dados**, **análise exploratória** e **preparação de base** em **Python** com **pandas**, desenvolvido no VS Code.

## Estrutura do projeto
- `dirty_cafe_sales.csv` — Base bruta original com inconsistências e valores em falta.
- `tratamento.py` — Script de limpeza, recuperação de dados por regra de negócio, tratamento de nulos e exportação.
- `cafe_sales_limpo.csv` — Base tratada gerada após a execução do pipeline (`index=False`).
- `analise.py` — Script de consulta e agregação das métricas principais a partir da base limpa.

## Problemas encontrados nos dados brutos
- Marcadores textuais inválidos ou de ausência (`ERROR`, `UNKNOWN`, strings vazias) e espaços extras nas bordas.
- Colunas numéricas (`Quantity`, `Price Per Unit`, `Total Spent`) e de data (`Transaction Date`) com formatos mistos ou inválidos.
- Lacunas numéricas que podiam ser calculadas quando os outros dois campos estavam disponíveis (`Total Spent = Quantity * Price Per Unit` e operações inversas, evitando divisão por zero).
- Linhas duplicadas e valores ausentes residuais em colunas categóricas (`Item`, `Payment Method`, `Location`).

## Etapas do pipeline (`tratamento.py`)
1. **Leitura:** carrega `dirty_cafe_sales.csv` com `pd.read_csv()`.
2. **Limpeza de texto:** remove espaços com `.str.strip()` e converte `"ERROR"`, `"UNKNOWN"` e vazios para valores nulos padronizados.
3. **Conversão numérica:** aplica `pd.to_numeric(..., errors="coerce")` em `Quantity`, `Price Per Unit` e `Total Spent`.
4. **Recuperação por regra de negócio:** preenche valores faltantes usando `.loc[...]` quando os outros dois campos numéricos existem e o divisor é diferente de zero.
5. **Tratamento de datas:** converte `Transaction Date` com `pd.to_datetime(..., errors="coerce")`.
6. **Duplicados e nulos residuais:** remove duplicados com `drop_duplicates()` e preenche os nulos restantes das colunas categóricas com `"Não informado"` via `.fillna()`.
7. **Exportação:** salva o resultado em `cafe_sales_limpo.csv` com `index=False`.

## Principais achados da análise (`analise.py`)
- **Meios de pagamento:** distribuição equilibrada entre os métodos identificados, com destaque para *Digital Wallet* (`2291` transações), *Credit Card* (`2273`) e *Cash* (`2258`).
- **Faturamento por local (`Location`):** o maior montante aparece em `Não informado` (`35337.5`), evidenciando um volume relevante de registos sem local preenchido na origem; entre os locais identificados, `In-store` (`27127.0`) supera ligeiramente `Takeaway` (`26487.5`).

## Como executar
1. Instale o `pandas` (caso ainda não tenha):
   ```bash
   py -m pip install pandas
   ```
2. Execute o tratamento dos dados:
   ```bash
   py tratamento.py
   ```
3. Execute as análises:
   ```bash
   py analise.py
   ```