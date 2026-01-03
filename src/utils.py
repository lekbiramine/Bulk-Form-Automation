import pandas as pd 
import logging
import os 

def stup_logger(log_file):
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    return logging.getLogger()
def read_csv(file_path:str):
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    elif file_path.endswith(".xls", ".xlsx"):
        df = pd.read_excel(file_path)
    else:
        raise ValueError("File must be CSV or Excel format")

    records = df.to_dict(orient="records")

    return records
