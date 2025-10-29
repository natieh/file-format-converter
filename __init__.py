import pandas as pd
import json
import os
import sys
import glob

def get_column_names(table_schema):
    columns = sorted(table_schema, key=lambda x: x["column_position"])
    return [
        col["column_name"]
        for col in columns
    ]

def to_json(output_root_path, table_name, df, file_name):
    os.makedirs(f"{output_root_path}/{table_name}", exist_ok=True)
    output_path = f"{output_root_path}/{table_name}/{file_name}.json"
    df.to_json(output_path, orient="records", lines=True)
    print(f"Written JSON file to: {output_path}")


def process_table_files(table_name, source_path, output_path, table_schema):
    csv_files = glob.glob(f"{source_path}/{table_name}/part-*")
    if not csv_files:
        print(f"No CSV files found for table {table_name} in path {source_path}/{table_name}, skipping...")
        return
    for file in csv_files:
        columns = get_column_names(table_schema)
        df = pd.read_csv(file, header=None, names=columns)
        print(f"Shape of DataFrame for file {file}: {df.shape}")
        file_name = file.split("/")[-1]
        to_json(output_path, table_name, df, file_name)


def process_all_tables(source_path, output_path="data/retail_db_json"):
    schema_json = json.load(open(f"{source_path}/schemas.json"))
    table_names = schema_json.keys()
    for table_name in table_names:
        print(f"Processing table: {table_name}")
        process_table_files(table_name, source_path, output_path, schema_json[table_name])

if __name__ == "__main__":
    print(sys.argv)
    if len(sys.argv) < 2:
        print("Please provide the source path as an argument.")
        sys.exit(1)
    source_path = sys.argv[1]
    if len(sys.argv) >=3:
        output_path = sys.argv[2]
    process_all_tables(source_path)
