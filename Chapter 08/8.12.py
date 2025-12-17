import psycopg2
def enumerate_roles():
    try:
        connection = psycopg2.connect(
            dbname="example_db",
            user="readonly_user",
            password="readonly_password",
            host="localhost",
            port="5432"
        )
        cursor = connection.cursor()
        cursor.execute("SELECT rolname, rolsuper, rolcreaterole FROM pg_roles;")
        roles = cursor.fetchall()
        for role in roles:
            print(f"Role: {role[0]}, Superuser: {role[1]}, CreateRole: {role[2]}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if connection:
            cursor.close()
            connection.close()
enumerate_roles()
