import pandas as pd
import numpy as np
import random
import os

np.random.seed(42)
n_rows = 10000

data = {
    'part_number': [f'P{random.randint(10000,99999):05d}' for _ in range(n_rows)],
    'vehicle_make': np.random.choice(['Toyota', 'Volkswagen', 'BMW', 'Ford', 'Renault'], n_rows),
    'vehicle_model': np.random.choice(['Corolla', 'Golf', '3 Series', 'Fiesta', 'Clio'], n_rows),
    'year': np.random.randint(2015, 2026, n_rows),
    'category': np.random.choice(['Engine', 'Brake', 'Suspension', 'Electrical'], n_rows),
    'list_price': np.random.uniform(20.0, 500.0, n_rows).round(2),
    'stock_quantity': np.random.randint(0, 200, n_rows),
    'compatibility_score': np.random.uniform(0.6, 1.0, n_rows).round(2)
}

dirty_idx = np.random.choice(n_rows, 1000)
data['part_number'][dirty_idx[:500]] = None
data['list_price'][dirty_idx[500:]] = -10.0

df = pd.DataFrame(data)

os.makedirs('data', exist_ok=True)
df.to_csv('data/mock_parts_catalog.csv', index=False)
print("Mock data generated!")
