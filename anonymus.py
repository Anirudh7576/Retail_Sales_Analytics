# local
# import csv

# path = r"sales_table.csv"

# with open(path, "r") as data:
#     reader = csv.reader(data)

#     for row in reader:
#         print(row)
# ========================================================================
# csv for data analysis

# import pandas as pd

# path = r"https://raw.githubusercontent.com/softhints/Pandas-Exercises-Projects/refs/heads/main/data/europe_pop.csv"

# data = pd.read_csv(path)
# print(data)

# =========================================================================
# csv by requests

# import requests as requests
# from pathlib import Path

# path = "https://raw.githubusercontent.com/softhints/Pandas-Exercises-Projects/refs/heads/main/data/europe_pop.csv"

# response = requests.get(path)

# print(response)
# ==========================================================================
# import requests as requests
# from pathlib import Path

# path = "https://raw.githubusercontent.com/softhints/Pandas-Exercises-Projects/refs/heads/main/data/europe_pop.csv"

# response = requests.get(path)

# with open(response, "w") as file:
# print(response)
# ============================================================================
# for read from online and load it to local folder
# import csv
# import requests
# from io import StringIO

# url = "https://raw.githubusercontent.com/softhints/Pandas-Exercises-Projects/refs/heads/main/data/europe_pop.csv"

# response = requests.get(url)
# response.raise_for_status()

# reader = csv.reader(StringIO(response.text))
# output_path = r"C:/Users/Anirudh Gogikar/Downloads/csv_file_loading.csv"

# with open(output_path, "w", newline= "", encoding= "utf-8") as file:
#     writer = csv.writer(file)

#     for row in reader:
#         writer.writerow(row)
# print(row)
# ------------------------------------------
# with open(output_path, "wb") as file:
#     file.write(response.content)
# print(file)
# ===========================================
# import requests

# url = "https://dummyjson.com/products"

# response = requests.get(url=url)
# response.raise_for_status()
 
# data = response.json()

# for row in data["products"]:
#     print(row)
# ======================================================
# import json

# data = {
#     "name": "Anirudh",
#     "age": 35
# }

# json_string = json.dumps(data, indent=4)

# print(json_string)

# import json

# json_string = '{"name": "Anirudh", "age": 35}'

# data = json.loads(json_string)

# print(data)
# print(data["name"])

# import requests

# url = "https://dummyjson.com/products"

# output_path = r"C:/Users/Anirudh Gogikar/Downloads/products.json"

# response = requests.get(url, timeout=30)
# response.raise_for_status()

# with open(output_path, "wb") as file:
#     file.write(response.content)

# print("JSON file downloaded successfully")

# import json

# data = {
#     "name": "Anirudh",
#     "age": 35
# }

# json_string = json.dumps(data, indent=4)

# print(json_string)

# import json

# json_string = '{"name": "Anirudh", "age": 35}'

# data = json.loads(json_string)

# print(data)
# print(data["name"])
# ==============================================

    

# import pandas as pd
# from pathlib import Path

# folder_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/kaggle")
# archive_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/archive")

# for file_path in folder_path.glob("*.csv"):
#     df = pd.read_csv(file_path)
#     print(file_path.name)
# =====================================================================
# import pandas as pd
# from pathlib import Path
# import shutil

# source_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/kaggle")
# archive_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/archive")

# archive_path.mkdir(parents= True, exist_ok = True)

# for file_path in source_path.iterdir():

#     if file_path.is_file():

#         try:

#             destination = archive_path/file_path.name

#             shutil.move(file_path, destination)

#             print(f"move file {file_path.name}")

#         except:

#             print("file does not exist")
# ==================================================
# import pandas as pd
# from pathlib import Path
# import shutil
# from datetime import datetime

# source_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/kaggle")
# archive_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/archive")

# archive_path.mkdir(parents = True , exist_ok = True)
            
# for file_path in source_path.iterdir():

#     if file_path.is_file():

#         try:

#             timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

#             destination = archive_path/f"{file_path.stem}_{timestamp}{file_path.suffix}"

#             shutil.move(file_path, destination)

#             print(f"moved file: {file_path.name}")

#         except Exception as e:
#             print(f"no file found {file_path.name}, {e}")
# ====================================================================
# import pandas as pd
# from pathlib import Path
# import shutil
# from datetime import datetime

# destination_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/kaggle")
# source_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/archive")

# destination_path.mkdir(parents = True , exist_ok = True)
            
# for file_path in source_path.iterdir():

#     if (file_path.is_file() and file_path.name.startswith("csv_file_loading")):


#         try:

#             timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

#             destination = destination_path/f"{file_path.stem}_{timestamp}{file_path.suffix}"

#             shutil.move(file_path, destination)

#             print(f"moved file: {file_path.name}")

#         except Exception as e:
#             print(f"no file found {file_path.name}, {e}")
# ==============================================================
# from pathlib import Path
# import pandas as pd

# destination_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/kaggle/csv_file_loading_20260902_163008.csv")

# df = pd.read_csv(destination_path)
# print(len(df))
# =============================================================
# import pandas as pd
# from pathlib import Path

# destination_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/kaggle/csv_file_loading_20260902_163008.csv")

# df = pd.read_csv(destination_path)
# df = df.drop_result()

# print(len(df))
# =============================================================
# from pathlib import Path
# import pandas as pd

# source_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/archive")
# destination_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/merged.csv")

# dataframes = []

# for file_path in source_path.glob("*csv"):
#     df = pd.read_csv(file_path)
#     dataframes.append(df)

# merged_df = pd.concat(dataframes, ignore_index = True)
# merged_df.to_csv(destination_path, index = False)
# ==============================================================
# Handle missing file exception
# from pathlib import Path

# source_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/archive")

# def handle_missing_file():
#     try:
#         for file_name in source_path.iterdir():

#             if (file_name.is_file() and file_name.name.startswith("csv_file_loading")):

#                 print(f"file found {file_name.name}")

