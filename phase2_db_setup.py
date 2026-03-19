import psycopg2

print("Connecting to Neon Cloud Database...")

# Replace this with your exact Neon connection string
CONNECTION_STRING = "postgresql://neondb_owner:npg_mdzpYTK3LAH1@ep-super-bonus-ammuoe7v-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

try:
    # 1. Open the connection to Neon
    conn = psycopg2.connect(CONNECTION_STRING)

    # 2. Create a 'cursor' (this is the tool that executes our SQL commands)
    cursor = conn.cursor()
    print("Connection Successful! Building ZimFooty Architecture...")

    # 3. Write our SQL commands to create the tables
    create_tables_query = """
    -- Drop tables if they exist so we can run this script multiple times safely
    DROP TABLE IF EXISTS Matches CASCADE;
    DROP TABLE IF EXISTS Teams CASCADE;
    DROP TABLE IF EXISTS Stadiums CASCADE;

    CREATE TABLE Stadiums (
        stadium_id SERIAL PRIMARY KEY,
        stadium_name VARCHAR(100) NOT NULL,
        city VARCHAR(50) NOT NULL,
        capacity INT
    );

    CREATE TABLE Teams (
        team_id SERIAL PRIMARY KEY,
        team_name VARCHAR(100) NOT NULL UNIQUE,
        founded_year INT,
        home_stadium_id INT,
        FOREIGN KEY (home_stadium_id) REFERENCES Stadiums(stadium_id)
    );

    CREATE TABLE Matches (
        match_id SERIAL PRIMARY KEY,
        match_date DATE NOT NULL,
        home_team_id INT NOT NULL,
        away_team_id INT NOT NULL,
        home_goals INT DEFAULT 0,
        away_goals INT DEFAULT 0,
        stadium_id INT,
        season VARCHAR(9) NOT NULL,
        FOREIGN KEY (home_team_id) REFERENCES Teams(team_id),
        FOREIGN KEY (away_team_id) REFERENCES Teams(team_id),
        FOREIGN KEY (stadium_id) REFERENCES Stadiums(stadium_id)
    );
    """

    # 4. Execute the SQL commands
    cursor.execute(create_tables_query)

    # 5. Commit the changes (save them to the database)
    conn.commit()
    print("SUCCESS! Stadiums, Teams, and Matches tables created in Neon.")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    # 6. Always close the door when you leave
    if 'conn' in locals() and conn:
        cursor.close()
        conn.close()
        print("Database connection closed.")