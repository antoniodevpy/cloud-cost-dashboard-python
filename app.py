import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.linear_model import LinearRegression
import numpy as np

# Configuração da página
st.set_page_config(page_title="Dashboard de Custos de TI", layout="wide")

# Carregamento dos dados
@st.cache_data
def load_data():
    df = pd.read_csv('infra_costs.csv')
    df['Data'] = pd.to_datetime(df['Data'])
    return df

df = load_data()

st.title("📊 Monitoramento de Custos de Infraestrutura")
st.markdown("Análise estratégica para otimização de recursos de nuvem.")

# --- Sidebar de Filtros ---
st.sidebar.header("Filtros")
depto = st.sidebar.multiselect("Selecione o Departamento", 
                               options=df['Departamento'].unique(),
                               default=df['Departamento'].unique())

df_filtered = df[df['Departamento'].isin(depto)]

# --- KPIs Principais ---
col1, col2, col3 = st.columns(3)
total_cost = df_filtered['Custo_USD'].sum()
avg_cpu = df_filtered['Uso_CPU_Percentual'].mean()
idle_count = df_filtered[df_filtered['Uso_CPU_Percentual'] < 20].shape[0]

col1.metric("Custo Total", f"US$ {total_cost:,.2f}")
col2.metric("Uso Médio CPU", f"{avg_cpu:.1f}%")
col3.metric("Recursos Ociosos", idle_count, delta_color="inverse")

# --- Gráficos ---
c1, c2 = st.columns(2)

with c1:
    st.subheader("Custos por Departamento")
    fig_dept = px.bar(df_filtered.groupby('Departamento')['Custo_USD'].sum().reset_index(), 
                     x='Departamento', y='Custo_USD', color='Departamento')
    st.plotly_chart(fig_dept, use_container_width=True)

with c2:
    st.subheader("Evolução Mensal de Gastos")
    df_monthly = df_filtered.resample('ME', on='Data')['Custo_USD'].sum().reset_index()
    fig_line = px.line(df_monthly, x='Data', y='Custo_USD', markers=True)
    st.plotly_chart(fig_line, use_container_width=True)

st.divider()
st.info("💡 **Dica de CTO:** Recursos com CPU abaixo de 20% representam oportunidade de 'Rightsizing' ou desligamento agendado.")

# --- Previsão de Gastos ---
st.header("🔮 Previsão de Gastos (Machine Learning)")

# Preparando os dados para a previsão
df_monthly['Month_Ordinal'] = np.arange(len(df_monthly))
X = df_monthly[['Month_Ordinal']]
y = df_monthly['Custo_USD']

if len(df_monthly) > 1:
    model = LinearRegression()
    model.fit(X, y)
    
    # Prever o próximo mês
    next_month_index = len(df_monthly)
    prediction = model.predict([[next_month_index]])[0]
    
    # Calcular tendência
    trend = "alta" if model.coef_[0] > 0 else "baixa"
    
    c1, c2 = st.columns(2)
    c1.metric("Previsão para Próximo Mês", f"US$ {prediction:,.2f}", 
              delta=f"{model.coef_[0]:,.2f} de tendência", delta_color="inverse")
    
    with c2:
        st.write(f"O modelo identificou uma tendência de **{trend}** nos gastos.")
        st.write("Isso sugere que a infraestrutura está crescendo de forma linear. Recomenda-se revisar as cotas de instâncias reservadas.")
else:
    st.warning("Dados insuficientes para gerar uma previsão confiável. Continue gerando mais meses de dados.")