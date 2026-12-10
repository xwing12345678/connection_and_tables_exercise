# imports
import mysql.connector
from mysql.connector.abstracts import MySQLConnectionAbstract
from mysql.connector.errors import IntegrityError
from mysql.connector.pooling import PooledMySQLConnection

# from the presentation 1 

connection_params:dict[str,str|int] ={
'host':"localhost",
'port':3306,
'user':"root",
'password':"kodkod"
,'database':"school"}

def get_connection(
    existing_conn: MySQLConnectionAbstract | PooledMySQLConnection | None = None,
    config_params: dict[str, str|int] = connection_params,
):
    if existing_conn is not None and existing_conn.is_connected():
        return existing_conn
    return mysql.connector.connect(**config_params)

connection = get_connection(None,connection_params)

# T1
# sql_commands = ['SELECT 1 + 1;','SELECT "ok" ;']
# message_list:list[str] = ["The database computed:",'Status:']
# def run_checks(sql_commands:list[str],message_list,connection_params:dict,connection: MySQLConnectionAbstract |PooledMySQLConnection | None = None):
#     connection = get_connection(connection,connection_params)
#     try:
#         cursor = connection.cursor()
#         output_list = []        
#         for sql_command in sql_commands:
#                 cursor.execute(sql_command)
#                 row = cursor.fetchone()
#                 output_list.append(row)
#         for index,row in enumerate(output_list):     
#             if row is not None and not isinstance(row, dict):
#                 print(message_list[index], row[0])
#     finally:
#         connection.close()
#         print("Connection closed")
# run_checks(sql_commands,message_list,connection_params)

#T2
create_students_sql = '''CREATE TABLE IF NOT EXISTS students (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100) NOT NULL,
age INT NOT NULL,
email VARCHAR(100) NOT NULL UNIQUE
);
'''

def table_check(sql_command:str,connection:MySQLConnectionAbstract | PooledMySQLConnection | None,connection_params:dict[str, str|int]):
    connection = get_connection(connection,connection_params)
    try:
        cursor = connection.cursor()
        cursor.execute(sql_command)
        print('table ready')
        connection.commit()
    finally:
        connection.close()   
table_check(create_students_sql,connection,connection_params)
table_check(create_students_sql,connection,connection_params)

# T4
insert_students_command = '''INSERT INTO students (name, age, email)
VALUES ('Dana', 24, 'dana@mail.com'),
('Avi', 31, 'avi@mail.com'),
('Noa', 22, 'noa@mail.com'); '''
table_name = 'students'
def insert_into_table(table_name:str,insert_command:str,connection:MySQLConnectionAbstract | PooledMySQLConnection | None,connection_params:dict[str, str|int]):
    connection = get_connection(connection,connection_params)
    try:
        cursor = connection.cursor()
        cursor.execute(insert_command)
        connection.commit()
        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()
        print (f"Rows:{len(rows)} ") 
    except IntegrityError as integ:
        print(f'Rejected: {integ.msg}')       
    finally:
        connection.close()

print(insert_into_table(table_name,insert_students_command,connection,connection_params))

#T5
insert_duplicate_student = '''INSERT INTO students (name, age, email)
VALUES ('Dana', 24, 'dana@mail.com'); '''
insert_into_table(table_name,insert_duplicate_student,connection,connection_params)

null_age_student_command = ''' INSERT INTO students (name, age, email)
VALUES ('Bob', NUll, 'bob@mail.com'); '''

insert_into_table(table_name,null_age_student_command,connection,connection_params)