#     except FileNotFoundError:
#         print("file not found")

#     except PermissionError:
#         print("permissions are not found")

#     except Exception as error:

#         print(f"Error file name: {file_name.name}")

# ===============================================================
# import pyodbc
# import pandas as pd

# server = r"LAPTOP-QHJSLGBV\SQLEXPRESS012"
# database = "AdventureWorksDW2025"

# connection = pyodbc.connect(
#             f"DRIVER={{ODBC Driver 18 for SQL Server}};"
#             f"SERVER={server};"
#             f"DATABASE={database};"
#             f"Trusted_Connection=yes;"
#             f"TrustServerCertificate=yes;"
#         )

# print("Connected successfully!")

# query = "select top 10 * from [dbo].[vTargetMail]"

# df = pd.read_sql(query, connection)
# print(df)

# connection.close()        
# =======================================================

# import pandas as pd
# from sqlalchemy import create_engine
# from urllib.parse import quote_plus

# server = r"LAPTOP-QHJSLGBV\SQLEXPRESS01"
# database = "AdventureWorksDW2025"

# connection_string = (
#     "DRIVER={ODBC Driver 18 for SQL Server};"
#     f"SERVER={server};"
#     f"DATABASE={database};"
#     "Trusted_Connection=yes;"
#     "TrustServerCertificate=yes;"
# )

# engine = create_engine(
#     "mssql+pyodbc:///?odbc_connect=" + quote_plus(connection_string)
# )

# query = "SELECT TOP 100 * FROM dbo.DimCustomer"

# df = pd.read_sql(query, engine)

# print(df)
# ========================================================================

# import pandas as pd
# from sqlalchemy import create_engine
# from urllib.parse import quote_plus
# from pathlib import Path

# # --------------------------------------------------
# # 1. SQL Server connection
# # --------------------------------------------------

# server = r"LAPTOP-QHJSLGBV\SQLEXPRESS01"
# database = "AdventureWorksDW2025"

# connection_string = (
#     "DRIVER={ODBC Driver 18 for SQL Server};"
#     f"SERVER={server};"
#     f"DATABASE={database};"
#     "Trusted_Connection=yes;"
#     "TrustServerCertificate=yes;"
# )

# engine = create_engine(
#     "mssql+pyodbc:///?odbc_connect="
#     + quote_plus(connection_string)
# )

# # --------------------------------------------------
# # 2. Last successfully processed ID
# # --------------------------------------------------

# watermark_file = Path("last_processed_id.txt")

# if watermark_file.exists():
#     last_processed_id = int(
#         watermark_file.read_text().strip()
#     )
# else:
#     last_processed_id = 0

# print(f"Last processed SalesID: {last_processed_id}")

# # --------------------------------------------------
# # 3. Incremental query
# # --------------------------------------------------

# query = """
# SELECT
#     SalesID,
#     CustomerID,
#     ProductID,
#     SalesDate,
#     Quantity,
#     SalesAmount
# FROM dbo.FactSales
# WHERE SalesID > %(last_id)s
# ORDER BY SalesID
# """
# # --------------------------------------------------
# # 4. Read data in chunks
# # --------------------------------------------------

# total_processed = 0
# max_processed_id = last_processed_id

# for chunk in pd.read_sql(
#     query,
#     engine,
#     params={"last_id": last_processed_id},
#     chunksize=100_000
# ):

#     print(f"Received {len(chunk)} rows")

#     # --------------------------------------------------
#     # 5. Transform / validate
#     # --------------------------------------------------

#     chunk["SalesAmount"] = chunk["SalesAmount"].fillna(0)

#     chunk = chunk.drop_result(
#         subset=["SalesID"]
#     )

#     # --------------------------------------------------
#     # 6. Process the chunk
#     # --------------------------------------------------

#     # Example:
#     # chunk.to_csv(...)
#     # upload to S3
#     # insert into Snowflake
#     # etc.

#     print(
#         f"Processing SalesID "
#         f"{chunk['SalesID'].min()} "
#         f"to "
#         f"{chunk['SalesID'].max()}"
#     )

#     # --------------------------------------------------
#     # 7. Update watermark
#     # --------------------------------------------------

#     max_processed_id = max(
#         max_processed_id,
#         chunk["SalesID"].max()
#     )

#     total_processed += len(chunk)


# # --------------------------------------------------
# # 8. Save watermark
# # --------------------------------------------------

# if max_processed_id > last_processed_id:

#     watermark_file.write_text(
#         str(max_processed_id)
#     )

# print("--------------------------------")
# print(f"Rows processed: {total_processed}")
# print(f"New watermark : {max_processed_id}")
# print("--------------------------------")

# engine.dispose()

# # ===========================================
# 1. Daily file processing at 8:00 AM

# from datetime import datetime
# from airflow import DAG
# from airflow.provides.standard.operators.python import PythonOperator
# from airflow.provides.standard.operators.empty import EmptyOperator

# # check the file
# def check_file():
#     import os

#     source_path = ""

#     if os.path.exists(source_path):
#         print("source file exist")

#     else:
#         raise FileNotFoundError (
#             print(f"source file not exist in : {source_path} ")
#         )

# # process the file
# def process_file():

#     import pandas as pd

#     df = pd.read_csv(source_path)

#     print("file processing starting")

#     print(f"number of rows are : {len(df)}")

#     df["total"] = df["amount"] - df["discount"]

#     print(df)

# #  load the file in datalake
# def load_file():
#     import pandas as pd
#     destination_path = ""
#     df = pd.write_csv(destination_path)

#     print("files are loaded")

# #  create a DAG
# with DAG (
#     task_id = "sales_file",
#     shedule = "* 8 0 0 0",
#     start_date = datetime(2026,9,11),
#     catchup = False,
#     tags = ["sales", "total"]
# ) as dag:

#     start = EmptyOperator(
#         task_id = "start"
#     )

#     file_check_task = PythonOperator(
#         task_id = "check file exist",
#         python_callable = check_file
#     )

