import psycopg2
import pandas as pd
import random
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import warnings

warnings.filterwarnings('ignore')  # Keeps our terminal output clean

print("Initiating Phase 4: Machine Learning Engine...")
# KEEP THIS SECRET: Plug in your active Neon string here
CONNECTION_STRING = "postgresql://neondb_owner:npg_mdzpYTK3LAH1@ep-super-bonus-ammuoe7v-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"


try:
    conn = psycopg2.connect(CONNECTION_STRING)
    cursor = conn.cursor()

    # --- PART 1: SEED HISTORICAL MATCH DATA ---
    print("1. Checking database for historical match data...")
    cursor.execute("SELECT COUNT(*) FROM Matches;")
    if cursor.fetchone()[0] == 0:
        print("Database is empty. Simulating and injecting 100 historical ZPSL matches...")

        # Team IDs: 1 (Dynamos), 2 (Highlanders), 3 (CAPS)
        # Stadium IDs: 1 (Rufaro), 2 (Barbourfields), 3 (National Sports)
        for _ in range(100):
            teams = random.sample([1, 2, 3], 2)
            home_team = teams[0]
            away_team = teams[1]
            stadium = home_team  # They play at their home stadium

            # Simulate scores (Home advantage built in)
            home_goals = random.randint(0, 3) + random.choice([0, 1])
            away_goals = random.randint(0, 2)

            cursor.execute("""
                INSERT INTO Matches (match_date, home_team_id, away_team_id, home_goals, away_goals, stadium_id, season)
                VALUES (CURRENT_DATE - (random() * 365)::integer, %s, %s, %s, %s, %s, '2025/2026')
            """, (home_team, away_team, home_goals, away_goals, stadium))
        conn.commit()
        print("Historical data successfully injected!")

    # --- PART 2: DATA EXTRACTION & FEATURE ENGINEERING ---
    print("\n2. Extracting data for the AI...")
    df = pd.read_sql_query("""
        SELECT home_team_id, away_team_id, home_goals, away_goals 
        FROM Matches
    """, conn)


    # Feature Engineering: Create the 'Target' variable (What the AI needs to predict)
    # 2 = Home Win, 1 = Draw, 0 = Away Win
    def determine_result(row):
        if row['home_goals'] > row['away_goals']:
            return 2
        elif row['home_goals'] == row['away_goals']:
            return 1
        else:
            return 0


    df['match_result'] = df.apply(determine_result, axis=1)

    # Define our Features (X) and our Target (y)
    X = df[['home_team_id', 'away_team_id']]
    y = df['match_result']

    # Split data: 80% to train the AI, 20% to test its accuracy
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # --- PART 3: TRAINING THE AI ---
    print("\n3. Training the Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Check how smart it got
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Model Accuracy on Historical Data: {accuracy * 100:.2f}%")

    # --- PART 4: THE PREDICTION ---
    print("\n--- THE ORACLE: PREDICTING THE HARARE DERBY ---")
    print("Matchup: Dynamos FC (Home) vs. CAPS United (Away)")

    # We ask the AI to predict: Home Team 1 (Dynamos) vs Away Team 3 (CAPS)
    upcoming_match = pd.DataFrame({'home_team_id': [1], 'away_team_id': [3]})
    prediction = model.predict(upcoming_match)[0]

    if prediction == 2:
        print("AI PREDICTION: Dynamos FC will WIN.")
    elif prediction == 1:
        print("AI PREDICTION: The match will end in a DRAW.")
    else:
        print("AI PREDICTION: CAPS United will WIN.")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    if 'conn' in locals() and conn:
        cursor.close()
        conn.close()