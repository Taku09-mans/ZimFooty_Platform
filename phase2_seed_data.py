import psycopg2

print("Connecting to Neon Cloud Database to inject seed data...")
# KEEP THIS SECRET: Plug in your updated string here!
CONNECTION_STRING = "postgresql://neondb_owner:npg_mdzpYTK3LAH1@ep-super-bonus-ammuoe7v-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
try:
    conn = psycopg2.connect(CONNECTION_STRING)
    cursor = conn.cursor()

    # 1. Insert Stadiums and immediately grab their auto-generated IDs
    print("Injecting Stadiums...")
    stadiums_sql = """
        INSERT INTO Stadiums (stadium_name, city, capacity)
        VALUES 
            ('Rufaro Stadium', 'Harare', 35000),
            ('Barbourfields Stadium', 'Bulawayo', 32000),
            ('National Sports Stadium', 'Harare', 60000)
        RETURNING stadium_id, stadium_name;
    """
    cursor.execute(stadiums_sql)
    stadiums = cursor.fetchall()  # Grabs the data the database returned

    # Create a quick dictionary to easily map stadium names to their new IDs
    stadium_map = {name: s_id for s_id, name in stadiums}

    # 2. Insert Teams using the exact Foreign Key IDs of their stadiums
    print("Injecting Teams...")
    teams_sql = """
        INSERT INTO Teams (team_name, founded_year, home_stadium_id)
        VALUES 
            ('Dynamos FC', 1963, %s),
            ('Highlanders FC', 1926, %s),
            ('CAPS United', 1973, %s);
    """

    # We pass the exact stadium IDs securely into the query
    cursor.execute(teams_sql, (
        stadium_map['Rufaro Stadium'],
        stadium_map['Barbourfields Stadium'],
        stadium_map['National Sports Stadium']
    ))

    # 3. Save the changes to the cloud
    conn.commit()
    print("SUCCESS! Dynamos, Highlanders, and CAPS Utd are now live in your database.")

except Exception as e:
    print(f"An error occurred: {e}")
    conn.rollback()  # If something goes wrong, undo the changes to protect the database

finally:
    if 'conn' in locals() and conn:
        cursor.close()
        conn.close()
        print("Database connection safely closed.")