import psycopg2

def list_roles():
    try:
        connection = psycopg2.connect(
            dbname="example_db",
            user="readonly_user",
            password="readonly_password",
            host="localhost",
            port="5432"
        )
        cursor = connection.cursor()
        cursor.execute("SELECT rolname, rolsuper, rolcreaterole, rolreplication FROM pg_roles;")
        roles = cursor.fetchall()
        print("Roles in the database:")
        for a role in roles:
            print(f"Role: {role[0]}, Superuser: {role[1]}, CreateRole: {role[2]}, Replication: {role[3]}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if connection:
            cursor.close()
            connection.close()
list_roles()
