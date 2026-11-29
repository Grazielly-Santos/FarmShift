## FarmShift — Análise de Extremos Climáticos e Projeção Hídrica no RS

Projeto de Ciência de Dados desenvolvido a partir de dados agroclimatológicos da **NASA POWER** (modelos MERRA-2 e GPM), focado na análise histórica (2000–2025) e projeção até 2030 de eventos extremos de chuva, seca agrícola e umidade do solo no Rio Grande do Sul.

---

## Objetivo

Investigar o comportamento hídrico em três regiões estratégicas do Rio Grande do Sul (**Porto Alegre**, **Lajeado / Vale do Taquari** e **Pelotas**) ao longo de 25 anos, respondendo a três perguntas principais:
1. **Extremos de Precipitação:** Quais foram os anos mais chuvosos (risco de enchentes) e os anos mais secos em cada região?
2. **Seca Agrícola:** Como a umidade do solo na zona das raízes (`GWETROOT`) e a quantidade de dias sem chuva se comportaram durante os períodos de estiagem?
3. **Tendência e Projeção (2026–2030):** Existe tendência estatística significativa (teste de Mann-Kendall) e qual o cenário projetado para o volume de chuvas e umidade do solo até 2030?

---

## 📁 Estrutura do Projeto

```text
FarmShift/
├── data/
│   ├── raw/                        # Dados brutos extraídos diretamente da API NASA POWER (intactos)
│   └── processed/                  # Bases tratadas, limpas e agregadas prontas para análise
├── notebooks/
│   ├── 01_exploracao_limpeza_rs.ipynb      # Limpeza de nulos, padronização e consolidação dos CSVs
│   └── 02_analise_extremos_projecao.ipynb  # Análise de extremos, teste de Mann-Kendall e gráficos
├── src/
│   └── coletar_nasa_rs.py          # Script automatizado de coleta via API NASA POWER
├── .gitignore
├── grafico_chuva_projecao.png      # Gráfico gerado pelo notebook 02
├── grafico_umidade_solo_projecao.png # Gráfico gerado pelo notebook 02
├── requirements.txt                # Dependências do projeto
└── README.md
```

---

## 📊 Variáveis Analisadas (NASA POWER — Comunidade `AG`)

| Variável Original | Nome Tratado | Descrição | Unidade |
| :--- | :--- | :--- | :--- |
| `PRECTOTCORR` | `Chuva_mm` | Precipitação diária corrigida | mm/dia |
| `T2M` | `Temp_Media_C` | Temperatura média do ar a 2 metros | °C |
| `T2M_MAX` | `Temp_Max_C` | Temperatura máxima diária a 2 metros | °C |
| `GWETROOT` | `Umidade_Solo` | Umidade do solo na zona das raízes (0 a 1 / %) | % |

---

## 📈 Visualizações e Resultados

### 1. Histórico (Barras) e Projeção de Chuva Anual (2000–2030)
![Histórico e Projeção de Chuva Anual](grafico_chuva_projecao.png)

### 2. Histórico e Projeção da Umidade Média do Solo (2000–2030)
![Histórico e Projeção da Umidade do Solo](grafico_umidade_solo_projecao.png)

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Pandas & NumPy:** Manipulação de séries temporais, limpeza de dados e regressão linear (`polyfit`).
* **Matplotlib:** Visualização de dados combinando gráficos de barras agrupadas e linhas de tendência.
* **PyMannKendall & SciPy:** Aplicação do teste não-paramétrico de Mann-Kendall para detecção de tendências climáticas.
* **Requests:** Consumo automatizado da API REST da NASA POWER.

---

## 🚀 Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Grazielly-Santos/FarmShift.git
   cd FarmShift
   ```

2. **Crie e ative um ambiente virtual:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/Mac:
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute o pipeline:**
   * *(Opcional)* Rode `python src/coletar_nasa_rs.py` para atualizar os dados brutos da NASA.
   * Abra e execute os notebooks na pasta `notebooks/` na ordem numérica (`01` e `02`).

