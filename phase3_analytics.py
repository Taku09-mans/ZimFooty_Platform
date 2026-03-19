import psycopg2
import pandas as pd
from datetime import datetime

print("Initiating Phase 3: Analytics Engine...")
# KEEP THIS SECRET: Plug in your active Neon string here
CONNECTION_STRING = "postgresql://neondb_owner:npg_mdzpYTK3LAH1@ep-super-bonus-ammuoe7v-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

try:
    # 1. Open the connection to the cloud
    conn = psycopg2.connect(CONNECTION_STRING)
    cursor = conn.cursor()

    # 2. Write a relational query to combine Teams and Stadiums
    sql_query = """
        SELECT 
            t.team_name, 
            t.founded_year, 
            s.stadium_name, 
            s.capacity 
        FROM Teams t
        JOIN Stadiums s ON t.home_stadium_id = s.stadium_id;
    """

    print("Fetching live data from Neon Cloud...")
    cursor.execute(sql_query)
    records = cursor.fetchall()

    # 3. Grab the column names dynamically from the database
    column_names = [desc[0] for desc in cursor.description]

    # 4. Load the data into a Pandas DataFrame (The Data Science standard)
    df = pd.DataFrame(records, columns=column_names)

    # 5. Feature Engineering: Calculate exactly how old each club is this year
    current_year = datetime.now().year
    df['club_age_years'] = current_year - df['founded_year']

    # 6. Display the clean, analyzed data
    print("\n--- ZIMFOOTY ANALYTICS: LIVE CLUB PROFILES ---")
    print(df.to_string(index=False))  # index=False keeps the output clean

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    if 'conn' in locals() and conn:
        cursor.close()
        conn.close()
        print("\nDatabase connection safely closed.")