#     process_file_task = PythonOperator(
#         task_id = "process file",
#         python_callable = process_file
#     )

#     load_file_destination_task = PythonOperator(
#         take_id = "load_file",
#         python_callable = load_file
#     )

#     end = PythonOperator(
#         task_id = "end"
#     )

# start >> file_check_task
# file_check_task >> process_file_task
# process_file_task >> load_file_destination_task
# load_file_destination_task >> end

# ======================================================================
# define task dependencies 
# from datetime import datetime
# from airflow import DAG
# from airflow.providers.standard.operators.python import PythonOperator
# from airflow.providers.standard.operators.empty import EmptyOperator
# from airflow.providers.standard.operators.python import PythonSensor

# def check_file():
#     s3_path = "s3/folders/orders/orders.csv"
#     latest_file = max(s3_path)

#     import os

#     os.path.exists(latest_file)

#     print(f"latest file : {latest_file}")

# def validate_file():

#     import pandas as pd
#     s3_path = "s3/folders/orders/orders.csv"
#     latest_file = max(s3_path)

#     df= pd.read_csv(latest_file)
#     total_rows = len(df)

#     if total_rows == 0:
#         raise ValueError (
#             print("File does not exist rows")
#         )

# def snowflake_load():
#     import pandas as pd
#     snowflake_path = "snowflake/fact_orders"

#     df = pd.write_csv(snowflake_path)

#     print(f"data loaded into : {snowflake_path}")

# with DAG(
#     task_id = "read_validate_load",
#     start_date = datetime(2026,9,11),
#     catchup = False,
#     tags = ["read", "validate", "load"]
# ) as dag:

#     start = EmptyOperator(
#         task_id = "start"
#     )

#     read_task = PythonSensor(
#         task_id = "read the latest file",
#         python_callable = check_file
#     )

#     validate_task = PythonOperator(
#         task_id = "validate file",
#         python_callable = validate_file
#     )

#     load_file_task = PythonOperator(
#         task_id = "load file",
#         python_callable = snowflake_load
#     )

#     end = PythonOperator(
#         task_id = "end"
#     )

# start >> read_task
# read_task >> validate_task
# validate_task >> load_file_task
# load_file_task >> end
# ==================================================
# Retry failed operation

# import requests
# import time

# url = "https://raw.githubusercontent.com/softhints/Pandas-Exercises-Projects/refs/heads/main/data/europe_pop.csv."

# max_attempts = 3

# try:

#     for attempt in range(1, max_attempts + 1):

#         print(f"For a attempts : {attempt}/{max_attempts}")

#         response = requests.get(url,
#                                 timeout = 10)

#         response.raise_for_status()

#         print("file downloaded successfully")
#         print(f"HTTP status is : {response.status_code}")

#         break

# except requests.exceptions.RequestException as error:

#     print(f"request failed :{error}")

#     if attempt == max_attempts:
#         print("Reached to max attempts")
#         raise

#     print("wait for 5 sec")
#     time.sleep(5)
# =============================================================================

# import requests
# import time

# url = "https://raw.githubusercontent.com/softhints/Pandas-Exercises-Projects/refs/heads/main/data/europe_pop.csv"

# max_retries = 3

# for attempt in range(1, max_retries + 1):

#     try:
#         print(f"Downloading file - Attempt {attempt}/{max_retries}")

#         response = requests.get(
#             url,
#             timeout=10
#         )

#         if response.status_code == 404:
#             raise FileNotFoundError(
#                 f"File does not exist: {url}"
#             )

#         response.raise_for_status()

#         print("File downloaded successfully")

#         # Process the file here
#         with open("europe_pop.csv", "wb") as file:
#             file.write(response.content)

#         print("File saved successfully")

#         break

#     except FileNotFoundError as error:

#         print(f"Permanent error: {error}")
#         raise

#     except requests.exceptions.RequestException as error:

#         print(f"Network error: {error}")

#         if attempt == max_retries:
#             print("Maximum retry attempts reached")
#             raise

#         wait_time = 5 * attempt

#         print(
#             f"Retrying after {wait_time} seconds..."
#         )

#         time.sleep(wait_time)
# =============================================================
#  Handle API requests

# if response.status_code == 400:
#     raise ValueError("Bad API request")

# if response.status_code == 401:
#     raise ValueError("Unatherized - check API credentials")

# if response.status_code == 404:
#     raise ValueError("API endpoint not found")
# =============================================================
#  Handle timeout exceptions

# import requests
# import time

# url = "https://api.example.com/customers"

# max_retries = 3

# for attempt in range(1, max_retries + 1):

#     try:
#         print(f"API request - Attempt {attempt}/{max_retries}")

#         response = requests.get(
#             url,
#             timeout=10
#         )

#         response.raise_for_status()

#         data = response.json()

#         print("API request successful")
#         print(data)

#         break

#     except requests.exceptions.Timeout as error:

#         print("API is not responding within 10 seconds")

#         if attempt == max_retries:
#             print("Maximum retry attempts reached")
#             raise

#         print("Retrying in 5 seconds...")
#         time.sleep(5)

#     except requests.exceptions.RequestException as error:

#         print(f"API request failed: {error}")

#         if attempt == max_retries:
#             print("Maximum retry attempts reached")
#             raise

#         print("Retrying in 5 seconds...")
#         time.sleep(5)
# ==========================================================
# Handle authentication failure

# headers = "BEARER token"

# response = requests.get(url,
#                         headers,
#                         timeout = 5)

# if response.status_code == 401:
#     print("Authentication error : {headers}")

#     raise PermissionError("API authentication error")
# ============================================================
# Handle invalid json
# my logic => check for record => if it is starts with certain prefix then and is json => else except FileNotFoundError

# from pathlib import Path
# import json
# url = Path("https://raw.githubusercontent.com/softhints/Pandas-Exercises-Projects/refs/heads/main/data/europe_pop.csv")

