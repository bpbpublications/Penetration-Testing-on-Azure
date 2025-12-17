import psycopg2
def analyze_permissions():
    try:
        connection = psycopg2.connect(
            dbname="example_db",
            user="readonly_user",
            password="readonly_password",
            host="localhost",
            port="5432")
        cursor = connection.cursor()
        query = """
        SELECT grantee, privilege_type, table_schema, table_name
        FROM information_schema.role_table_grants;
        """
        cursor.execute(query)
        grants = cursor.fetchall()
        for grant in grants:
            print(f"Grantee: {grant[0]}, Privilege: {grant[1]}, Schema: {grant[2]}, Table: {grant[3]}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if connection:
            cursor.close()
            connection.close()
analyze_permissions()
