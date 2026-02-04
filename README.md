# 📊 Dashboard de Inteligência de Custos em Nuvem (FinOps)

Projeto: Dashboard de Inteligência de Infraestrutura e Custos (FinOps)
Este projeto simula um cenário real onde um Coordenador de TI precisa justificar investimentos ou reduzir desperdícios de nuvem/servidores.
1. O Problema
Uma empresa fictícia está sofrendo com custos crescentes de infraestrutura e falta de visibilidade sobre quais departamentos estão consumindo mais recursos de TI.

2. A Solução Técnica
Você desenvolverá um pipeline que:
Coleta: Simula a ingestão de logs de uso (pode ser um CSV gerado via script Python).
Processamento: Limpa e transforma os dados usando Pandas.
Análise: Calcula métricas como Custo por Departamento, Ociosidade de Servidores e Projeção de Gastos (Forecasting).
Visualização: Um dashboard interativo.

3. Ferramentas Sugeridas
Linguagem: Python (Pandas, NumPy).
Visualização: Streamlit (é excelente para desenvolvedores Python criarem web apps rápidos) ou Power BI.
Estatística: Uso de regressão linear simples para prever o gasto do próximo mês (Forecasting).


Este projeto demonstra a aplicação de **Data Science** e **Engenharia de Software** para a gestão estratégica de custos de infraestrutura de TI. Como Coordenador de TI, desenvolvi esta ferramenta para auxiliar na visibilidade de gastos e na identificação de oportunidades de economia (Rightsizing).

## 🚀 Tecnologias Utilizadas
* **Python 3.11**: Linguagem base para processamento e análise.
* **Pandas & NumPy**: Manipulação e limpeza de dados sintéticos.
* **Streamlit**: Interface web interativa para visualização de KPIs.
* **Scikit-Learn**: Implementação de Regressão Linear para previsão de gastos (Forecasting).
* **Plotly**: Gráficos dinâmicos e interativos.
* **Docker**: Containerização para deploy escalável e padronizado.

## 📈 Funcionalidades Principais
1.  **Visão Executiva**: KPIs de Custo Total, Uso de CPU e Contagem de Recursos Ociosos.
2.  **Análise por Departamento**: Identificação de quais áreas (Engenharia, Marketing, etc.) possuem maior consumo.
3.  **Monitoramento de Eficiência**: Detecção de instâncias com baixo uso de CPU (potencial desperdício).
4.  **Predição de Orçamento**: Modelo de Machine Learning que projeta o gasto do próximo mês com base na tendência histórica.

## 🏗️ Como Executar o Projeto

### Via Docker (Recomendado)
Para garantir a portabilidade do ambiente:
```bash
docker build -t cloud-cost-dashboard .
docker run -p 8501:8501 cloud-cost-dashboard