# for file in url.iterdir():

#     try:
#         if (
#             file.is_file() and 
#             file.name.starswith() == "customer" and 
#             file.suffix.lower() == ".json"):

#             with file.open("r", encoding= "utf-8") as json_data:
#                 data= json.load(json_data)

#             print("load file successfully")

#     except json.JSONDecoderError as error:

#         print(f"invalid JSON file :{file.name}")
#         print(f"JSON error: {error}")

#     except FileNotFoundError:

#         print(f"file is not found: {file}")

# ========================================================================
# skip bad record while processing
# import json

# with open("r", "customers.csv", encoding = "utf-8") as file:
#     records = json.load(file)


#     for row in records:
#         try:

#             row["customer_id"] = int(row["customer_id"])
#             row["name"] = str(row["name"])

#             print("file loaded succesfully")

#         except (KeyError, ValueError) as error:

#             print(f"data is invalid : {error}")

#             continue
# =======================================================================
# log failed records

# import json
# import logging

# logging.basicConfig(
#     filename="failed_records.log",
#     level=logging.ERROR,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )

# records = [
#     {"customer_id": 101, "name": "Anirudh"},
#     {"customer_id": "ABC", "name": "Rahul"},
#     {"name": "John"},
#     {"customer_id": 104, "name": "David"}
# ]

# for record in records:
#     try:
#         customer_id = int(record["customer_id"])
#         customer_name = record["name"]

#         print(f"Processing customer: {customer_id} - {customer_name}")

#     except (ValueError, KeyError) as error:
#         logging.error(
#             f"Failed record: {record} | Reason: {error}"
#         )

#         continue
# =========================================
# rollback database transaction

# import pyodbc

# connection = pyodbc.connect(
#     "DRIVER={ODBC Driver 18 for SQL Server};"
#     r"SERVER=LAPTOP-QHJSLGBV\SQLEXPRESS01;"
#     "DATABASE=AdventureWorksDW2025;"
#     "Trusted_Connection=yes;"
#     "TrustServerCertificate=yes;"

# )

# cusror = connection.cursor()

# try:

#     # process the data
#     cusror.commit()

# except Exception as error:

#     cusror.rollback()

# finally:
#     cusror.close()
#     connection.close()
# ===========================================
#  Raise custom exception

# try:
#     number = int("ABC")

# except Exception as error:
#     raise ValueError(f"Failed to convert value: {error}")
# =============================================
# Global exception handler

# import sys
# import logging

# logging.basicConfig(
#     filename = "global_exception.log",
#     level = logging.ERROR,
#     format = "%(asctime)s - %(levelname)s - %(messages)s"
# )

# def global_exception_handler(exception_type, excetion_value, traceback):

#     logging.error(

#         "Unhandled error",

#         exc_info= (exception_type, excetion_value, traceback)
#     )


#     print("unexpected file error found, please check log file")


# sys.excepthook = global_exception_handler
# ======================================================
# Handle missing file exception

# import pandas as pd
# from pathlib import Path

# url = Path(r"C:/Users/Anirudh Gogikar/Downloads/customer")

# try:

#     for file in url.iterdir():

#         if (file.is_file() and file.name.startswith("..")):

#             # with open(file, "r") as data:
#             #     df = pd.read_csv(data)

#             print(f"file name: {file.name}")

# except FileNotFoundError as error:

#     print(f"file missing : {error}")

# from pathlib import Path

# source_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/customer")

# file_path = source_path/"erged.csv"

# try:

#     if not source_path.exists():
#         raise FileNotFoundError(
#         f"file does not exist: {source_path}")
   

#     if not file_path.exists:
#         raise FileNotFoundError(
#         f"file does not exist: {file_path}")
    

# except FileNotFoundError as error:
#     print(f"File does not exist : {error}")

# except PermissionError as error:
#     print(f"Authentication issue : {error}")

# except Exception as error:
#     print(f"Unexcepted error : {error}")
# ==============================================================
# from pathlib import Path
# import pandas as pd
# import shutil
# import logging

# source_path = Path(r"C:/Users/Anirudh Gogikar/Downloads/customer")

# failed_path = source_path / "check invalid data"
# failed_path.mkdir(parents=True, exist_ok=True)

# logging.basicConfig(
#     filename="csv_validation.log",
#     level=logging.ERROR,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )

# expected_columns = ["date","year", "month", "week"]

# for file_path in source_path.glob("*.csv"):

#     try:
#         print(f"Processing: {file_path.name}")

#         # Read CSV
#         df = pd.read_csv(file_path)

#         if list(df.columns) != expected_columns:
#             raise ValueError(
#                 f"Invalid CSV header. Expected: {expected_columns}, "
#                 f"Found: {list(df.columns)}"
#             )

#         print("CSV is valid")
#         print(df)


#     except pd.errors.ParserError as error:

#         logging.error(
#             f"Invalid CSV format: {file_path.name} | Reason: {error}"
#         )

#         # Move invalid file to failed folder
#         destination = failed_path / file_path.name

#         shutil.move(file_path, destination)

#         print(
#             f"Invalid CSV format: {file_path.name}"
#         )
#         print(
#             f"Moved to failed folder: {destination}"
#         )

#     except FileNotFoundError:

#         logging.error(
#             f"File not found: {file_path}"
#         )

#         print(f"File not found: {file_path}")

#     except PermissionError:

#         logging.error(
#             f"Permission denied: {file_path}"
#         )

#         print(f"Permission denied: {file_path}")

#     except Exception as error:

#         logging.error(
#             f"Unexpected error: {file_path.name} | "
#             f"Reason: {error}"
#         )

#         print(
#             f"Unexpected error: {file_path.name}"
#         )

# from pathlib import Path
# import pandas as pd
# import logging

# source_path1 = ""

# logging.basicConfig(
#     filename= "invalid_details_file.csv",
#     level = logging.ERROR,
#     format = "%(asctime)s - %(error)s - %(message)s"
# )

