import pandas as pd
import numpy as np
import random
import os

def generate_dirty_data(n=1000, seed=42):
    """Генерирует реалистичный грязный датасет"""
    np.random.seed(seed)
    
    # Регионы с мусором
    regions_clean = ['Москва', 'Санкт-Петербург', 'Казань', 'Екатеринбург', 'Новосибирск', 'Краснодар']
    regions_dirty = []
    for r in np.random.choice(regions_clean, n):
        noise = random.choice([r, r.lower(), r.upper(), f' {r} ', f'{r}  ', np.nan])
        regions_dirty.append(noise)
    
    # Годы (смесь типов)
    years = []
    for y in np.random.choice([2018, 2019, 2020, 2021, 2022, 2023], n):
        noise = random.choice([y, str(y), f'{y}.0', np.nan])
        years.append(noise)
    
    # Числа с разделителями
    values = []
    for v in np.random.randint(100, 10000, n):
        noise = random.choice([v, str(v), f'{v:,}'.replace(',', ' '), f'{v:,}'.replace(',', '.'), f'{v} руб.', np.nan])
        values.append(noise)
    
    # Сборка
    data = {'region': regions_dirty, 'year': years, 'indicator_value': values}
    df = pd.DataFrame(data)
    
    # Добавляем дубликаты
    df = pd.concat([df, df.iloc[:50]], ignore_index=True)
    df = df.sample(frac=1).reset_index(drop=True)
    
    # Сохранение
    output_path = os.path.join(os.path.dirname(__file__), 'dirty_data.csv')
    df.to_csv(output_path, index=False, encoding='utf-8')
    
    print(f"Файл создан: {output_path}")
    print(f"Строк: {len(df)}, Колонок: {len(df.columns)}")
    print(f"Пропусков: {df.isna().sum().sum()}, Дубликатов: {df.duplicated().sum()}")
    return output_path

if __name__ == "__main__":
    generate_dirty_data()
