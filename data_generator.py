import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_it_data(records=1000):
    departments = ['Engenharia', 'Marketing', 'RH', 'Vendas', 'Data Science']
    resources = ['EC2 Instance', 'S3 Storage', 'RDS Database', 'Lambda Functions']
    
    data = []
    start_date = datetime(2025, 1, 1)

    for i in range(records):
        date = start_date + timedelta(days=np.random.randint(0, 365))
        dept = np.random.choice(departments)
        res = np.random.choice(resources)
        
        # Simulando custos: Data Science e Engenharia gastam mais
        base_cost = np.random.uniform(10, 500)
        if dept in ['Engenharia', 'Data Science']:
            base_cost *= 1.5
            
        data.append({
            'Data': date,
            'Departamento': dept,
            'Recurso': res,
            'Custo_USD': round(base_cost, 2),
            'Uso_CPU_Percentual': np.random.randint(5, 100)
        })

    df = pd.DataFrame(data)
    df = df.sort_values('Data')
    df.to_csv('infra_costs.csv', index=False, encoding='utf-8')
    print("✅ Arquivo 'infra_costs.csv' gerado com sucesso!")

if __name__ == "__main__":
    generate_it_data()