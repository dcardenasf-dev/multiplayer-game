import psycopg

with psycopg.connect("dbname=juego") as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT username, elo FROM players ORDER BY elo DESC")
        filas = cur.fetchall()
        for nombre,elo in filas:
            print(f"{nombre}: {elo}")