# failed_path1 =  source_path1/"failed"
# Path.mkdir(parents = True, exist_ok= True)

# existed_columns = ["day", "year", "week","month"]

# for file_name in source_path1.glob("*.csv"):

# try:

#         df = pd.read_csv(file_name)

#         print("File processing started")

#         if list(df.columns) != existed_columns:
#              raise ValueError(
#                   print(f"file name : {file_name.name}")
#              )

#         print(f"")

# ===================================================================
# create reusable ETL function

# logic >> extract data from AWS S3 (intiate credentials)/ sql server >> transform the data >> load it into snowflake.

# import boto3
# import pandas as pd
# from io import BytesIO

# s3 = boto3.client("s3")

# bucket_name = "retail-sales-analytics-898565151550-us-east-1-an"
# s3_key = "landing/sales/sales_20260829_203556.json"

# response = s3.get_object(
#     Bucket = bucket_name,
#     Key = s3_key
# )

# df = pd.read_json(
#         BytesIO(response["Body"].read())
# )

# df["absolute_amount"] = abs(df["profit_amount"])
# df = df.drop_result()
# print(df)

# =================================================================================
# Create a DAG runs every day at 8 am

# from datetime import datetime
# import requests 

# from airflow.providers.standard.operators.python import PythonOperator
# from airflow import DAG

# def run_categories_pipeline():
    
#       print("Run python categories file everyday at 8:00 AM")

# def run_products_pipeline():
#      print("Run python products file everyday at 8:00 AM")

# def run_geography_pipeline():
#      print("Run python geography file everyday at 8:00 AM")

# def run_fact_sales_pipeline():
#      print("Run python fact sales file everyday ")

# with DAG(
#     dag_id = "Daily sales pipeline",
#     start_date = datetime(2026,9,29),
#     schedule = "0 8 * * *",
#     catchup = False,
#     tags = ["sales"]
# ) as dag:

#     run_categories_task = PythonOperator(

#         task_id = "categories_pipeline",
#         python_callable = run_categories_pipeline
 
#     )

#     run_products_task = PythonOperator(
#          task_id = "products_pipeline",
#          python_callable  = run_products_pipeline
#     )

#     run_geography_task = PythonOperator(
#          task_id = "geography_pipeline",
#          python_callable = run_geography_pipeline
#     )

#     run_fact_sales_task = PythonOperator(
#          task_id = "fact sales pipeline",
#          python_callable = run_fact_sales_pipeline
#     )

# run_categories_task >> run_fact_sales_pipeline
# run_products_task >> run_fact_sales_pipeline
# run_geography_task >> run_fact_sales_pipeline
# ===================================================================================
# create a DAG using BranchPythonOperator
# from datetime import datetime

# from airflow import DAG
# from airflow.providers.standard.operators.python import (PythonOperator, BranchPythonOperator)
# from airflow.providers.standard.operators.empty import EmptyOperator

# def check_valid_file():
#      print("started vaidattion of file")
#      return True

# def status_valid_file():
#      status_valid_file == check_valid_file()

#      if status_valid_file: 
#           print("file is valid")

#      else:
#           print("Invalid file")

# def valid_file_to_snowflake():
#      print("files are moved to snowflake raw table")

# def rejected_to_folder():
#      print("Invalid files are moved to rejected folder")
     
# with DAG(
#      dag_id = "check_valid_files",
#      schedule = "0 8 * * *",
#      start_date = datetime(2026,10,1),
#      catchup = False,
#      tags = ["valid_files, rejected_files"] 
# ) as dag:

#      start_task = EmptyOperator(
#           task_id = "start"
#      )

    
#      valid_file_status_task = BranchPythonOperator(
#           task_id = "file_status",
#           python_callable = status_valid_file

#      )

#      load_snowflake_task = PythonOperator(
#           task_id = "load_to_snowflake",
#           python_callable = valid_file_to_snowflake
#      )

#      rejected_folder_task = PythonOperator(
#           task_id = "rejected_to_folder",
#           python_callable = rejected_to_folder
#      )

#      end_task = PythonOperator(
#           task_id = "End"
#      )

# start >>  valid_file_status_task

# valid_file_status_task >> load_snowflake_task
# valid_file_status_task >> rejected_folder_task

# load_snowflake_task  >> end
# rejected_folder_task >> end

# ======================================================================================== 
# Create reusable ETL function

# from io import BytesIO 
# import pandas as pd


# def extract_from_s3(s3_client, bucket_name, s3_key):
#     response = s3_client.get_object(
#         Bucket = bucket_name,
#         Key = s3_key
#     ).\.venv\Scripts\Activate.ps1

#     df = pd.read_csv(
#         BytesIO(response["body"].read())
#     )

#     return df

# def transformation(df):

#     df = df.copy()
#     df = df.drop_result()

#     return df

# def load_to_snowflake(
#         connection,
#         df,
#         table_name,
#         schema_name
# ):
#     success, chunks, rows, output = write_pandas(
#         conn = connection,
#         df = df,
#         table_name = table_name,
#         schema_name = schema_name,
#         auto_create_table = False,
#         overwrite = False

#     )

#     if not success:
#         raise RuntimeError(
#             f"failed to load data {schema_name}.{table_name}"
#         )

#     print(
#         f"loaded {rows} rows into"
#         f"{schema_name}.{table_name}"
#     )

# def run_etl(       
#         s3_client,
#         snowflake_connection,
#         bucket_name,
#         s3_key,
#         table_name,
#         schema_name):

#     print(f"extranction data from bucket name: {bucket_name}")

#     df = extract_from_s3(
#         s3,
#         bucket,
#         key

#     )
#     print(f"extacted rows {len(df)}")

#     df = transformation(df)

#     print(f"total rows tansformed {len(df)}")

#     load_to_snowflake(
#         connection,
#         df,
#         schema_name,
#         table_name
#     )

#     print("ETL completed succesfully")
    
