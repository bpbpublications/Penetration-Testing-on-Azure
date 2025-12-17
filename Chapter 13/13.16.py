import pyodbc
# Attempt to connect to Azure SQL Database from an unauthorized IP
try:
    connection = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=your-server.database.windows.net;'
        'DATABASE=your-database;'
        'UID=your-username;'
        'PWD=your-password'
    )
    print('Connection succeeded. Potential misconfiguration detected.')
except Exception as e:
    print(f'Connection failed as expected: {e}')
