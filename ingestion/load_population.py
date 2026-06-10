import psycopg2
import csv

conn = psycopg2.connect(dbname="knbs_db", user="admin", password="password", host="localhost")

def create_table(conn):
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS raw_population (
                county VARCHAR(100),
                year INT,
                population BIGINT,
                male BIGINT,
                female BIGINT,
                households BIGINT
            );
        """)
        conn.commit()

def load_csv(filepath):
    with open(filepath) as f:
        reader = csv.DictReader(f)
        with conn.cursor() as cur:
            for row in reader:
                cur.execute("""
                    INSERT INTO raw_population VALUES (%s,%s,%s,%s,%s,%s)
                """, (row["county"], row["year"], row["population"],
                      row["male"], row["female"], row["households"]))
        conn.commit()
    print("Loaded population data.")

if __name__ == "__main__":
    create_table(conn)
    load_csv("data/raw_knbs_population.csv")