# # ========================
# import boto3
# s3 = boto3.client(
#     "s3",
#     region_name = "ap-south-1"
# )

# run_etl(
#     s3_client = s3,
#     snowflake_connection= connection,
#     bucket_name= "name of s3 bucket",
#     s3_key= "key",
#     table_name= "SALES",
#     schema_name= "RAW"
# )

# =========================================================================================
# Create utility module
# Create configuration reader
# Create date utility functions
# Create file loader function

# Read CSV file

# from pathlib import Path
# import pandas as pd

# file_path = Path(r"C:\Users\Anirudh Gogikar\Downloads\START-Master-Pivot-Tables.xlsx")

# data = pd.read_excel(file_path,
#                      sheet_name = "Data",
#                      engine = "openpyxl")

# print(data)

# Write CSV file
# Read JSON file
# Write JSON file
# Read Parquet file
# Write Parquet file

# import csv 
# file_path = Path(r"C:\Users\Anirudh Gogikar\Desktop\START-Master-Pivot-Tables1.csv")
# # data1 = pd.read_csv(file_path)
# destination_path = Path(r"C:\Users\Anirudh Gogikar\Desktop\destination.csv")

# with open(file_path, mode= "r", newline = "", encoding = "utf-8") as file:
#     reader = csv.reader(file)

#     for row in reader:
#         print(row)

# import csv

# data = [
#     ["customer_id", "customer_name", "city"],
#     [101, "John", "Hyderabad"],
#     [102, "David", "Mumbai"],
#     [103, "Smith", "Bangalore"]
# ]

# with open("customers.csv", mode="w", newline="", encoding="utf-8") as file:
#     writer = csv.writer(file)

#     writer.writerows(data)

# import json
# from pathlib import Path 

# file_name = Path(r"C:\Users\Anirudh Gogikar\Desktop\Github\Retail_Sales_Analytics\data\generated\master\brands\brands_20261113_161111_608471.json")

# with open(source_path, mode= "r", newline= "", encoding = "utf-8") as file:
#       data = json.load(file)

# with open(destination_path, mode = "w", newline= "", encoding = "utf-8") as file:
#         json.dump(data, file, indent = 4, ensure_ascii= False)

# from pathlib import Path
# import csv

# folder_path = Path(r"C:\Users\Anirudh Gogikar\Desktop\project sample data/")
# file_paths = folder_path.glob("*csv")

# for file_path in file_paths:

#     with open(file_path, mode= "r", newline = "", encoding = "utf-8") as file:
#         reader = csv.reader(file)

#         for file in reader:
#             print(file)


# from pathlib import Path
# import csv

# folder_path = Path(
#     r"C:\Users\Anirudh Gogikar\Desktop\project sample data"
# )

# file_paths = list(folder_path.glob("*.csv"))

# target_path = Path(
#     r"C:\Users\Anirudh Gogikar\Desktop\project sample data\destination")

# if not file_paths:
#     print("No CSV files found")

# for file_path in file_paths:

#     record_count = 0

#     try:
#         with open(file_path, "r", newline="", encoding="utf-8") as file:

#             reader = csv.DictReader(file)

#             for row in reader:
#                 record_count += 1

#                 # Process each record here
#                 print(file_path.name, row)

#         print(f"SUCCESS: {file_path.name} - {record_count} records")

#         with open(target_path, mode= "w", newline= "", encoding= "utf-8") as file1:
#             writer = csv.DictWriter(file1,
#                                     fieldnames= reader.fieldnames)

#     except (OSError, csv.Error, UnicodeError) as error:
#         print(f"FAILED: {file_path.name} - {error}")

# =============================================================================

# import pandas as pd

# old_data = pd.DataFrame([
#     {"customer_id": 101, "customer_name": "John", "city": "Hyderabad"},
#     {"customer_id": 102, "customer_name": "David", "city": "Mumbai"},
#     {"customer_id": 103, "customer_name": "Smith", "city": "Bangalore"}
# ]).set_index("customer_id")

# new_data = pd.DataFrame([
#     {"customer_id": 101, "customer_name": "John", "city": "Hyderabad"},
#     {"customer_id": 102, "customer_name": "David", "city": "Pune"},
#     {"customer_id": 103, "customer_name": "Smith", "city": "Bangalore"}
# ]).set_index("customer_id")

# common_ids = set(old_data.index) & set(new_data.index)

# modified_ids = []

# for customer_id in common_ids:

#     if not old_data.loc[customer_id].equals(
#         new_data.loc[customer_id]
#     ):
#         modified_ids.append(customer_id)

# print("Modified customer IDs:", modified_ids)

# customers_old = [
#     {
#         "customer_id": 101,
#         "customer_name": "John",
#         "city": "Hyderabad",
#         "status": "Active"
#     },
#     {
#         "customer_id": 102,
#         "customer_name": "David",
#         "city": "Mumbai",
#         "status": "Active"
#     },
#     {
#         "customer_id": 103,
#         "customer_name": "Smith",
#         "city": "Bangalore",
#         "status": "Active"
#     },
#     {
#         "customer_id": 104,
#         "customer_name": "Peter",
#         "city": "Chennai",
#         "status": "Active"
#     }
# ]

# customers_new = [
#     {
#         "customer_id": 101,
#         "customer_name": "John",
#         "city": "Hyderabad",
#         "status": "Active"
#     },
#     {
#         "customer_id": 102,
#         "customer_name": "David",
#         "city": "Pune",
#         "status": "Active"
#     },
#     {
#         "customer_id": 103,
#         "customer_name": "Smith",
#         "city": "Bangalore",
#         "status": "Active"
#     },
#     {
#         "customer_id": 105,
#         "customer_name": "Asha",
#         "city": "Chennai",
#         "status": "Active"
#     }
# ]

# customers_old_keys = set(customers_old.keys())
# print(customers_old_keys)

# customers_new_keys = set(customers_new.keys())
# print(customers_new_keys)
# ===================================================
# create resuable ETL function

