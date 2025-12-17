import psycopg2
def create_superuser():
    try:
        connection = psycopg2.connect(
            dbname="example_db", user="admin_user",
            password="admin_password", host="localhost", port="5432")
        cursor = connection.cursor()
        cursor.execute("CREATE USER attacker WITH SUPERUSER PASSWORD 'password';")
        connection.commit()
        print("Superuser created successfully.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if connection:
            cursor.close()
            connection.close()
create_superuser()
