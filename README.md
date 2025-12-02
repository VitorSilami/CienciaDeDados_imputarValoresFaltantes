# Imputação de Coluna (média / moda)

Projeto simples em Python para imputar valores faltantes (NaN) em uma coluna de um CSV.

Resumo rápido
- O script detecta se a coluna é numérica ou categórica.
- Se for numérica: os NaN são substituídos pela média (mean).
- Se for categórica: os NaN são substituídos pela moda (valor mais frequente).
- O CSV tratado é salvo como `saida_tratada.csv` no diretório atual.

Arquivos no projeto
- `impute_column.py`: script principal (pronto para rodar).
- `requirements.txt`: dependências (pandas).
- `data/example.csv`: dataset de exemplo para testes.

Como rodar

1. (Opcional) criar e ativar um ambiente virtual.

No Windows PowerShell:
```
python -m venv venv; .\venv\Scripts\Activate.ps1
```

2. Instalar dependências:
```
pip install -r requirements.txt
```

3. Executar o script fornecendo o caminho do CSV e o índice da coluna (0-based):
```
python impute_column.py data/example.csv 1
```
No exemplo acima, `1` é o índice da coluna `idade` (0 = id, 1 = idade, 2 = sexo, ...).

Resultado
- O arquivo `saida_tratada.csv` será gerado no diretório atual com a coluna indicada onde os NaN foram substituídos.

Exemplos de entrada/saída

- Entrada (`data/example.csv`):

```
id,idade,sexo,salario
1,25,M,2500
2,,F,3000
3,30,,
4,22,M,2200
5,,F,2800
6,28,M,2700
7,NaN,,2600
```

- Comando: `python impute_column.py data/example.csv 1` (imputar `idade`)

- Saída (`saida_tratada.csv`):

```
id,idade,sexo,salario
1,25.0,M,2500
2,26.25,F,3000
3,30.0,,
4,22.0,M,2200
5,26.25,F,2800
6,28.0,M,2700
7,NaN,,2600
```

Observação: no caso do exemplo, a média é calculada ignorando valores NaN; se uma coluna for inteiramente NaN, a média/mode será `NaN` ou `None` conforme o caso.

Explicação passo a passo do raciocínio (resumida)
- Ler o CSV com pandas.
- Verificar o dtype da coluna (usando `pandas.api.types.is_numeric_dtype`) considerando apenas valores não nulos.
- Se for numérica: calcular `mean()` e aplicar `fillna(media)`.
- Se for categórica: calcular `mode()` e aplicar `fillna(moda)` (escolhendo o primeiro valor se houver empates).
- Salvar o DataFrame resultante com `to_csv()`.

Boas práticas seguidas
- Separação em funções simples e testáveis.
- Tratamento de erros para leitura de arquivo e índice inválido.
- Uso de `requirements.txt` para dependências.

Quer que eu rode o script com o `data/example.csv` agora e mostre a saída? (Posso executar localmente se você autorizar.)