# import pandas as pd
# import logging
# from pathlib import Path
# import time

# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )

# def reusable_etl(
#     source_file,
#     target_file,
#     required_columns,
#     business_key,
#     chunksize=10000
# ):

#     start_time = time.time()

#     total_records = 0
#     loaded_records = 0
#     rejected_records = 0

#     source_file = Path(source_file)
#     target_file = Path(target_file)

#     # Normalize configuration
#     required_columns = [
#         col.strip().lower() for col in required_columns
#     ]

#     business_key = business_key.strip().lower()

#     try:

#         # Check source file
#         if not source_file.exists():
#             raise FileNotFoundError(source_file)

#         # Create destination directory
#         target_file.parent.mkdir(
#             parents=True,
#             exist_ok=True
#         )

#         # Fresh full-load output
#         if target_file.exists():
#             target_file.unlink()

#         # 1. Extract
#         for chunk in pd.read_csv(
#             source_file,
#             chunksize=chunksize
#         ):

#             total_records += len(chunk)

#             # 2. Validate
#             chunk.columns = (
#                 chunk.columns.str.strip().str.lower()
#             )

#             missing_columns = (
#                 set(required_columns) - set(chunk.columns)
#             )

#             if missing_columns:
#                 raise ValueError(
#                     f"Missing columns: {missing_columns}"
#                 )

#             if business_key not in chunk.columns:
#                 raise ValueError(
#                     f"Business key missing: {business_key}"
#                 )

#             # 3. Transform
#             original_count = len(chunk)

#             # Remove records with missing business keys
#             chunk = chunk.dropna(
#                 subset=[business_key]
#             )

#             # Remove result within this batch
#             chunk = chunk.drop_result(
#                 subset=[business_key],
#                 keep="last"
#             )

#             # Standardize string columns
#             for column in chunk.select_dtypes(
#                 include=["object", "string"]
#             ).columns:

#                 chunk[column] = (
#                     chunk[column]
#                     .astype("string")
#                     .str.strip()
#                 )

#             # Calculate rejected records
#             rejected_records += original_count - len(chunk)

#             # 4. Load
#             if not chunk.empty:

#                 chunk.to_csv(
#                     target_file,
#                     mode="a",
#                     header=not target_file.exists(),
#                     index=False
#                 )

#                 loaded_records += len(chunk)

#         # 5. Execution summary
#         duration = time.time() - start_time

#         # Count actual output records
#         if target_file.exists():
#             output_rows = sum(
#                 1 for _ in open(
#                     target_file,
#                     encoding="utf-8"
#                 )
#             ) - 1
#         else:
#             output_rows = 0

#         logging.info("ETL completed successfully")
#         logging.info("Total records extracted: %s", total_records)
#         logging.info("Total records loaded: %s", loaded_records)
#         logging.info("Total records rejected: %s", rejected_records)
#         logging.info("Output file rows: %s", output_rows)
#         logging.info("Execution time: %.2f seconds", duration)

#         return {
#             "status": "SUCCESS",
#             "extracted": total_records,
#             "loaded": loaded_records,
#             "rejected": rejected_records,
#             "output_file_rows": output_rows,
#             "duration": round(duration, 2)
#         }

#     except Exception:

#         logging.exception("ETL pipeline failed")
#         raise

# source = Path(r"C:\Users\Anirudh Gogikar\Desktop\project sample data\START-Master-Pivot-Tables1.csv")
# destination = Path(r"C:\Users\Anirudh Gogikar\Desktop\project sample data\Destination\output.csv")

# result = reusable_etl(
#                 source_file = source,
#                 target_file = destination,
#                 required_columns = ['id number', 'region', 'product', 'sales method', 'revenues', 'price per unit', 'cost per unit', 'date', 'expenses', 'quantity'],
#                 business_key = "id number",
#                 chunksize=1000000
#             )

# print(result)

# ===============================

# list1 = [1,2,2,3,3,3,4,4,4,4]
# seen = set()
# duplictates = set()

# for char in list1:
#     if char in seen:
#          duplictates.add(char)

#     else:
#          seen.add(char)

# print(duplictates)

# from collections import Counter

# result = [key for key, value in Counter(list1).items() if value > 1]
# print(result)
# =======================================================================
# _dict = { row["customer_id"]: row for row in old_data}
# new_dict = { row["customer_id"]: row for row in new_data}

# for cid in old_ids & new_ids:
#     old_record = old_dict[cid]
#     new_record = new_dictt[cid]

#     changes = {}

#     for key in old_record:
#         if key == "customer_id":
#             cont
# oldinue

#         if old_record[key] != new_record.get(key):

#             changes[key] = {
#                 "old_record" : old_record[key],
#                 "new_record" : new_record[key]
#             }

#      if changes:
#         modified.append({
#             "customer_id" : cid,
#             "changes" : changes
#         })

#      else: 
#         unchanged.append(new_record)
# ===========================================
# Send GET request

# import requests

# response = requests.get(url = 'https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m', 
#                         timeout= 2)
# response.raise_for_status()
# print(response.status_code)
# data = response.json()
# print(data)

# import requests

# url = "https://api.open-meteo.com/v1/forecast"

# params = {
#     "latitude": 52.52,
#     "longitude" : 13.41,
#     "hourly" : "temperature_2m"
# }

# try :

#     response = requests.get(url = url,
#                             params= params,
#                             timeout= 10)

#     response.raise_for_status()
#     print(response.status_code)

#     data = response.json()

#     print(data)

# except requests.exceptions.Timeout:
#     print("Request timed out.")

# except requests.exceptions.HTTPError as e:
#     print(f"HTTP error: {e}")

# except requests.exceptions.RequestException as e:
#     print(f"Request failed: {e}")

# except ValueError as e:
#     print(f"Invalid JSON response: {e}")


# ==================================
# Send POST request

# import requests

# url = ""

# payload = {
#     "title" : "Data Engineering",
#     "body" : "learning how to use POST request with server or api",
#     "userId": 1
# }

