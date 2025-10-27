import pandas as pd
import json
import os
import glob

source_file_names =  glob.glob("data/retail_db/*/part-*")
output_root_path = "data/retail_db_json"
schema_json = json.load(open("data/retail_db/schemas.json"))

def get_column_names(table_name, schema_json=schema_json):
    schema_json[table_name]
    return [col["column_name"] for col in sorted(schema_json[table_name], key=lambda x: x["column_position"])]

for file in source_file_names:
    table_name = file.split("/")[-2]
    columns = get_column_names(table_name)
    df = pd.read_csv(file, header=None, names=columns)
    print(f"Shape of DataFrame for file {file}: {df.shape}")
    file_name = file.split("/")[-1]
    os.makedirs(f"{output_root_path}/{table_name}", exist_ok=True)
    output_path = f"{output_root_path}/{table_name}/{file_name}.json"
    df.to_json(output_path, orient="records", lines=True)
    print(f"Converted {file} to JSON format.")