# Загрузка датасета по варианту (ЛР №6)
# Использование: python src/download_data.py --variant V7
import argparse
import os
from sklearn.datasets import fetch_openml

VARIANTS = {
    'V7': {'openml_id': 37, 'name': 'Diabetes (Pima)'},
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--variant', default='V7', help='номер варианта, например V7')
    args = parser.parse_args()

    v = VARIANTS[args.variant.upper()]
    print(f"Вариант {args.variant}: {v['name']} (OpenML id={v['openml_id']})")
    data = fetch_openml(data_id=v['openml_id'], as_frame=True)
    df = data.frame

    os.makedirs('data', exist_ok=True)
    path = os.path.join('data', 'pima.csv')
    df.to_csv(path, index=False)
    print(f'Сохранено: {path}, shape={df.shape}')

if __name__ == '__main__':
    main()