# response = requests.post(
#     url = url,
#     json= payload,
#     timeout= 10
# )
# response.raise_for_status()

# print(response.status_code)

# data = response.json()
# print(data)
# =================================
# Send delete request

# import requests

# url = ""

# payload = {
#     "name": "data engineering",
#     "course" : "working on create post method",
#     "userId" : 1,
#     "id": 101
# }


# response = requests.delete(
#     url= url,
#     json= payload,
#     timeout= 10

# )

# response.raise_for_status()

# print(response.status_code)
# =================================
# Authenticate using API key
# import os
# import requests

# api_key = os.getenv("")

# url = ""

# headers = {
#     "x-api-key" : api_key
# }

# response = requests.get(

#     url = url,
#     headers = headers,
#     timeout = 10

# )

# response.raise_for_status()
# print(response.status_code)

# print(response.json())
# =================================
# Authenticate using OAuth

# import requests
# import os

# tocken_url = "http://api.example.com/oauth/tocken"

# client_id = os.getenv("CLIENT_ID")
# client_secret = os.getenv("CLIENT_SECRET")

# response = requests.get(
#             url = tocken_url,
#             data = {
#                 "grant_type" : "client_credentials"
#             },
#             auth= (client_id, client_secret),
#             timeout = 10
#             )

# response.raise_for_status()
# tocken_data = response.json()

# access_tocken = tocken_data["access_tocken"]
# headers = {
#     "Authorization" : f"Bearer {access_tocken}"
# }

# api_url = "https://api.example.com/sales"

# headers = {
#     "Authorization": f"Bearer {access_token}"
# }

# response = requests.get(
#     api_url,
#     headers=headers,
#     timeout=10
# )

# response.raise_for_status()

# sales_data = response.json()

# print(sales_data)

# =================================
# Handle API pagination

# import requests
# url = "https://api.open-meteo.com/v1/forecast"

# all_records = []
# page = 1
# limit = 1000

# while True:

#     params = {
#         "page" : page,
#         "limit": limit
#     }

#     response = requests.get(
#         url = url,
#         params = params,
#         timeout= 30
#     )

#     response.raise_for_Status()

#     data = response.json()

#     records = data["data"]

#     if not records:
#         break

#     print(f"page{page}: records{len(records)}")
# =================================
# Handle rate limiting

# import requests
# import time

# url = "url"

# while True:

#     response = requests.get(url, timeout = 30)

#     if response.status_code == 429:
#         time.sleep(10)
#         continue

#     response.raise_for_status()
#     data = response.json()

#     break
# # ================================
# # Retry failed API request

# while True:

#     response = requests.get(url= url,
#                             timeout = 30,
#                             retries = 3)

    
# # ================================
# # Parse JSON response

# import requests
# import json

# response = requests.get(url, timeout= 30)

# response.raise_for_status()
# response.status_code

# data = response.json

# ===============================
# Upload file using API
# ===============================
# Download file using API
# Handle timeout
# Validate API response
# Build reusable API client

# ====================================

# import json
# from pathlib import Path

# config_dir = Path("data/config")

# backup_file = config_dir / "product_tax_rates.json.bak"
# current_file = config_dir / "product_tax_rates.json"

# with backup_file.open("r", encoding="utf-8") as file:
#     original_records = json.load(file)

# with current_file.open("r", encoding="utf-8") as file:
#     current_records = json.load(file)

# preserved_records = current_records[:len(original_records)]

# print("Original records:", len(original_records))
# print("Current records:", len(current_records))
# print("Preserved records:", len(preserved_records))

# if original_records == preserved_records:
#     print("PASS: Original records preserved exactly.")
# else:
#     print("FAIL: Original records have changed.")

#     for index, (old, new) in enumerate(
#         zip(original_records, preserved_records)
#     ):
#         if old != new:
#             print(f"First mismatch at record {index}")
#             print("Original:", old)
#             print("Current:", new)
#             break

# =======================================
# import json
# from pathlib import Path

# source_file = Path("data/config/product_tax_rates.json")

# output_file = Path(
#     "data/config/product_tax_rates/historical_2025.json"
# )

# with source_file.open("r", encoding="utf-8") as file:
#     records = json.load(file)

# historical_records = [
#     record
#     for record in records
#     if record["effective_start_date"] == "2025-01-01"
#     and record["effective_end_date"] == "2025-12-31"
# ]

# if len(historical_records) != 525:
#     raise ValueError(
#         f"Expected 525 historical records, found {len(historical_records)}"
#     )

# if len({r["product_id"] for r in historical_records}) != 525:
#     raise ValueError("Duplicate product IDs found.")

# output_file.parent.mkdir(parents=True, exist_ok=True)

# with output_file.open("w", encoding="utf-8") as file:
#     json.dump(historical_records, file, indent=4)

# print("Historical configuration created successfully.")
# print(f"Records: {len(historical_records)}")
# print(f"Output: {output_file}")
# ========================================================
# Upload file using API

import requests

url = 'http://.com/uploads/'

file_path = "sales_data.csv"

with open(file_path, "rb") as file:
    files = {"file": (file_path, file, "text/csv")}

response = requests.post(url,
                         files = files
                         timeout = 30)

response.raise_for_status()

status_code = response.status_code
print(status_code)

# ========================================================
# Upload file using API

# file_path = "sales_data.csv"

try:
        response = requests.get(url, timeout = 30)
        response.raise_for_status()

        with open(file_path, 'wb') as file:
            file.write(response.content)

        print("file loaded successfully")

except requests.exceptions.RequestException:
        print(f"Download failed:" {e})
# ========================================================
# Validate API response

import requests

url = ""

try:

      response = requests.get(url,
                              timeout= 30)
      response.raise_for_status()

      data = response.json()

      if not isinstance(data, dict):
            raise ValueError()

      if data.get("status") != "success":
            raise ValueError()

      
# ========================================================
# Build reusable API client






