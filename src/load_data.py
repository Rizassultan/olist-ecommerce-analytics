import os
import glob
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

engine = create_engine(
    f"postgresql+psycopg2://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)

csv_files = glob.glob("data/raw/*.csv")

if not csv_files:
    print("CSV-файлы не найдены в data/raw/. Проверь путь.")
else:
    for file_path in csv_files:
        file_name = os.path.basename(file_path)
        table_name = file_name.replace("olist_", "").replace("_dataset", "").replace(".csv", "")
        
        print(f"Загружаю {file_name} -> таблица '{table_name}'...")
        df = pd.read_csv(file_path)
        df.to_sql(table_name, engine, if_exists="replace", index=False, chunksize=5000)
        print(f"Готово: {len(df)} строк.\n")

print("Все таблицы загружены в PostgreSQL!")